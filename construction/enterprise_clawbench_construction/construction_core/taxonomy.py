from __future__ import annotations

from typing import Any


BIG_CLASS_DEFINITIONS: dict[str, str] = {
    "executive_strategy_management": "高管、战略、融资、组织管理、管理层汇报、重大决策。",
    "product_project_delivery": "产品、项目、交付、PRD、路线图、项目计划、客户项目推进。",
    "engineering_it_systems": "研发、算法、IT、DevOps、系统配置、技术资料、代码、架构、安全、工具链。",
    "sales_bd_customer_success": "销售、商务拓展、售前、客户成功、销售线索、客户沟通、合作策略。",
    "marketing_brand_pr_content": "市场、品牌、公关、公众号、官网、传播稿、活动宣传、对外内容。",
    "hr_org_admin_training": "HR、招聘、面试、绩效、培训、行政通知、员工协作、组织流程。不要把办公空间平面图、视觉设计或产品交付物归入本类。",
    "finance_accounting_business_ops": "财务、会计、经营分析、预算、现金流、收入成本、业务运营指标。",
    "out_of_scope_non_enterprise": "非企业工作任务、闲聊、纯个人娱乐、与真实工作职责无关或不适合作为企业 benchmark 的任务。",
    "uncertain_or_other": "信息不足、多个类别同样合理，或以上类别都不合适。",
}

ALLOWED_CLASSES = set(BIG_CLASS_DEFINITIONS)


def normalize_llm_result(obj: dict[str, Any]) -> dict[str, Any]:
    big_class = str(obj.get("big_class") or "").strip()
    if big_class not in ALLOWED_CLASSES:
        big_class = "uncertain_or_other"

    try:
        confidence = float(obj.get("confidence"))
    except Exception:
        confidence = 0.0
    confidence = max(0.0, min(1.0, confidence))

    is_ambiguous = bool(obj.get("is_ambiguous")) or big_class == "uncertain_or_other"
    if is_ambiguous:
        confidence = min(confidence, 0.6)

    reason = " ".join(str(obj.get("reason") or "").split())
    if len(reason) > 80:
        reason = reason[:80]

    secondary_raw = obj.get("secondary_classes") or []
    secondary_classes: list[str] = []
    if isinstance(secondary_raw, list):
        for item in secondary_raw[:4]:
            item = str(item or "").strip()
            if item in ALLOWED_CLASSES and item != big_class and item not in secondary_classes:
                secondary_classes.append(item)
            if len(secondary_classes) >= 2:
                break

    evidence_raw = obj.get("evidence_used") or []
    evidence_used: list[str] = []
    if isinstance(evidence_raw, list):
        evidence_used = [str(item)[:80] for item in evidence_raw[:8] if str(item).strip()]

    return {
        "big_class": big_class,
        "role_definition": BIG_CLASS_DEFINITIONS[big_class],
        "confidence": round(confidence, 4),
        "reason": reason,
        "secondary_classes": secondary_classes,
        "is_ambiguous": is_ambiguous,
        "evidence_used": evidence_used,
    }
