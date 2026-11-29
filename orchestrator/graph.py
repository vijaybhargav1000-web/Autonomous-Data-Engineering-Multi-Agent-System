
from langgraph.graph import StateGraph, START, END

from orchestrator.state import PipelineState
from orchestrator.nodes import (
    log_investigator_node,
    data_quality_node,
    remediation_node,
    validation_node
)

# Create graph
builder = StateGraph(PipelineState)

# Register agent nodes
builder.add_node("log_investigator", log_investigator_node)
builder.add_node("data_quality", data_quality_node)
builder.add_node("remediation", remediation_node)
builder.add_node("validation", validation_node)

# Define execution flow
builder.add_edge(START, "log_investigator")
builder.add_edge("log_investigator", "data_quality")
builder.add_edge("data_quality", "remediation")
builder.add_edge("remediation", "validation")
builder.add_edge("validation", END)

# Compile graph
graph = builder.compile()
