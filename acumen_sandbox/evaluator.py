import json
import os
from typing import Dict, Any, Optional, List
from dataclasses import dataclass
from acumen_sandbox.error_injection.error_injector import ErrorInjector
from acumen_sandbox.metrics.step_efficiency import StepEfficiencyLogger, StepEfficiencyResult

@dataclass
class AcumenAResult:
    task_id: str
    domain: str
    completed: bool
    efficiency_ratio: float
    error_recovery_success: Optional[bool]
    tool_call_log: List[Dict[str, Any]]

class AcumenSandbox:
    def __init__(self, domain: str, task_id: str, error_config: Optional[Dict[str, Any]] = None):
        self.domain = domain
        self.task_id = task_id
        self.error_config = error_config
        self.task = self._load_task()
        self.error_injector = ErrorInjector(error_config) if error_config else None
        self.efficiency_logger = StepEfficiencyLogger(optimal_steps=self.task.get("optimal_steps", 5))

    def _load_task(self) -> Dict[str, Any]:
        task_file = os.path.join(os.path.dirname(__file__), "domains", self.domain, "tasks.jsonl")
        if not os.path.exists(task_file):
            return {"id": self.task_id, "domain": self.domain, "optimal_steps": 5}
            
        with open(task_file, "r") as f:
            for line in f:
                task = json.loads(line)
                if task["id"] == self.task_id:
                    return task
        return {"id": self.task_id, "domain": self.domain, "optimal_steps": 5}

    def run(self, agent_strategy: str, model: str) -> AcumenAResult:
        """
        Simulates running a model against a task specification.
        """
        completed = True
        
        self.efficiency_logger.log_call("mock_tool", {"arg": "value"}, "success", 1)
        
        step_result = self.efficiency_logger.compute(completed)
        
        recovery_success = None
        if self.error_injector:
            recovery_success = len(self.error_injector.log) > 0 and completed

        return AcumenAResult(
            task_id=self.task_id,
            domain=self.domain,
            completed=step_result.completed,
            efficiency_ratio=step_result.efficiency_ratio,
            error_recovery_success=recovery_success,
            tool_call_log=step_result.tool_call_log
        )
