
from agents.log_investigator import investigate_logs
from agents.data_quality_agent import analyze_data_quality
from agents.remediation_agent import recommend_actions
from agents.validation_agent import validate_actions


pipeline_logs = [
    "INFO: Pipeline started",
    "INFO: Reading customer data",
    "ERROR: Out of memory while processing records",
    "WARNING: Pipeline execution stopped"
]


data_metrics = {
    "total_records": 10000,
    "processed_records": 7500,
    "null_records": 800,
    "duplicate_records": 120,
    "missing_records": 2500
}


# AGENT 1: Investigate pipeline logs

log_result = investigate_logs(pipeline_logs)


# AGENT 2: Analyze data quality

quality_result = analyze_data_quality(data_metrics)


# AGENT 3: Generate remediation recommendations

remediation_result = recommend_actions(
    log_result,
    quality_result
)


# AGENT 4: Validate recommendations

validation_result = validate_actions(
    remediation_result
)


# FINAL SYSTEM REPORT

print("\n========== MULTI-AGENT FINAL REPORT ==========")

print("\nROOT CAUSE:")
print(log_result["root_cause"])

print("\nDATA QUALITY:")
print(quality_result["quality_status"])

print("\nAPPROVED ACTIONS:")

for action in validation_result["approved_actions"]:
    print("-", action)

print("\nACTIONS REQUIRING HUMAN REVIEW:")

for action in validation_result["human_review_actions"]:
    print("-", action)

print("\nREJECTED ACTIONS:")

for action in validation_result["rejected_actions"]:
    print("-", action)

print("\nHuman approval required:",
      validation_result["human_approval_required"])
