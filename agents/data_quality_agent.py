
def analyze_data_quality(metrics: dict) -> dict:

    print("\n[DATA QUALITY AGENT] Started analysis")

    total = metrics["total_records"]
    processed = metrics["processed_records"]
    nulls = metrics["null_records"]
    duplicates = metrics["duplicate_records"]
    missing = metrics["missing_records"]

    # Step 1: Calculate percentages

    if total <= 0:
        raise ValueError("Total records must be greater than zero")

    null_percentage = (nulls / total) * 100

    duplicate_percentage = (duplicates / total) * 100

    missing_percentage = (missing / total) * 100

    # Step 2: Identify quality issues

    issues = []

    if null_percentage > 5:
        issues.append("High null records")

    if duplicate_percentage > 0:
        issues.append("Duplicate records detected")

    if missing > 0:
        issues.append("Missing records detected")

    if processed < total:
        issues.append("Incomplete processing detected")

    # Step 3: Determine quality status

    if null_percentage > 20 or missing_percentage > 20:
        status = "CRITICAL"

    elif issues:
        status = "WARNING"

    else:
        status = "HEALTHY"

    # Step 4: Prepare structured output

    result = {
        "agent_name": "Data Quality Agent",
        "total_records": total,
        "processed_records": processed,
        "null_percentage": round(null_percentage, 2),
        "duplicate_percentage": round(duplicate_percentage, 2),
        "missing_percentage": round(missing_percentage, 2),
        "issues": issues,
        "quality_status": status
    }

    print("Null percentage:", null_percentage)
    print("Duplicate percentage:", duplicate_percentage)
    print("Missing percentage:", missing_percentage)
    print("Quality status:", status)

    return result
