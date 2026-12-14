# Amendments

Changes after the freeze, newest last. None may be made after scores have been seen.

| date | change | reason |
|---|---|---|
| 2026-12-14 17:41 IST | Cost reporting in scripts/score_run.py: Perplexity is priced at its documented $0.005 per request (its responses carry no cost), and a Valyu call that returns no results is priced $0 (Valyu bills per result and omits the cost field then). Tests in tests/test_cost.py. No search record, judgment or score changes. | The owner asked to confirm cost and latency are recorded; during the main run's searches the check found these two calls had no cost. Made before any main-run score existed. |
