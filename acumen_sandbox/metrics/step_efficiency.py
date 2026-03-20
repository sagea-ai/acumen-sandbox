from typing import Dict, Any, List
from dataclasses import dataclass
import time

@dataclass
class StepEfficiencyResult:
    completed: bool
    actual_steps: int
    optimal_steps: int
    efficiency_ratio: float
    tool_call_log: List[Dict[str, Any]]

class StepEfficiencyLogger:
    def __init__(self, optimal_steps: int):
        self.optimal_steps = optimal_steps
        self.tool_call_log = []
        self.actual_steps = 0

    def log_call(self, tool_name: str, input_data: Any, output_data: Any, step_number: int):
        self.tool_call_log.append({
            "tool_name": tool_name,
            "input": input_data,
            "output": output_data,
            "step_number": step_number,
            "timestamp": time.time()
        })
        self.actual_steps += 1

    def compute(self, completed: bool) -> StepEfficiencyResult:
        if self.actual_steps == 0:
            ratio = 0.0
        else:
            ratio = self.optimal_steps / self.actual_steps
            
        return StepEfficiencyResult(
            completed=completed,
            actual_steps=self.actual_steps,
            optimal_steps=self.optimal_steps,
            efficiency_ratio=ratio,
            tool_call_log=self.tool_call_log
        )
