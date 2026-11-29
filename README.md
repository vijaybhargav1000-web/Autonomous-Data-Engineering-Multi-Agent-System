# Autonomous Data Engineering Multi-Agent System

## Overview

Imagine a production data pipeline failing at 2 AM. The engineering team needs to understand what went wrong, identify data quality issues and decide what needs to be fixed.

I started building this project to explore how multiple specialized agents can work together to handle that kind of situation.

The idea is simple: instead of depending on one application to handle everything, each agent is responsible for a specific task. They share their findings, recommend possible solutions and validate those recommendations before any corrective action is considered.

This project is being developed incrementally, starting with Python-based agents and moving towards LangGraph orchestration and LLM-powered agent workflows.

## What does the system do?

The current prototype simulates a data pipeline failure investigation.

It performs four main activities:

1. **Log Investigation:** Reads pipeline logs, identifies errors and warnings, and determines a possible root cause.
2. **Data Quality Analysis:** Checks null records, duplicate records, missing records and incomplete processing.
3. **Remediation Recommendations:** Uses the investigation results to suggest possible corrective actions.
4. **Action Validation:** Reviews the recommendations and separates them into approved
