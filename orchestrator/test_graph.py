from orchestrator.graph import graph


initial_state = {
    "pipeline_logs": [
        "INFO: Pipeline started",
        "ERROR: Out of memory while processing records"
    ],

    "data_metrics": { "total_records": 10000,
    "processed_records": 7500,
    "null_records": 800,
    "duplicate_records": 120,
    "missing_records": 2500},

    "log_result": {},
    "quality_result": {},
    "remediation_result": {},
    "validation_result": {}
}


result = graph.invoke(initial_state)


print("\n========== FINAL GRAPH RESULT ==========")

print("Root Cause:", result["log_result"]["root_cause"])
print("Severity:", result["log_result"]["severity"])
print("Data Quality:", result["quality_result"]["quality_status"])

print("\nApproved Actions:")
for action in result["validation_result"]["approved_actions"]:
    print("-", action)

print("\nRejected Actions:")
for action in result["validation_result"]["rejected_actions"]:
    print("-", action)

print("\nHuman Review Actions:")
for action in result["validation_result"]["human_review_actions"]:
    print("-", action)