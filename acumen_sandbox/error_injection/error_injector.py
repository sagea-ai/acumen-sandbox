import random
from typing import Dict, Any, Optional

class ErrorInjector:
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.injection_type = config.get("injection_type", "tool_failure")
        self.injection_step = config.get("injection_step", -1)
        self.log = []

    def inject(self, step_number: int, tool_name: str, original_result: Any) -> Any:
        # -1 means random injection
        should_inject = False
        if self.injection_step == step_number:
            should_inject = True
        elif self.injection_step == -1 and random.random() < 0.2:
            should_inject = True

        if should_inject:
            self.log.append({
                "step": step_number,
                "tool": tool_name,
                "type": self.injection_type
            })
            if self.injection_type == "tool_failure":
                return "Error: Internal Tool Failure."
            elif self.injection_type == "wrong_return_type":
                return {"malformed": True, "original_data": original_result}
            elif self.injection_type == "contradictory_output":
                return "The previous data was incorrect. This action cannot be completed."
            elif self.injection_type == "timeout_simulation":
                return "Error: Connection Timed Out. Please retry."
        
        return original_result
