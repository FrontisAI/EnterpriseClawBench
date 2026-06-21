from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

from .taxonomy import BIG_CLASS_DEFINITIONS


@dataclass(frozen=True)
class SkillSubclass:
    name: str
    definition: str
    skill_route: str


# Self-contained copy of the source FrontisBench role-specific skill taxonomy.
# Subclasses are intentionally role-local: the same surface artifact can map to
# different skills depending on which enterprise function owns the task.
ROLE_SKILL_SUBCLASSES: dict[str, dict[str, dict[str, str]]] = {
    "engineering_it_systems": {
        "tech_concept_explanation": {
            "name": "技术概念/原理问答",
            "definition": "解释技术概念、机制、区别、适用场景，不要求读取复杂附件或产出实现。",
            "skill_route": "technical_knowledge_retrieval + concept_explanation + concise_examples",
        },
        "technical_doc_research_reading": {
            "name": "技术文档/论文/研究材料解读",
            "definition": "阅读论文、技术文档、指南、研究材料并总结、翻译、审阅或提炼观点。",
            "skill_route": "document_understanding + technical_summarization + evidence_grounded_explanation",
        },
        "architecture_system_design_review": {
            "name": "系统架构/技术方案设计评审",
            "definition": "设计、评估或修订系统架构、权限、计费、接口、数据库、部署、平台规格等技术方案。",
            "skill_route": "architecture_analysis + requirement_mapping + risk_assessment + structured_design_doc",
        },
        "code_repo_debugging": {
            "name": "代码/仓库/日志排障分析",
            "definition": "阅读代码仓库、脚本、日志或错误信息，定位问题、解释实现逻辑、提出修复建议。",
            "skill_route": "code_reading + debugging + root_cause_analysis + fix_recommendation",
        },
        "devops_tooling_config": {
            "name": "开发工具链/环境配置/部署运维",
            "definition": "配置开发工具、Git/API/CLI/Docker/K8s/Token/Quota/插件安装部署等工程环境。",
            "skill_route": "tool_configuration + command_planning + environment_diagnostics + operational_steps",
        },
        "agent_skill_prompt_engineering": {
            "name": "Agent/Skill/Prompt 设计",
            "definition": "为 Agent、Skill、System Prompt、提示词模板、工具调用流程设计或改造能力。",
            "skill_route": "prompt_engineering + agent_workflow_design + skill_specification + output_schema_design",
        },
        "frontend_ui_implementation": {
            "name": "前端/UI/HTML 实现与可视化",
            "definition": "生成或改造 HTML/前端页面/UI 表单/可视化图表/门户页面等可视化交付物。",
            "skill_route": "frontend_implementation + ui_layout + visual_polish + artifact_generation",
        },
        "technical_eval_experiment": {
            "name": "技术实验/评测/Benchmark设计",
            "definition": "设计实验、评测方案、指标体系、模型基线、测试方案或 benchmark 分析。",
            "skill_route": "experiment_design + metric_analysis + benchmark_evaluation + reproducible_plan",
        },
        "technical_data_script_processing": {
            "name": "技术数据/脚本处理与报告生成",
            "definition": "处理技术数据、评测结果、脚本输入输出、表格/报告生成，核心在程序化数据转换分析。",
            "skill_route": "data_parsing + scriptable_transformation + validation + report_generation",
        },
    },
    "executive_strategy_management": {
        "exec__strategy_business_model": {
            "name": "战略/商业模式/方向判断",
            "definition": "公司战略、商业模式、市场方向、外部趋势和重大路径判断。",
            "skill_route": "strategic_analysis + business_model_reasoning + executive_recommendation",
        },
        "exec__okr_org_governance": {
            "name": "OKR/组织/治理设计",
            "definition": "OKR、组织架构、治理结构、部门职责、激励与管理机制设计。",
            "skill_route": "org_design + goal_decomposition + governance_planning",
        },
        "exec__fundraising_investor": {
            "name": "融资/投资人/路演材料",
            "definition": "融资沟通、投资人材料、Portfolio Review、A轮治理、路演策略。",
            "skill_route": "fundraising_narrative + investor_material_synthesis + risk_positioning",
        },
        "exec__leadership_management_advice": {
            "name": "领导力/管理咨询/向上沟通",
            "definition": "领导力方法、CTO/管理者角色、向上沟通、管理复盘和团队驱动。",
            "skill_route": "management_coaching + leadership_framing + communication_refinement",
        },
        "exec__executive_reporting": {
            "name": "管理层汇报/周报/摘要",
            "definition": "管理层周报、进展摘要、会议后思考、综合判断和执行摘要。",
            "skill_route": "executive_summarization + signal_extraction + concise_reporting",
        },
        "exec__external_policy_market": {
            "name": "外部政策/市场/合作形势分析",
            "definition": "政策、外资合作、供应链差异、外部机会与宏观形势判断。",
            "skill_route": "external_analysis + policy_market_reasoning + strategic_implication",
        },
    },
    "finance_accounting_business_ops": {
        "finance__financial_reporting_analysis": {
            "name": "经营/财务数据分析报告",
            "definition": "收入、成本、毛利、现金流、经营指标、部门数据分析和报告。",
            "skill_route": "financial_data_analysis + variance_explanation + business_reporting",
        },
        "finance__accounting_entries_reconciliation": {
            "name": "会计分录/凭证/科目处理",
            "definition": "会计分录、凭证、科目、借贷平衡、银行账户、账务核算。",
            "skill_route": "accounting_rule_application + reconciliation + spreadsheet_output",
        },
        "finance__policy_compliance_reimbursement": {
            "name": "报销/合规/规则政策",
            "definition": "报销政策、主体选用、合规规则、现金流项目归属、制度问答。",
            "skill_route": "policy_lookup + compliance_reasoning + rule_clarification",
        },
        "finance__budget_cashflow_pricing": {
            "name": "预算/现金流/定价/资金方案",
            "definition": "预算、资金申请、现金流、定价策略、提成测算、价格影响分析。",
            "skill_route": "financial_modeling + scenario_calculation + recommendation",
        },
        "finance__procurement_contract_ops": {
            "name": "采购/合同/业务运营台账",
            "definition": "采购反馈、外采报备、合同确收、索赔案例、业务运营台账整理。",
            "skill_route": "procurement_ops_structuring + contract_context + tabular_tracking",
        },
        "finance__ops_meeting_process_docs": {
            "name": "经营会议/流程文档整理",
            "definition": "经营周会、运营规则、CRM修改、业务流程纪要和规范沉淀。",
            "skill_route": "ops_meeting_summarization + process_documentation + action_tracking",
        },
    },
    "hr_org_admin_training": {
        "hr__interview_candidate_eval": {
            "name": "招聘/面试/候选人评估",
            "definition": "简历解读、面试题、面试评价、候选人评估报告和招聘沟通。",
            "skill_route": "resume_understanding + interview_analysis + candidate_evaluation",
        },
        "hr__performance_weekly_review": {
            "name": "绩效/周报/人员评价",
            "definition": "员工周报、绩效评价、人员点评、转正述职、工作表现分析。",
            "skill_route": "performance_review + weekly_report_analysis + feedback_writing",
        },
        "hr__training_learning_program": {
            "name": "培训/学习/课程方案",
            "definition": "培训议题、集训营方案、课程大纲、学习计划和能力建设。",
            "skill_route": "training_design + curriculum_structuring + learning_objectives",
        },
        "hr__org_workforce_planning": {
            "name": "组织/岗位/人力规划",
            "definition": "组织架构、岗位职责、人力策略、人员分工、用工合规和顾问方案。",
            "skill_route": "workforce_planning + role_design + org_process_reasoning",
        },
        "hr__admin_policy_process": {
            "name": "行政/制度/流程通知",
            "definition": "行政制度、工时填报、报销/外出流程、通知、会议预定、内部流程落地。",
            "skill_route": "policy_process_summarization + employee_notice + checklist_generation",
        },
        "hr__employee_comms_coordination": {
            "name": "员工沟通/协作/关系处理",
            "definition": "内部沟通话术、团队协作、人员协调、冲突/态度问题和消息润色。",
            "skill_route": "communication_rewrite + stakeholder_tone + conflict_sensitive_response",
        },
    },
    "marketing_brand_pr_content": {
        "marketing__brand_naming_identity": {
            "name": "品牌命名/VI/Logo/视觉识别",
            "definition": "品牌名、公司名、Logo评估、VI规范、视觉识别和品牌调性。",
            "skill_route": "brand_strategy + naming + visual_identity_review",
        },
        "marketing__launch_pr_event": {
            "name": "发布会/新闻稿/活动传播",
            "definition": "发布会新闻稿、活动总结、邀请语、视频脚本、峰会提案。",
            "skill_route": "launch_content + pr_writing + event_messaging",
        },
        "marketing__messaging_strategy": {
            "name": "传播策略/叙事/定位",
            "definition": "市场传播策略、产品叙事、身份张力、理念文案、价值主张。",
            "skill_route": "message_strategy + positioning + narrative_refinement",
        },
        "marketing__presentation_web_content": {
            "name": "PPT/网页/展示内容制作",
            "definition": "汇报PPT、路演网页、用户故事网页、卡片页和展示型内容。",
            "skill_route": "presentation_design + web_content_generation + information_design",
        },
        "marketing__content_editing_summary": {
            "name": "内容总结/编辑/审校",
            "definition": "文章总结、稿件审查、脚本校对、AI痕迹评估、内容结构化。",
            "skill_route": "content_understanding + editing + fact_checking + summary",
        },
        "marketing__case_story_material": {
            "name": "案例/故事/课程材料",
            "definition": "客户故事、对外课程、实践案例、产品成功故事和传播素材。",
            "skill_route": "case_storytelling + audience_adaptation + material_packaging",
        },
    },
    "product_project_delivery": {
        "product__prd_requirements_docs": {
            "name": "PRD/需求/产品文档处理",
            "definition": "读取、比较、修订或生成 PRD、需求说明、产品路径、产品能力清单。",
            "skill_route": "requirements_understanding + product_doc_structuring + gap_analysis + revision",
        },
        "product__project_plan_roadmap": {
            "name": "项目计划/Roadmap/交付排期",
            "definition": "制定项目计划、上线排期、Roadmap、里程碑、交付清单和推进节奏。",
            "skill_route": "project_planning + roadmap_structuring + milestone_tracking + risk_items",
        },
        "product__meeting_notes_followups": {
            "name": "会议纪要/待办/项目沟通",
            "definition": "整理会议纪要、项目沟通、待办事项、责任人和跟进闭环。",
            "skill_route": "meeting_summarization + action_item_extraction + stakeholder_comms",
        },
        "product__solution_scenario_design": {
            "name": "业务场景/解决方案设计",
            "definition": "围绕客户业务、行业场景或产品模块设计解决方案、流程、规则或场景方案。",
            "skill_route": "scenario_analysis + solution_design + workflow_modeling + structured_proposal",
        },
        "product__research_competitive_analysis": {
            "name": "产品调研/竞品/洞察",
            "definition": "做竞品分析、行业调研、政策/商机识别、产品洞察和可行性判断。",
            "skill_route": "research_synthesis + competitive_analysis + product_insight + recommendation",
        },
        "product__artifact_presentation_delivery": {
            "name": "交付物/PPT/页面/可视化",
            "definition": "把产品或项目材料转成 PPT、HTML、卡片、答辩页、可视化页面等交付物。",
            "skill_route": "artifact_generation + information_design + presentation_structuring",
        },
    },
    "sales_bd_customer_success": {
        "sales__customer_solution_proposal": {
            "name": "客户方案/售前解决方案",
            "definition": "为客户痛点、行业场景、AI合作场景输出方案、建议和可承接范围。",
            "skill_route": "customer_context_analysis + solution_proposal + value_mapping",
        },
        "sales__partnership_contract_channel": {
            "name": "合作协议/渠道/合同",
            "definition": "生态渠道、补充协议、联合营销、代理合同、合作条款和协议审阅。",
            "skill_route": "contract_review + partnership_terms + business_risk_notes",
        },
        "sales__stakeholder_mapping_reception": {
            "name": "客户关系链/接待/政府事务",
            "definition": "客户关系链、汇报关系、接待方案、政府事务、客户拜访和高层对接。",
            "skill_route": "stakeholder_mapping + reception_planning + relationship_context",
        },
        "sales__sales_enablement_materials": {
            "name": "销售赋能/PPT/培训材料",
            "definition": "售前PPT、演讲提纲、客户培训、价传材料、调研表和销售工具。",
            "skill_route": "sales_enablement + presentation_structuring + customer_training_material",
        },
        "sales__customer_reply_followup": {
            "name": "客户回复/跟进/沟通话术",
            "definition": "客户问题回复、跟进消息、业务沟通话术和专业答复。",
            "skill_route": "customer_communication + answer_drafting + tone_control",
        },
        "sales__bd_opportunity_analysis": {
            "name": "商机/市场机会/BD策略",
            "definition": "商机评估、合作出海、客户痛点、可承接业务、业务拓展计划。",
            "skill_route": "opportunity_analysis + bd_strategy + account_planning",
        },
    },
}


