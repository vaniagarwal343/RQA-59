# RQA-59

How well do search APIs find the evidence behind answers to research questions? RQA-59 sends 59 research questions to seven search APIs (ten configurations) and measures how much of an expert answer each one's results can support.

It follows a previous study with new questions and corrected settings. In that study, Exa and Valyu were limited to academic sources while the other APIs, Firecrawl included, searched the whole web, so the comparison was not like-for-like. Here every vendor with a built-in research or academic setting runs twice, once at its defaults and once with that setting on. Perplexity's Search API is added.

The study was named RQA-60 until 2026-12-15, and the protocol and earlier amendments use that name. 60 questions were drawn and 59 scored; one was dropped before judging (amendment 2).

## Results

FOUND is the headline score: the share of an expert answer's points that at least one returned document supports, averaged over 59 questions. Bold arms are tied with each other at the top, by the pairwise test described under "How to read the results".

| arm | FOUND | 95% CI | cost per call | median latency |
|---|---:|---|---:|---:|
| parallel | **0.727** | 0.654–0.796 | $0.0050 | 1.9 s |
| perplexity | **0.709** | 0.635–0.780 | $0.0050 | 0.6 s |
| keenable | **0.704** | 0.627–0.775 | $0.0040 | 0.9 s |
| exa | **0.703** | 0.624–0.780 | $0.0070 | 1.9 s |
| exa_research | **0.702** | 0.626–0.771 | $0.0070 | 0.7 s |
| linkup | 0.601 | 0.508–0.690 | $0.0050 | 1.8 s |
| valyu | 0.583 | 0.493–0.671 | $0.0028 | 11.6 s |
| firecrawl_research | 0.563 | 0.468–0.656 | $0.0066 | 4.8 s |
| firecrawl | 0.550 | 0.462–0.634 | $0.0076 | 5.0 s |
| valyu_academic | 0.191 | 0.121–0.268 | $0.0014 | 7.8 s |

- **The top five tie.** Parallel, Perplexity, Keenable and both Exa arms cannot be told apart. Each is ahead of every other arm.
- **Linkup, Valyu and both Firecrawl arms form a second group.** They tie with each other.
- **The research settings:**
  - Exa: no change (0.703 against 0.702, a tie).
  - Firecrawl: no change (0.550 against 0.563, a tie). Even with its research setting on, Firecrawl stays about 0.14 below Exa.
  - Valyu: a large drop (0.583 to 0.191). With `included_sources: ["academic"]`, Valyu returned only PubMed and arXiv pages, returned nothing for 5 of the 59 questions, and often returned the same paper under several URLs. That left about 2 usable documents per question.

All three scores, the pairwise verdicts and the judge tables are in `results/RESULTS.md`; everything else is in `results/results.json`.

## What it measures

An agent answering a research question can only use what its search API hands back. RQA-59 asks: of the points an expert would expect in an answer, how many can be backed by the documents a search API returns?

It measures retrieval coverage for research questions. It does not measure answer quality, speed under load, or general web search.

## Method

- **Questions.** 60 questions were drawn with a fixed seed (20261211) from the ResearchQA test split, 8 or 9 from each of its 7 domains. Every question used by RQA-50 (58) or by the previous study (108) was excluded, so all are new. One was dropped before judging (amendment 2), leaving 59.
- **Rubrics.** Each question comes with ResearchQA's expert-style rubric. A judge model tagged the rubric items a document could support as "checkable". A question needed at least 4 checkable items to be drawn; the median is 7.
- **Arms.** Each arm is sent the raw question once, on the vendor's normal search endpoint. A vendor with a built-in research or academic setting runs as two arms, identical except for that setting. Linkup, Parallel, Keenable and Perplexity have no such setting (vendor docs checked 2026-12-14); domain lists a user supplies were not counted.

  | arm | request beyond the question | why |
  |---|---|---|
  | exa | `contents.highlights: true` | Exa returns no text by default (D10) |
  | exa_research | the same, plus `category: "publication"` | Exa's scholarly category |
  | valyu | none | |
  | valyu_academic | `included_sources: ["academic"]` | Valyu's curated academic preset |
  | parallel | `objective` and `search_queries` both set to the question | `search_queries` is required (D13) |
  | linkup | `depth: "fast"`, `outputType: "searchResults"` | both required, with no default (D15) |
  | keenable | none | |
  | firecrawl | none | |
  | firecrawl_research | `categories: ["research"]` | restricts results to academic and research sites |
  | perplexity | none | |

  Result counts are left at each API's default: 5 for Valyu, 10 for the others. Arms whose API accepts them also send exclusions for pages of the ResearchQA paper (`config/blocklist.json`); the rest are removed in cleaning. Exact requests and docs references are in `config/apis.json`.
- **Same day.** All 600 search calls ran on 2026-12-14, with the ten arms called back to back for each question in a seeded random order. No call failed.
- **Fetching.** Every returned page is fetched in full through Serper's scrape endpoint.
- **Cleaning.**
  - Duplicate copies of the same paper within a list are merged.
  - The ResearchQA paper and pages that copy the question are removed.
  - Literature reviews and other summaries of existing work are set aside for the headline score.
- **Judging.** The judge decides, point by point, whether a document supports the point, and must quote the supporting passage. A "yes" counts only if the quote is found in the document.
  - Main judge: Claude Opus 5.5, on every document.
  - Second judge: GPT-6.1-terra through Codex, on a seeded random 10%.
  - Both run with no tools, no web access and no memory (D03).
- **Pilot and freeze.** An 8-question pilot ran first. The owner approved the settings without seeing any arm's scores, and the protocol was frozen before the main run. Changes made after the freeze are listed below.

