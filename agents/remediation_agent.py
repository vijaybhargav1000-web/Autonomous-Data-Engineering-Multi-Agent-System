
def recommend_actions(
    log_result: dict,
    quality_result: dict
) -> dict:

    print("\n[REMEDIATION AGENT] Started analysis")

    recommendations = []

    # Analyze pipeline failure

    root_cause = log_result["root_cause"]

    if root_cause == "Memory resource exhaustion":
        recommendations.append(
            "Optimize memory usage during data processing"
        )

        recommendations.append(
            "Review Spark partition sizes and executor memory"
        )

    elif root_cause == "Database connection timeout":
        recommendations.append(
            "Check database connectivity and network latency"
        )

    elif root_cause == "Database access permission issue":
        recommendations.append(
            "Verify database credentials and access permissions"
        )

    # Analyze data quality issues

    issues = quality_result["issues"]

    if "High null records" in issues:
        recommendations.append(
            "Investigate null values and apply appropriate handling"
        )

    if "Duplicate records detected" in issues:
        recommendations.append(
            "Identify duplicate business keys and deduplicate records"
        )

    if "Missing records detected" in issues:
        recommendations.append(
            "Investigate missing records and reconcile source counts"
        )

    if "Incomplete processing detected" in issues:
        recommendations.append(
            "Investigate failed records before considering reprocessing"
        )

    # Prepare output

    result = {
        "agent_name": "Remediation Agent",
        "root_cause": root_cause,
        "recommendations": recommendations,
        "total_recommendations": len(recommendations)
    }

    print("Recommendations generated:", len(recommendations))

    for action in recommendations:
        print("-", action)

    return result
