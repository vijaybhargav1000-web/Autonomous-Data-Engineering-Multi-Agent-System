
def validate_actions(remediation_result: dict) -> dict:

    print("\n[VALIDATION AGENT] Reviewing recommendations")

    approved_actions = []
    rejected_actions = []
    human_review_actions = []

    dangerous_keywords = [
        "delete",
        "drop",
        "truncate",
        "overwrite",
        "remove all"
    ]

    for action in remediation_result["recommendations"]:

        action_lower = action.lower()

        if any(
            keyword in action_lower
            for keyword in dangerous_keywords
        ):
            rejected_actions.append(action)

        elif any(
            keyword in action_lower
            for keyword in ["deduplicate", "reprocessing", "reprocess"]
        ):
            human_review_actions.append(action)

        else:
            approved_actions.append(action)

    result = {
        "agent_name": "Validation Agent",
        "approved_actions": approved_actions,
        "rejected_actions": rejected_actions,
        "human_review_actions": human_review_actions,
        "human_approval_required": True
    }

    print("Approved:", len(approved_actions))
    print("Rejected:", len(rejected_actions))
    print("Requires human review:", len(human_review_actions))

    return result
