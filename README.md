# ACUMEN Sandbox

<p align="center">
  <img src="logo.png" alt="ACUMEN Sandbox Logo" width="900" />
</p>

ACUMEN Sandbox is the agentic evaluation environment for the ACUMEN benchmark by SAGEA. This benchmark provides a safe and rigorous way to evaluate agent capabilities across multiple domains using comprehensive task specifications, mock APIs, and error injection capabilities.

## Domains

ACUMEN Sandbox includes four built-in domains:

1. **Enterprise**: Standard enterprise workflow tasks with tools for managing tasks, databases, and communications (`create_task`, `get_task`, `update_task`, `query_db`, `retrieve_doc`, `schedule_meeting`, `send_email_stub`).
2. **Code Execution**: Software development workflow tasks that utilize mock APIs for running and evaluating code (`run_code`, `run_tests`, `read_file`, `write_file`, `install_package`, `get_error_trace`).
3. **Data Retrieval**: Data analysis and retrieval tasks providing mock databases and filters (`search_index`, `query_table`, `aggregate_results`, `filter_data`, `export_results`).
4. **File Management**: File and document management tasks simulating complex file system operations (`list_files`, `read_file`, `write_file`, `move_file`, `compress_files`, `get_metadata`).

Each domain exposes these tools along with corresponding placeholder tasks.

*Note: Official task specifications are not included in this public repository. Evaluation is conducted internally by SAGEA.*

## Features

### Error Injection
The sandbox includes an `ErrorInjector` system to evaluate agent resilience. It can randomly or deterministically inject errors into environment responses, such as `tool_failure`, `wrong_return_type`, `contradictory_output`, or `timeout_simulation`.

### Step Efficiency
The `StepEfficiencyLogger` tracks all tool interactions. Once an agent concludes its task, an efficiency score is computed using the ratio of optimal to actual steps taken.

### Evaluator and Scorer
The environment utilizes an `evaluator.py` that handles agent interaction with tasks, validating success conditions upon completion. The `scorer.py` consolidates these results, outputting the comprehensive ACUMEN-A score based on the performance formula.

> **ACUMEN-A scores are cross-tier.** All models are compared globally on agentic capability regardless of parameter count. Only ACUMEN-E efficiency scores are tier-normalized. See [acumen-eval](../acumen-eval/) for tier normalization implementation.

## Task Schema

Tasks are stored in `tasks.jsonl` within each domain using the following schema:
```json
{
  "id": "task_identifier",
  "domain": "enterprise",
  "goal": "Descriptive task goal",
  "initial_state": {},
  "available_tools": [],
  "success_condition": {},
  "optimal_steps": 5,
  "difficulty": "1-3"
}
```

## Adding New Tasks
To add a new task, define its initial state context, list the available tools from the domain's `tools.py`, set the success condition validators, and append the JSON string to the domain's `tasks.jsonl` file.

## Usage Example

```python
from acumen_sandbox import AcumenSandbox, ErrorInjector, StepEfficiencyLogger

sandbox = AcumenSandbox(domain="enterprise", task_id="example_task_1")
result = sandbox.run(agent_strategy="tool-calling", model="sagea-model-identifier")

print(f"Task completion: {result.completed}")
print(f"Efficiency Ratio: {result.efficiency_ratio}")
```

## Contact
For more information, please visit [sagea.space](https://sagea.space).
