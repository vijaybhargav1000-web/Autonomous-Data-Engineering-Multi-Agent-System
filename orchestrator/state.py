
from typing import TypedDict


class PipelineState(TypedDict):

    # Initial inputs
    pipeline_logs: list[str]
    data_metrics: dict

    # Agent 1 output
    log_result: dict

    # Agent 2 output
    quality_result: dict

    # Agent 3 output
    remediation_result: dict

    # Agent 4 output
    validation_result: dict
