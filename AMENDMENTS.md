# Amendments

Changes after the freeze, newest last. None may be made after scores have been seen.

| date | change | reason |
|---|---|---|
| 2026-12-14 17:41 IST | Cost reporting in scripts/score_run.py: Perplexity is priced at its documented $0.005 per request (its responses carry no cost), and a Valyu call that returns no results is priced $0 (Valyu bills per result and omits the cost field then). Tests in tests/test_cost.py. No search record, judgment or score changes. | The owner asked to confirm cost and latency are recorded; during the main run's searches the check found these two calls had no cost. Made before any main-run score existed. |
| 2026-12-14 21:20 IST | Main-run question 174539438341855715-s3 (Life & Earth Sciences: how coronavirus spike glycoproteins facilitate SARS-CoV-2 entry into host cells) is dropped for all ten arms: never judged or scored, leaving 59 questions (config/dropped_main.json). Its search records stay in data/runs/main. STOP 3's first 10 questions are the first 10 in run order after the drop, as score_run already selects them. scripts/process_run.py gains --skip-qid, used to process the other questions while the decision was pending. | Opus 5.5's safety filter refused the main judge's survey call 4 times for one document of this question (in a Firecrawl result list), which stopped processing. Same handling as RQA-99's amendment 2. Owner's decision, made before any main-run score existed. |
| 2026-12-14 21:25 IST | STOP 3 (pause after the main run's first 10 questions, kept by D55) is waived: the main run is judged and scored in full without the pause. | Owner's instruction during processing, before any main-run score existed. |
| 2026-12-15 07:52 IST | The study is renamed RQA-59, and the package rqa60 becomes rqa59. Protocol entries and earlier amendments keep the old name. | 59 questions were scored. A name change only: no question, setting, judgment or score changes. |
