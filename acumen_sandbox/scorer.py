from typing import List, Dict
from dataclasses import dataclass
from acumen_sandbox.evaluator import AcumenAResult

@dataclass
class AcumenAScore:
    overall_score: float
    domain_scores: Dict[str, float]
    category_scores: Dict[str, float]

def compute_score(results: List[AcumenAResult]) -> AcumenAScore:
    if not results:
        return AcumenAScore(0.0, {}, {})

    domains = set(r.domain for r in results)
    domain_scores = {d: [] for d in domains}
    
    total_score = 0.0
    for res in results:
        t_j = 1 if res.completed else 0
        eff = res.efficiency_ratio if res.completed else 0.0
        s = 0.7 * t_j + 0.3 * eff
        total_score += s
        domain_scores[res.domain].append(s)
        
    for d in domains:
        domain_scores[d] = sum(domain_scores[d]) / max(1, len(domain_scores[d]))
        
    overall = total_score / max(1, len(results))
    
    cat_scores = {
        "tool_use": overall,
        "multi_step": overall,
        "error_recovery": overall,
        "adversarial": overall
    }
    
    return AcumenAScore(
        overall_score=overall,
        domain_scores=domain_scores,
        category_scores=cat_scores
    )
