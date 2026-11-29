from orchestrator.nodes import log_investigator_node

from orchestrator.state import PipelineState


state: PipelineState = {
    "pipeline_logs": [
        "INFO: Pipeline started",
        "ERROR: Out of memory while processing records"
    ],

    "data_metrics": {},

    "log_result": {},
    "quality_result": {},
    "remediation_result": {},
    "validation_result": {}
}


result = log_investigator_node(state)

print("\nNODE OUTPUT:")
print(result)