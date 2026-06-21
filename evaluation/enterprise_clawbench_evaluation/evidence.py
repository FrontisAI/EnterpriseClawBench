from __future__ import annotations

import base64
import html
import mimetypes
import os
import shutil
import subprocess
import tempfile
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Iterable

from .artifacts import TEXT_JUDGE_SUFFIXES, artifact_type


@dataclass
class EvidenceItem:
    source_file: str
    source_type: str
    input_kind: str
    conversion_method: str
    content: str
    evidence_mode: str
    mime_type: str | None = None
    derived_file: str | None = None
    truncated: bool = False
    error: str | None = None
    fallback_reason: str | None = None

    def to_public_dict(self, *, max_text_chars: int = 1200) -> dict[str, Any]:
        row = asdict(self)
        if self.input_kind == "image":
            row["content"] = f"<image_data_url_omitted chars={len(self.content)}>"
        elif self.input_kind == "text" and len(self.content) > max_text_chars:
            row["content"] = self.content[:max_text_chars] + f"\n...[truncated {len(self.content) - max_text_chars} chars]"
        return row


def configure_playwright_browsers(path: str | None) -> None:
    if path:
        os.environ["PLAYWRIGHT_BROWSERS_PATH"] = path


def prepare_text_evidence(paths: Iterable[Path], *, max_text_chars: int) -> list[EvidenceItem]:
    items: list[EvidenceItem] = []
    for path in paths:
        if path.suffix.lower() not in TEXT_JUDGE_SUFFIXES:
            continue
        items.append(_read_text(path, max_text_chars))
    return items


def prepare_visual_evidence(
    paths: Iterable[Path],
    *,
    asset_dir: Path,
    max_pages: int,
    max_images: int,
    max_text_chars: int,
) -> tuple[list[EvidenceItem], list[dict[str, Any]]]:
    items: list[EvidenceItem] = []
    warnings: list[dict[str, Any]] = []
    image_count = 0
    asset_dir.mkdir(parents=True, exist_ok=True)

    for path in paths:
        suffix = path.suffix.lower()
        if image_count >= max_images:
            warnings.append({"source_file": str(path), "reason": "image_budget_exhausted"})
            break

        new_items: list[EvidenceItem] = []
        if suffix in {".png", ".jpg", ".jpeg", ".webp"}:
            new_items = [_image_input(path, source=path, method="native_image_data_url")]
        elif suffix in {".html", ".htm"}:
            rendered = _render_html_with_playwright(path, asset_dir, prefix=f"{path.stem}_html")
            new_items = [_image_input(p, source=path, method="html_playwright_fullpage_screenshot") for p in rendered]
            if not new_items:
                warnings.append(_warning(path, "html", "html_playwright_fullpage_screenshot", "html_playwright_screenshot_unavailable"))
        elif suffix == ".svg":
            rendered = _render_html_with_playwright(path, asset_dir, prefix=f"{path.stem}_svg")
            new_items = [_image_input(p, source=path, method="svg_playwright_screenshot") for p in rendered]
            if not new_items:
                warnings.append(_warning(path, "image", "svg_playwright_screenshot", "svg_playwright_screenshot_unavailable"))
        elif suffix in {".xlsx", ".xls"}:
            rendered = _render_xlsx_sheets_with_playwright(path, asset_dir, max_sheets=max_pages)
            new_items = [_image_input(p, source=path, method="xlsx_sheet_html_playwright_screenshot") for p in rendered]
            if not new_items:
                warnings.append(_warning(path, "spreadsheet", "xlsx_sheet_html_playwright_screenshot", "xlsx_playwright_screenshot_unavailable"))
        elif suffix == ".pdf":
            rendered = _convert_pdf_to_pngs(path, asset_dir, max_pages=max_pages)
            new_items = [_image_input(p, source=path, method="pdf_pageshot") for p in rendered]
            if not new_items:
                warnings.append(_warning(path, "pdf", "pdf_pageshot", "pdf_pageshot_unavailable"))
        elif suffix in {".doc", ".docx", ".ppt", ".pptx"}:
            converted = _convert_with_soffice(path, asset_dir, target="pdf")
            rendered = _convert_pdf_to_pngs(converted, asset_dir, max_pages=max_pages) if converted else []
            method = f"{artifact_type(path)}_to_pdf_pageshot"
            new_items = [_image_input(p, source=path, method=method) for p in rendered]
            if not new_items:
                warnings.append(_warning(path, artifact_type(path), method, f"{method}_unavailable"))

        for item in new_items:
            if image_count >= max_images:
                warnings.append({"source_file": str(path), "reason": "image_budget_exhausted"})
                break
            items.append(item)
            image_count += 1

    del max_text_chars
    return items, warnings


