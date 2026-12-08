from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
for relative in [
    "shared",
    "part5_portfolio/tier1_tools/chapter54_document_qa/backend",
    "part5_portfolio/tier1_tools/chapter55_email_assistant",
    "part5_portfolio/tier1_tools/chapter56_meeting_summariser",
    "part5_portfolio/tier1_tools/chapter57_resume_analyzer",
    "part5_portfolio/tier2_systems/chapter58_domain_rag",
    "part5_portfolio/tier2_systems/chapter59_domain_specific_fine_tuning",
    "part5_portfolio/tier2_systems/chapter60_tool_agent",
    "part5_portfolio/tier3_autonomous/chapter61_github_repository_agent",
    "part5_portfolio/tier3_autonomous/chapter62_research_agent",
    "capstone",
    "part5_portfolio/additional_practice/project10_csv_quality_auditor",
    "part5_portfolio/additional_practice/project11_support_ticket_triage",
    "part5_portfolio/additional_practice/project12_rag_evaluation_lab",
    "part5_portfolio/additional_practice/project13_ai_usage_cost_monitor",
    "part5_portfolio/additional_practice/project14_pii_redaction_auditor",
]:
    candidate = str(ROOT / relative)
    if candidate not in sys.path:
        sys.path.insert(0, candidate)
