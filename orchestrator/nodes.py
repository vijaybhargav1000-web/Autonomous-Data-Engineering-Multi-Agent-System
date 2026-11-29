
from agents.log_investigator import investigate_logs
from agents.data_quality_agent import analyze_data_quality
from agents.remediation_agent import recommend_actions
from agents.validation_agent import validate_actions

from orchestrator.state import PipelineState


def log_investigator_node(state: PipelineState) -> dict:

    print("\n[LANGGRAPH] Executing Log Investigator Node")

    result = investigate_logs(state["pipeline_logs"])

    return {
        "log_result": result
    }


def data_quality_node(state: PipelineState) -> dict:

    print("\n[LANGGRAPH] Executing Data Quality Node")

    result = analyze_data_quality(state["data_metrics"])

    return {
        "quality_result": result
    }


def remediation_node(state: PipelineState) -> dict:

    print("\n[LANGGRAPH] Executing Remediation Node")

    result = recommend_actions(
        state["log_result"],
        state["quality_result"]
    )

    return {
        "remediation_result": result
    }
def validation_node(state: PipelineState) -> dict:

    print("\n[LANGGRAPH] Executing Validation Node")

    result = validate_actions(
        state["remediation_result"]
    )

    return {
        "validation_result": result
    }