ROLE_DEFAULT_SUBCLASS: dict[str, str] = {
    "engineering_it_systems": "technical_doc_research_reading",
    "executive_strategy_management": "exec__executive_reporting",
    "finance_accounting_business_ops": "finance__financial_reporting_analysis",
    "hr_org_admin_training": "hr__org_workforce_planning",
    "marketing_brand_pr_content": "marketing__content_editing_summary",
    "product_project_delivery": "product__solution_scenario_design",
    "sales_bd_customer_success": "sales__customer_solution_proposal",
}


EXTRA_CUES: dict[str, dict[str, tuple[str, ...]]] = {
    "engineering_it_systems": {
        "code_repo_debugging": ("代码", "仓库", "bug", "报错", "日志", "排障", "debug", "traceback", "脚本"),
        "frontend_ui_implementation": ("html", "页面", "前端", "ui", "jsx", "css", "可视化"),
        "devops_tooling_config": ("docker", "k8s", "部署", "安装", "配置", "cli", "token", "api key"),
        "agent_skill_prompt_engineering": ("agent", "skill", "prompt", "提示词", "system prompt"),
        "architecture_system_design_review": ("架构", "接口", "数据库", "权限", "计费", "设计文档"),
        "technical_eval_experiment": ("benchmark", "评测", "实验", "指标", "baseline"),
        "technical_data_script_processing": ("json", "csv", "表格", "数据转换", "脚本处理"),
    },
    "product_project_delivery": {
        "product__artifact_presentation_delivery": ("ppt", "html", "页面", "可视化", "展示", "卡片", "答辩", "交付物"),
        "product__prd_requirements_docs": ("prd", "需求", "产品文档", "功能清单"),
        "product__project_plan_roadmap": ("roadmap", "排期", "里程碑", "项目计划", "上线"),
        "product__meeting_notes_followups": ("会议纪要", "待办", "责任人", "跟进"),
        "product__research_competitive_analysis": ("竞品", "调研", "洞察", "可行性"),
    },
    "sales_bd_customer_success": {
        "sales__sales_enablement_materials": ("ppt", "培训", "演讲", "销售工具", "赋能"),
        "sales__customer_reply_followup": ("回复客户", "话术", "跟进", "答复"),
        "sales__partnership_contract_channel": ("合同", "协议", "渠道", "合作条款"),
        "sales__stakeholder_mapping_reception": ("接待", "拜访", "关系链", "政府事务"),
        "sales__bd_opportunity_analysis": ("商机", "bd", "市场机会", "拓展"),
    },
    "marketing_brand_pr_content": {
        "marketing__presentation_web_content": ("ppt", "html", "网页", "页面", "展示", "卡片"),
        "marketing__launch_pr_event": ("发布会", "新闻稿", "活动", "峰会", "邀请"),
        "marketing__brand_naming_identity": ("品牌", "命名", "logo", "vi"),
        "marketing__messaging_strategy": ("传播策略", "定位", "叙事", "价值主张"),
        "marketing__case_story_material": ("案例", "故事", "课程"),
    },
    "hr_org_admin_training": {
        "hr__interview_candidate_eval": ("简历", "面试", "候选人", "招聘"),
        "hr__performance_weekly_review": ("绩效", "周报", "转正", "人员评价"),
        "hr__training_learning_program": ("培训", "课程", "学习计划"),
        "hr__admin_policy_process": ("行政", "通知", "流程", "制度"),
        "hr__employee_comms_coordination": ("沟通", "协作", "冲突", "话术"),
    },
    "finance_accounting_business_ops": {
        "finance__accounting_entries_reconciliation": ("会计分录", "凭证", "科目", "借贷", "对账"),
        "finance__budget_cashflow_pricing": ("预算", "现金流", "定价", "提成"),
        "finance__policy_compliance_reimbursement": ("报销", "合规", "政策"),
        "finance__procurement_contract_ops": ("采购", "合同", "台账", "确收"),
        "finance__ops_meeting_process_docs": ("经营会议", "流程", "crm", "纪要"),
    },
    "executive_strategy_management": {
        "exec__strategy_business_model": ("战略", "商业模式", "方向", "重大决策"),
        "exec__okr_org_governance": ("okr", "组织架构", "治理", "职责"),
        "exec__fundraising_investor": ("融资", "投资人", "路演", "portfolio"),
        "exec__leadership_management_advice": ("领导力", "管理咨询", "向上沟通"),
        "exec__external_policy_market": ("政策", "市场", "供应链", "外部"),
    },
}


