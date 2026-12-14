# RQA-60

A rerun of RQA-99's method on 60 new ResearchQA questions, with every search API's settings made like-for-like. RQA-99 ran Exa and Valyu with research filters and Firecrawl without its own, so its configs did not match. Here each vendor with a built-in research or academic setting runs twice, at defaults and with that setting on.

Status: main run complete (59 questions scored; one dropped under amendment 2). Results in results/RESULTS.md and results/results.json.

## Arms

| arm | vendor | setting |
|---|---|---|
| exa | Exa | defaults (+ highlights, D10) |
| exa_research | Exa | `category: "publication"` |
| valyu | Valyu | defaults |
| valyu_academic | Valyu | `included_sources: ["academic"]` |
| parallel | Parallel | defaults |
| linkup | Linkup | defaults (`depth: "fast"`, D15) |
| keenable | Keenable | defaults |
| firecrawl | Firecrawl | defaults |
| firecrawl_research | Firecrawl | `categories: ["research"]` |
| perplexity | Perplexity Search API | defaults |

Parallel, Linkup, Keenable and Perplexity have no built-in research setting (docs checked 2026-12-14). The exact requests are in `config/apis.json`, and the decisions are in `config/protocol.json` (D42 on).

The method (draw, tagging, fetching, judging, scoring) is RQA-99's; see `config/protocol.json`.
