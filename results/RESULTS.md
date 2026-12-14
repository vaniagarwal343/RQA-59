**Settings note.** Every arm was called on its vendor's normal search endpoint with the raw question. Exa, Valyu and Firecrawl each ran twice: at defaults, and with their built-in research setting on (`exa_research`: `category: "publication"`; `valyu_academic`: `included_sources: ["academic"]`; `firecrawl_research`: `categories: ["research"]`). Parallel, Linkup, Keenable and Perplexity have no such setting and ran at defaults. Compare research arms with research arms and default arms with default arms. Exact requests are in `config/apis.json`.

| config | FOUND | 95% CI | HANDED_OVER | 95% CI | SURVEYS_KEPT | 95% CI |
|---|---:|---|---:|---|---:|---|
| exa | 0.703 | 0.624–0.780 | 0.658 | 0.575–0.740 | 0.874 | 0.839–0.907 |
| exa_research | 0.702 | 0.626–0.771 | 0.664 | 0.586–0.739 | 0.817 | 0.767–0.863 |
| valyu | 0.583 | 0.493–0.671 | 0.577 | 0.490–0.663 | 0.783 | 0.734–0.829 |
| valyu_academic | 0.191 | 0.121–0.268 | 0.247 | 0.176–0.320 | 0.375 | 0.281–0.470 |
| parallel | 0.727 | 0.654–0.796 | 0.616 | 0.539–0.687 | 0.858 | 0.820–0.893 |
| linkup | 0.601 | 0.508–0.690 | 0.515 | 0.430–0.599 | 0.833 | 0.793–0.873 |
| keenable | 0.704 | 0.627–0.775 | 0.715 | 0.645–0.781 | 0.845 | 0.807–0.882 |
| firecrawl | 0.550 | 0.462–0.634 | 0.170 | 0.117–0.227 | 0.749 | 0.680–0.814 |
| firecrawl_research | 0.563 | 0.468–0.656 | 0.193 | 0.145–0.245 | 0.643 | 0.545–0.735 |
| perplexity | 0.709 | 0.635–0.780 | 0.702 | 0.629–0.770 | 0.863 | 0.828–0.896 |

| a | b | FOUND diff | 95% CI | verdict |
|---|---|---:|---|---|
| exa | exa_research | +0.001 | -0.040–+0.041 | tie |
| exa | firecrawl | +0.153 | +0.098–+0.212 | exa higher |
| exa | firecrawl_research | +0.140 | +0.074–+0.212 | exa higher |
| exa | keenable | -0.001 | -0.055–+0.050 | tie |
| exa | linkup | +0.102 | +0.031–+0.176 | exa higher |
| exa | parallel | -0.024 | -0.086–+0.037 | tie |
| exa | perplexity | -0.006 | -0.059–+0.047 | tie |
| exa | valyu | +0.120 | +0.060–+0.183 | exa higher |
| exa | valyu_academic | +0.512 | +0.411–+0.609 | exa higher |
| exa_research | firecrawl | +0.152 | +0.088–+0.217 | exa_research higher |
| exa_research | firecrawl_research | +0.139 | +0.064–+0.219 | exa_research higher |
| exa_research | keenable | -0.002 | -0.065–+0.061 | tie |
| exa_research | linkup | +0.101 | +0.022–+0.180 | exa_research higher |
| exa_research | parallel | -0.026 | -0.099–+0.050 | tie |
| exa_research | perplexity | -0.008 | -0.063–+0.047 | tie |
| exa_research | valyu | +0.119 | +0.048–+0.192 | exa_research higher |
| exa_research | valyu_academic | +0.511 | +0.409–+0.608 | exa_research higher |
| firecrawl | firecrawl_research | -0.013 | -0.088–+0.062 | tie |
| firecrawl | keenable | -0.154 | -0.224–-0.085 | keenable higher |
| firecrawl | linkup | -0.051 | -0.132–+0.038 | tie |
| firecrawl | parallel | -0.177 | -0.247–-0.111 | parallel higher |
| firecrawl | perplexity | -0.159 | -0.227–-0.096 | perplexity higher |
| firecrawl | valyu | -0.033 | -0.100–+0.034 | tie |
| firecrawl | valyu_academic | +0.359 | +0.258–+0.457 | firecrawl higher |
| firecrawl_research | keenable | -0.141 | -0.220–-0.068 | keenable higher |
| firecrawl_research | linkup | -0.038 | -0.132–+0.056 | tie |
| firecrawl_research | parallel | -0.164 | -0.251–-0.083 | parallel higher |
| firecrawl_research | perplexity | -0.146 | -0.231–-0.062 | perplexity higher |
| firecrawl_research | valyu | -0.020 | -0.109–+0.070 | tie |
| firecrawl_research | valyu_academic | +0.372 | +0.253–+0.486 | firecrawl_research higher |
| keenable | linkup | +0.103 | +0.031–+0.179 | keenable higher |
| keenable | parallel | -0.023 | -0.080–+0.033 | tie |
| keenable | perplexity | -0.005 | -0.062–+0.051 | tie |
| keenable | valyu | +0.121 | +0.064–+0.182 | keenable higher |
| keenable | valyu_academic | +0.513 | +0.418–+0.607 | keenable higher |
| linkup | parallel | -0.126 | -0.199–-0.060 | parallel higher |
| linkup | perplexity | -0.108 | -0.183–-0.037 | perplexity higher |
| linkup | valyu | +0.018 | -0.049–+0.086 | tie |
| linkup | valyu_academic | +0.410 | +0.292–+0.525 | linkup higher |
| parallel | perplexity | +0.018 | -0.044–+0.081 | tie |
| parallel | valyu | +0.144 | +0.081–+0.215 | parallel higher |
| parallel | valyu_academic | +0.536 | +0.446–+0.628 | parallel higher |
| perplexity | valyu | +0.126 | +0.067–+0.188 | perplexity higher |
| perplexity | valyu_academic | +0.518 | +0.421–+0.614 | perplexity higher |
| valyu | valyu_academic | +0.392 | +0.290–+0.491 | valyu higher |

<!-- judge_agreement.py -->
| subset | documents | point judgments | agreement | kappa | claude yes | codex yes |
|---|---:|---:|---:|---:|---:|---:|
| found | 314 | 2194 | 0.887 | 0.736 | 734 | 605 |
| handed_over | 275 | 1927 | 0.901 | 0.715 | 502 | 349 |
| all | 589 | 4121 | 0.894 | 0.729 | 1236 | 954 |

| judge | model | scope | documents | claimed yes | quote verified | quote-match |
|---|---|---|---:|---:|---:|---:|
| claude | claude-opus-5-5 | all | 5888 | 13414 | 13069 | 0.974 |
| claude | claude-opus-5-5 | sample | 589 | 1269 | 1236 | 0.974 |
| codex | gpt-6.1-terra | sample | 589 | 968 | 954 | 0.986 |