def role_skill_options(role_class: str) -> dict[str, dict[str, str]]:
    return ROLE_SKILL_SUBCLASSES.get(role_class, {})


def classify_role_skill_subclass(row: dict[str, Any]) -> dict[str, Any]:
    role_class = str(row.get("big_class") or row.get("role_class") or "uncertain_or_other")
    options = role_skill_options(role_class)
    if not options:
        return {
            "role_class": role_class,
            "role_definition": BIG_CLASS_DEFINITIONS.get(role_class, ""),
            "skill_subclass": "general_task",
            "skill_subclass_name": "通用任务",
            "subclass_definition": "无法稳定映射到企业职能小类的通用任务。",
            "skill_route_summary": "general_task_understanding + cautious_execution",
            "assignment_method": "no_role_specific_subclass_available",
            "assignment_score": 0,
            "assignment_reason": "role_class has no role-specific skill taxonomy.",
        }

    text = _row_text(row)
    scored: list[tuple[int, str, dict[str, str], list[str]]] = []
    for subclass_id, meta in options.items():
        score, matched = _score_subclass(role_class, subclass_id, meta, text)
        scored.append((score, subclass_id, meta, matched))
    scored.sort(key=lambda item: (item[0], _stable_preference(role_class, item[1])), reverse=True)
    best_score, subclass_id, meta, matched = scored[0]
    if best_score <= 0:
        subclass_id = ROLE_DEFAULT_SUBCLASS.get(role_class, next(iter(options)))
        meta = options[subclass_id]
        matched = []

    return {
        "role_class": role_class,
        "role_definition": BIG_CLASS_DEFINITIONS.get(role_class, ""),
        "skill_subclass": subclass_id,
        "skill_subclass_name": meta["name"],
        "subclass_definition": meta["definition"],
        "skill_route_summary": meta["skill_route"],
        "assignment_method": "role_specific_skill_route_scoring",
        "assignment_score": best_score,
        "assignment_reason": _assignment_reason(matched),
    }


