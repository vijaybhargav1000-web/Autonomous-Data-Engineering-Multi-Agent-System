
import re


def investigate_logs(logs: list[str]) -> dict:

    print("\n[LOG INVESTIGATOR] Started investigation")

    # Step 1: Identify error messages
    errors = [
        log for log in logs
        if "ERROR" in log.upper()
    ]

    # Step 2: Identify warnings
    warnings = [
        log for log in logs
        if "WARNING" in log.upper()
    ]

    # Step 3: Classify the error
    root_cause = "Unknown error"
    severity = "MEDIUM"

    combined_logs = " ".join(errors).lower()

    if "timeout" in combined_logs:
        root_cause = "Database connection timeout"
        severity = "HIGH"

    elif "permission denied" in combined_logs:
        root_cause = "Database access permission issue"
        severity = "HIGH"

    elif "out of memory" in combined_logs:
        root_cause = "Memory resource exhaustion"
        severity = "CRITICAL"

    elif "file not found" in combined_logs:
        root_cause = "Source file missing"
        severity = "HIGH"

    elif errors:
        root_cause = "Application execution failure"

    # Step 4: Prepare investigation result
    result = {
        "agent_name": "Log Investigator",
        "total_errors": len(errors),
        "total_warnings": len(warnings),
        "errors": errors,
        "warnings": warnings,
        "root_cause": root_cause,
        "severity": severity
    }

    print("Errors found:", len(errors))
    print("Root cause:", root_cause)
    print("Severity:", severity)

    return result
