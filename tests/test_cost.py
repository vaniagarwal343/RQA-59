import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import score_run  # noqa: E402


def test_every_arm_gets_a_cost():
    from rqa60 import clients
    sample = {"exa": {"costDollars": {"total": 0.007}}, "valyu": {"total_deduction_dollars": 0.002, "results": [{}]},
              "keenable": {"usage": {"cost": {"amount": "0.004"}}}, "firecrawl": {"creditsUsed": 2},
              "parallel": {}, "linkup": {}, "perplexity": {"id": "x", "results": []}}
    for arm in clients.arms():
        cost, src = score_run.reported_cost(arm, sample[clients.vendor_of(arm)])
        if cost is None:
            cost = score_run.DOCUMENTED.get(clients.vendor_of(arm))
        assert cost is not None, arm


def test_valyu_no_results_costs_zero():
    resp = {"success": True, "error": "No results found for query", "error_type": "no_data_available", "results": []}
    assert score_run.reported_cost("valyu_academic", resp) == (0.0, "no_results_per_result_pricing")