def _row_text(row: dict[str, Any]) -> str:
    parts: list[str] = []
    for key in ("benchmark_prompt", "agent_prompt", "business_task", "intent_zh"):
        value = row.get(key)
        if value:
            parts.append(str(value))
    for fx in row.get("fixtures") or []:
        parts.append(" ".join(str(fx.get(k) or "") for k in ("source_path", "target_path", "type")))
    for item in row.get("expected_outputs") or []:
        if isinstance(item, dict):
            parts.append(" ".join(str(item.get(k) or "") for k in ("type", "path", "suffix")))
    return "\n".join(parts).lower()


def _score_subclass(role_class: str, subclass_id: str, meta: dict[str, str], text: str) -> tuple[int, list[str]]:
    cue_text = " ".join((meta["name"], meta["definition"], meta["skill_route"])).lower()
    cues = set(EXTRA_CUES.get(role_class, {}).get(subclass_id, ()))
    cues.update(_tokens(cue_text))
    score = 0
    matched: list[str] = []
    for cue in sorted(cues, key=len, reverse=True):
        if len(cue) < 2:
            continue
        if cue.lower() in text:
            matched.append(cue)
            score += 3 if cue in EXTRA_CUES.get(role_class, {}).get(subclass_id, ()) else 1
    return score, matched[:12]


def _tokens(text: str) -> set[str]:
    out = set(re.findall(r"[a-zA-Z][a-zA-Z_+\-]{2,}", text.lower()))
    for token in re.split(r"[，。、；：/\s+]+", text):
        token = token.strip()
        if len(token) >= 2:
            out.add(token)
    return out


def _stable_preference(role_class: str, subclass_id: str) -> int:
    options = list(role_skill_options(role_class))
    try:
        return len(options) - options.index(subclass_id)
    except ValueError:
        return 0


def _assignment_reason(matched: list[str]) -> str:
    if matched:
        return "matched role-local skill cues: " + ", ".join(matched[:8])
    return "no strong cue matched; used role-local default subclass."
