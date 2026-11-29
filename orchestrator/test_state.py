from orchestrator.state import PipelineState


state: PipelineState = {
    "pipeline_logs": [
        "INFO: Pipeline started",
        "ERROR: Out of memory"
    ],

    "data_metrics": {
        "total_records": 10000,
        "processed_records": 7500,
        "null_records": 800,
        "duplicate_records": 120,
        "missing_records": 2500
    },

    "log_result": {},
    "quality_result": {},
    "remediation_result": {},
    "validation_result": {}
}


print("SHARED STATE INITIALIZED")
print(state)