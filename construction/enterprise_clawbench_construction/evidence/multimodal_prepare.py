from __future__ import annotations

import os
import shutil
import multiprocessing as mp
from pathlib import Path
from typing import Any

PLAYWRIGHT_SUFFIXES = {".html", ".htm", ".xlsx", ".xls"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp"}
TEXT_SUFFIXES = {".txt", ".md", ".markdown", ".csv", ".json", ".py", ".yaml", ".yml"}


def prepare_input_evidence(row: dict[str, Any], cfg: dict[str, Any], evidence_dir: Path) -> dict[str, Any]:
    """Prepare rubric-maker evidence for input fixtures.

    HTML/XLSX inputs are routed through Playwright. A render failure is recorded
    explicitly so rubric generation can fail or proceed with a visible caveat.
    """
    from ..stages.common import resolved_fixture_files, task_id_for

    evidence_dir.mkdir(parents=True, exist_ok=True)
    task_id = task_id_for(row)
    task_dir = evidence_dir / _safe(task_id)
    task_dir.mkdir(parents=True, exist_ok=True)
    files: list[dict[str, Any]] = []
    for idx, fixture in enumerate(resolved_fixture_files(row, cfg), 1):
        src = Path(str(fixture["source_path"]))
        suffix = src.suffix.lower()
        record: dict[str, Any] = {
            "index": idx,
            "source_path": str(src),
            "target_path": fixture.get("target_path"),
            "suffix": suffix,
            "bytes": src.stat().st_size if src.exists() else 0,
        }
        if suffix in PLAYWRIGHT_SUFFIXES:
            record.update(_render_with_playwright(src, task_dir / f"fixture_{idx:02d}.png"))
        elif suffix in IMAGE_SUFFIXES:
            dst = task_dir / f"fixture_{idx:02d}{suffix}"
            shutil.copy2(src, dst)
            record.update({"evidence_route": "native_image", "image_path": str(dst), "status": "ok"})
        elif suffix in TEXT_SUFFIXES:
            text = src.read_text(encoding="utf-8", errors="replace")[:12000] if src.exists() else ""
            record.update({"evidence_route": "text", "text_excerpt": text, "status": "ok"})
        else:
            record.update({"evidence_route": "metadata_only", "status": "ok"})
        files.append(record)
    evidence = {"task_id": task_id, "files": files}
    return evidence


def _render_with_playwright(src: Path, out_png: Path) -> dict[str, Any]:
    route = "html_playwright" if src.suffix.lower() in {".html", ".htm"} else "xlsx_playwright"
    browsers_path = os.environ.get("PLAYWRIGHT_BROWSERS_PATH")
    default_path = Path.home() / ".cache" / "ms-playwright"
    if not browsers_path and default_path.exists():
        os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(default_path)
    try:
        if route == "html_playwright":
            _run_with_timeout(_render_html, src, out_png)
        else:
            _run_with_timeout(_render_xlsx, src, out_png)
        return {"evidence_route": route, "image_path": str(out_png), "status": "ok"}
    except Exception as exc:
        return {
            "evidence_route": route,
            "image_path": str(out_png),
            "status": "render_failed",
            "error": f"{type(exc).__name__}: {exc}",
        }


def _run_with_timeout(func, src: Path, out_png: Path, timeout_sec: int = 20) -> None:
    queue: mp.Queue = mp.Queue()

    def target() -> None:
        try:
            func(src, out_png)
            queue.put({"ok": True})
        except Exception as exc:
            queue.put({"ok": False, "error": f"{type(exc).__name__}: {exc}"})

    process = mp.Process(target=target)
    process.start()
    process.join(timeout_sec)
    if process.is_alive():
        process.terminate()
        process.join(3)
        raise TimeoutError(f"Playwright render exceeded {timeout_sec}s")
    result = queue.get() if not queue.empty() else {"ok": process.exitcode == 0}
    if not result.get("ok"):
        raise RuntimeError(result.get("error") or f"renderer exited with code {process.exitcode}")


def _render_html(src: Path, out_png: Path) -> None:
    from playwright.sync_api import sync_playwright

    out_png.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 1200})
        page.goto(src.resolve().as_uri(), wait_until="networkidle")
        page.screenshot(path=str(out_png), full_page=True)
        browser.close()


def _render_xlsx(src: Path, out_png: Path) -> None:
    import html
    import tempfile
    import zipfile
    import xml.etree.ElementTree as ET

    ns = {"a": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    rows_html = []
    with zipfile.ZipFile(src) as zf:
        sheet_names = [name for name in zf.namelist() if name.startswith("xl/worksheets/sheet") and name.endswith(".xml")]
        if not sheet_names:
            raise ValueError("xlsx has no worksheet XML")
        root = ET.fromstring(zf.read(sheet_names[0]))
        for row in root.findall(".//a:sheetData/a:row", ns)[:40]:
            cells = []
            for cell in row.findall("a:c", ns)[:20]:
                value = cell.find("a:v", ns)
                cells.append(f"<td>{html.escape(value.text if value is not None else '')}</td>")
            rows_html.append("<tr>" + "".join(cells) + "</tr>")
    with tempfile.NamedTemporaryFile("w", suffix=".html", encoding="utf-8", delete=False) as f:
        f.write("<html><body><table border='1'>" + "\n".join(rows_html) + "</table></body></html>")
        tmp_html = Path(f.name)
    try:
        _render_html(tmp_html, out_png)
    finally:
        tmp_html.unlink(missing_ok=True)


def _safe(value: str) -> str:
    return "".join(ch if ch.isalnum() or ch in "-_." else "_" for ch in value)[:160]
    from ..stages.common import resolved_fixture_files, task_id_for