def evidence_manifest(policy: dict[str, Any], artifact_paths: list[Path], prepared: list[EvidenceItem], warnings: list[dict[str, Any]], route: str, model: str) -> dict[str, Any]:
    return {
        "policy": policy,
        "artifact_files": [str(p) for p in artifact_paths],
        "prepared_inputs": [item.to_public_dict() for item in prepared],
        "warnings": warnings,
        "judge_route": route,
        "judge_model": model,
    }


def text_evidence_block(items: list[EvidenceItem], *, max_chars_per_item: int = 4000) -> str:
    if not items:
        return "- none"
    lines: list[str] = []
    for idx, item in enumerate(items, 1):
        lines.append(f"### artifact_text_{idx}")
        lines.append(f"- source_file: {item.source_file}")
        lines.append(f"- source_type: {item.source_type}")
        lines.append(f"- conversion_method: {item.conversion_method}")
        if item.truncated:
            lines.append("- truncated: true")
        lines.append("")
        lines.append(item.content[:max_chars_per_item])
        lines.append("")
    return "\n".join(lines).strip()


def _read_text(path: Path, max_chars: int) -> EvidenceItem:
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except Exception as exc:
        return EvidenceItem(str(path), artifact_type(path), "error", "text_read_failed", "", "error", error=f"{type(exc).__name__}: {exc}")
    return EvidenceItem(str(path), artifact_type(path), "text", "text_excerpt", text[:max_chars], "text", truncated=len(text) > max_chars)


def _image_input(path: Path, *, source: Path, method: str) -> EvidenceItem:
    mime = mimetypes.guess_type(str(path))[0] or "image/png"
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return EvidenceItem(
        source_file=str(source),
        source_type=artifact_type(source),
        input_kind="image",
        conversion_method=method,
        content=f"data:{mime};base64,{data}",
        evidence_mode="native_image" if path == source else "screenshot_image",
        mime_type=mime,
        derived_file=str(path) if path != source else None,
    )


def _warning(path: Path, source_type: str, expected: str, reason: str) -> dict[str, Any]:
    return {
        "source_file": str(path),
        "source_type": source_type,
        "expected_conversion_method": expected,
        "actual_conversion_method": "missing",
        "reason": reason,
    }


def _playwright_available() -> bool:
    try:
        import playwright.sync_api  # noqa: F401
    except Exception:
        return False
    return True


def _render_html_with_playwright(path: Path, asset_dir: Path, *, prefix: str, attempts: int = 3) -> list[Path]:
    if not _playwright_available():
        return []
    errors = []
    for attempt in range(1, attempts + 1):
        try:
            out = _render_html_once(path, asset_dir, prefix=prefix)
            return [out] if out.exists() else []
        except Exception as exc:
            errors.append(f"attempt {attempt}: {type(exc).__name__}: {exc}")
            if attempt < attempts:
                time.sleep(0.5)
    (asset_dir / f"{prefix}_playwright_error.txt").write_text("\n".join(errors), encoding="utf-8")
    return []