## How to read the results

**The three scores.** Each is a share of a question's checkable points, averaged over the 59 questions, from 0 to 1.

| score | measures | based on |
|---|---|---|
| **FOUND** (the headline) | share of points supported by at least one returned document | the full page fetched for each result, with reviews and summaries set aside |
| **HANDED_OVER** | the same | only the text the API itself returned with each result |
| **SURVEYS_KEPT** | the same as FOUND | fetched pages, with reviews and summaries left in |

**Reading the numbers:**
- **Confidence intervals.** Each score has a 95% bootstrap interval, resampling questions.
- **Pairwise verdicts.** For every pair of arms, the FOUND difference has a paired bootstrap interval. "Tie" means the interval includes zero. Read the ranking from these verdicts rather than from the raw order.
- **Empty results score zero.** A call that succeeds with no results is a valid answer and scores 0 for that question (D58). This happened only with research settings: `firecrawl_research` on 8 of 59 questions, and `valyu_academic` on 5.
- **Short API text lowers HANDED_OVER by design.** Firecrawl's results carry a short description, about 390–480 characters on average. That is why its HANDED_OVER is 0.17–0.19 while its FOUND is about 0.55.
- **Cost per call** is what the API reported, or its documented list price when it reports none (Parallel, Linkup, Perplexity). Firecrawl's credits are priced at its Hobby plan rate, $0.0038 per credit (D37). A Valyu call with no results costs $0, since Valyu bills per result.
- **Latency** is the time of the attempt that succeeded, measured from the study's machine. 596 of 600 calls succeeded on the first attempt. The other 4, all Valyu (2 per arm), timed out after 120 s and succeeded on the second; their latency counts only the second attempt, so Valyu's real waits were somewhat longer than shown.
- **Unreadable pages.** 6.6% of fetched pages could not be read: site errors, missing pages, login walls, or too little text. They count as unreadable for every arm alike. Rates by arm (1–9%) are in `results.json`.

**Caveats:**
- **The judges are language models.** On the shared sample they agree on 89.4% of point judgments (kappa 0.73). Claude says "supported" more often than Codex: 1,236 against 954 supported points. A judge's quote is found in the document 97.4% (Claude) and 98.6% (Codex) of the time. Both tables are in `RESULTS.md`.
- **How many results are papers varies by arm.** The share of results that are papers ranges from 21% (firecrawl) and 28% (linkup) to 81% (exa_research) and 100% (valyu_academic). On average the review filter sets aside 5.9 of Firecrawl's 10 results, against 3.5 of Exa's. Part of a web-heavy arm's lower FOUND reflects this, since general web pages are more often summaries.
- **59 questions.** The intervals are wide, about ±0.08. Small differences, including every difference within the top five, are not meaningful.
- **One run, one moment.** Search APIs change often, and a rerun on a later date may differ.
- **Changes after the freeze.** Four changes were made after the freeze, all before the owner saw any score. They are in `AMENDMENTS.md`:
  1. Cost reporting was fixed for Perplexity and for Valyu calls with no results.
  2. One question was dropped after Claude's safety filter refused to judge one of its documents.
  3. The pause after the first 10 questions was waived.
  4. The study was renamed RQA-59.

## Disclosure

**Vendor accounts:**
- Exa, Valyu, Parallel, Linkup and Perplexity: credits given by the vendor.
- Firecrawl: added to the previous study at Firecrawl's request (2026-12-13), on a free plan with credits Firecrawl provided.
- Keenable: its free monthly quota.
- Serper, the page fetcher and not a vendor under test: its free quota, topped up by the owner.

**Judges:**
- Claude Opus 5.5, made by Anthropic, the main judge: run through the owner's Claude subscription.
- GPT-6.1-terra, made by OpenAI, the second judge: run through the owner's ChatGPT login.

**Who built and ran the study:** the pipeline was written and run with Claude Code, using Claude Opus 5.5, the same model as the main judge.

**Commercial ties:**
- No supply, partnership or investment tie was found between Anthropic or OpenAI and Exa, Valyu, Parallel, Linkup, Keenable or Firecrawl.
- **Perplexity resells Anthropic's and OpenAI's models.** Its Agent API and its Pro and Max plans offer Claude models, including Claude Opus 5.5 (this study's main judge), and OpenAI GPT models; Perplexity has said it reaches them partly through Microsoft's Foundry service. That makes it a customer of both judges' makers, a supply tie the other six vendors do not have. The Search API tested here names no model: Perplexity documents it as returning "a list of results, not a generated answer". No partnership or equity stake was found between Perplexity and Anthropic or OpenAI. Checked 2026-12-15; sources in `config/disclosure.json`.
- Some vendors share investors with Anthropic or OpenAI; for Perplexity these include Nvidia (an investor in both), SoftBank (OpenAI), and Bessemer and Accel (Anthropic). The owner ruled that shared investors do not count as a tie (D04). Details are in `config/disclosure.json`.
- Firecrawl publishes an official connector in Anthropic's Claude connector directory. That is a listing, not a partnership.

## Files

- `config/`: seed, dataset pin, earlier studies' questions (excluded), skipped and dropped questions, question draw and rubric tags, arm request templates, blocklist, judges, protocol decisions, disclosure facts
- `prompts/`: tagging, survey and support judge prompts
- `rqa59/`: clients, processing, fetcher, judges, scoring
- `scripts/`: check_clients, draw_questions, run_search, process_run, judge_run, score_run, judge_agreement, pilot_report, stop1_report
- `results/`: outputs of the main run
- `data/runs/main/`: raw search responses of the main run (one file per question and arm) and `run_meta.json`
- `AMENDMENTS.md`: changes after the freeze
