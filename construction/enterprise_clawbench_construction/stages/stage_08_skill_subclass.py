from __future__ import annotations

from collections import Counter
from typing import Any

from ..config import run_dir
from ..io_utils import count_jsonl, read_jsonl, write_json, write_jsonl
from ..manifest import StageRecorder


def stage_08_skill_subclass(cfg: dict[str, Any], *, force: bool = False) -> dict[str, Any]:
    root = run_dir(cfg)
    src = root / "07_taxonomy" / "taxonomy_assigned.jsonl"
    with StageRecorder(root, "08_skill_subclass", cfg, force=force) as rec:
        rec.add_input(src)
        rows = []
        dist = Counter()
        for row in read_jsonl(src):
            subclass = infer_skill_subclass(row)
            out = {**row, **subclass}
            rows.append(out)
            dist[subclass["subclass_id"]] += 1
        out_path = rec.stage_dir / "subclass_assigned.jsonl"
        write_jsonl(out_path, rows)
        summary = {"input": count_jsonl(src), "output": len(rows), "subclass_dist": dict(dist.most_common())}
        write_json(rec.stage_dir / "summary.json", summary)
        rec.add_output(out_path)
        rec.add_output(rec.stage_dir / "summary.json")
        return rec.complete(summary)


def infer_skill_subclass(row: dict[str, Any]) -> dict[str, str]:
    big_class = str(row.get("big_class") or "uncertain_or_other")
    prompt = str(row.get("benchmark_prompt") or row.get("agent_prompt") or row.get("business_task") or "")
    route = _route_for_prompt(big_class, prompt)
    leaf_slug = route.split("/", 1)[1] if "/" in route else route
    return {
        "subclass_id": f"{big_class}__{leaf_slug}",
        "subclass_name": leaf_slug.replace("_", " "),
        "skill_route": route,
    }


def _route_for_prompt(big_class: str, prompt: str) -> str:
    text = prompt.lower()
    if big_class == "engineering_it_systems":
        if any(token in text for token in ("代码", "python", "脚本", "bug", "报错", "日志", "接口", "api")):
            return "engineering_it_systems/code_debug_tooling"
        return "engineering_it_systems/technical_analysis"
    if big_class == "sales_bd_customer_success":
        return "sales_bd_customer_success/customer_strategy"
    if big_class == "marketing_brand_pr_content":
        if any(token in text for token in ("html", "页面", "海报", "宣传", "公众号")):
            return "marketing_brand_pr_content/web_content_campaign"
        return "marketing_brand_pr_content/content_planning"
    if big_class == "product_project_delivery":
        return "product_project_delivery/project_product_plan"
    if big_class == "executive_strategy_management":
        return "executive_strategy_management/strategy_report"
    if big_class == "hr_org_admin_training":
        return "hr_org_admin_training/hr_admin_document"
    if big_class == "finance_accounting_business_ops":
        return "finance_accounting_business_ops/business_finance_analysis"
    return "uncertain_or_other/general_task"