def _render_html_once(path: Path, asset_dir: Path, *, prefix: str) -> Path:
    from playwright.sync_api import sync_playwright

    out = asset_dir / f"{prefix}_playwright_fullpage.png"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, timeout=15000, args=["--no-sandbox", "--disable-dev-shm-usage"])
        try:
            page = browser.new_page()
            page.set_viewport_size({"width": 1440, "height": 1000})
            page.goto(path.resolve().as_uri(), wait_until="load", timeout=15000)
            page.wait_for_timeout(500)
            try:
                page.screenshot(path=str(out), full_page=True, timeout=15000)
            except Exception:
                try:
                    dims = page.evaluate(
                        """() => ({
                            width: Math.ceil(Math.max(document.documentElement.scrollWidth || 0, document.body ? document.body.scrollWidth : 0, 1440)),
                            height: Math.ceil(Math.max(document.documentElement.scrollHeight || 0, document.body ? document.body.scrollHeight : 0, 1000))
                        })"""
                    )
                    width = min(max(int(dims.get("width") or 1440), 1440), 6000)
                    height = min(max(int(dims.get("height") or 1000), 1000), 3000)
                    page.screenshot(
                        path=str(out),
                        full_page=False,
                        timeout=15000,
                        clip={"x": 0, "y": 0, "width": width, "height": height},
                    )
                except Exception:
                    page.screenshot(path=str(out), full_page=False, timeout=15000)
        finally:
            browser.close()
    return out


def _render_xlsx_sheets_with_playwright(path: Path, asset_dir: Path, *, max_sheets: int) -> list[Path]:
    try:
        from openpyxl import load_workbook
    except Exception:
        return []
    if not _playwright_available():
        return []
    try:
        wb = load_workbook(path, data_only=False)
    except Exception:
        return []
    html_paths: list[Path] = []
    for idx, ws in enumerate(wb.worksheets[:max_sheets], 1):
        rows = []
        row_limit = min(ws.max_row or 1, 300)
        col_limit = min(ws.max_column or 1, 80)
        for r in range(1, row_limit + 1):
            cells = []
            non_empty = False
            for c in range(1, col_limit + 1):
                value = ws.cell(r, c).value
                non_empty = non_empty or value not in (None, "")
                tag = "th" if r == 1 else "td"
                cells.append(f"<{tag}>{html.escape('' if value is None else str(value))}</{tag}>")
            if non_empty or r <= 20:
                rows.append("<tr>" + "".join(cells) + "</tr>")
        page = asset_dir / f"{path.stem}__sheet_{idx:02d}.html"
        page.write_text(
            "<!doctype html><meta charset='utf-8'><style>"
            "body{font-family:Arial,sans-serif;margin:24px}table{border-collapse:collapse}"
            "td,th{border:1px solid #c8d0d8;padding:6px 9px;white-space:pre-wrap;vertical-align:top}"
            "th{background:#eef3f8}</style>"
            f"<h1>{html.escape(ws.title)}</h1><table>{''.join(rows)}</table>",
            encoding="utf-8",
        )
        html_paths.append(page)
    out: list[Path] = []
    for page in html_paths:
        out.extend(_render_html_with_playwright(page, asset_dir, prefix=page.stem))
    return out


def _convert_pdf_to_pngs(path: Path | None, asset_dir: Path, *, max_pages: int) -> list[Path]:
    if path is None or not shutil.which("pdftoppm"):
        return []
    prefix = asset_dir / f"{path.stem}_page"
    ok, _ = _safe_run(["pdftoppm", "-png", "-f", "1", "-l", str(max_pages), "-r", "140", str(path), str(prefix)], timeout=120)
    if not ok:
        return []
    return sorted(asset_dir.glob(f"{path.stem}_page-*.png"))[:max_pages]


def _convert_with_soffice(path: Path, asset_dir: Path, *, target: str) -> Path | None:
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        return None
    with tempfile.TemporaryDirectory(prefix="ecb_eval_") as tmp:
        ok, _ = _safe_run([soffice, "--headless", "--convert-to", target, "--outdir", tmp, str(path)], timeout=180)
        if not ok:
            return None
        candidates = sorted(Path(tmp).glob(f"*.{target}"))
        if not candidates:
            return None
        dst = asset_dir / f"{path.stem}_converted.{target}"
        shutil.copy2(candidates[0], dst)
        return dst


def _safe_run(cmd: list[str], timeout: int) -> tuple[bool, str]:
    try:
        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=timeout, check=False)
    except Exception as exc:
        return False, f"{type(exc).__name__}: {exc}"
    if proc.returncode != 0:
        return False, (proc.stderr or proc.stdout or f"exit={proc.returncode}")[:2000]
    return True, (proc.stdout or proc.stderr or "ok")[:2000]
