[Astreline](../README.md) · [Experiment journal](Journal.md) · [Mesh atlas](Mesh.md)

**V6 update** · [Compare all six versions and the V6 exports](V6-Costs.md). This page preserves the original V1–V5 ledger and its follow-ups.

# Estimated token use and API cost

**Budget simulation · 17 December 2026.** The original sessions have no recoverable API usage counters or per-run model records. These figures estimate the cost of reproducing the work with GPT-6.3 Astra. Actual consumption and historical spend remain unknown. ChatGPT subscription usage is separate from API billing.

[Download the request-level CSV](api-budget.csv) · [Rebuild the estimates](../tools/estimate_costs.py)

<!-- budget -->

The six production stages total **2,549,003 modeled tokens** and **€15.86** in the central scenario. Including follow-ups brings the estimate to **€20.84**.

## Production by version

![Estimated tokens and EUR cost by stage](images/iterations/api-budget.svg)

Input includes cache writes and reads. The cached column shows reads already included in input. The final column shows the low and high scenarios.

| Stage | Input | Cached | Output | Total tokens | USD | EUR | EUR range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [V1](Journal.md#v1) | 504,000 | 369,000 | 75,518 | **579,518** | 4.27 | **3.99** | 2.29–10.60 |
| [Orbit](Journal.md#orbit) | 96,000 | 63,000 | 13,597 | **109,597** | 0.85 | **0.80** | 0.46–1.96 |
| [V2](Journal.md#v2) | 552,000 | 405,000 | 71,723 | **623,723** | 4.22 | **3.95** | 2.21–11.22 |
| [V3](Journal.md#v3) | 516,000 | 378,000 | 50,628 | **566,628** | 3.30 | **3.08** | 1.62–9.65 |
| [V4](Journal.md#v4) | 336,000 | 243,000 | 40,100 | **376,100** | 2.46 | **2.30** | 1.27–6.50 |
| [V5](Journal.md#v5) | 264,000 | 189,000 | 29,437 | **293,437** | 1.87 | **1.75** | 0.96–5.09 |
| **Production** | 2,268,000 | 1,647,000 | 281,003 | **2,549,003** | 16.97 | **15.86** | 8.82–45.03 |
| Follow-ups | 804,000 | 495,000 | 61,950 | **865,950** | 5.33 | **4.98** | 2.26–16.06 |
| **Combined** | 3,072,000 | 2,142,000 | 342,953 | **3,414,953** | 22.30 | **20.84** | 11.08–61.09 |

## By request

The production rows distribute each version’s budget over messages that led to a shared result. The shares are subjective. In particular, permission to restart and the timing note may have arrived during work already underway. Their actual individual costs cannot be isolated. Use stage totals for comparisons.

| Stage | Request, condensed in English | Share | Tokens | USD | EUR | EUR range |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| V1 | Match the illustration and add glow | 10% | 57,952 | 0.43 | 0.40 | 0.23–1.06 |
| V1 | Repeat the brief with SVG & 3D Design | 5% | 28,976 | 0.21 | 0.20 | 0.11–0.53 |
| V1 | Restart with an empty model and a custom face | 85% | 492,590 | 3.63 | 3.39 | 1.95–9.01 |
| Orbit | Move the camera and animate the light effects | 100% | 109,597 | 0.85 | 0.80 | 0.46–1.96 |
| V2 | Plan a more detailed rigged asset | 5% | 31,186 | 0.21 | 0.20 | 0.11–0.56 |
| V2 | Use the three sheets and defer clothing | 70% | 436,606 | 2.96 | 2.76 | 1.55–7.85 |
| V2 | Allow a complete restart if needed | 25% | 155,931 | 1.06 | 0.99 | 0.55–2.80 |
| V3 | Focus on the head, floating ear and topology | 100% | 566,628 | 3.30 | 3.08 | 1.62–9.65 |
| V4 | Add the costume and render | 100% | 376,100 | 2.46 | 2.30 | 1.27–6.50 |
| V5 | Animate the hands and staff | 80% | 234,750 | 1.50 | 1.40 | 0.77–4.08 |
| V5 | Allow two to three seconds for each shot | 20% | 58,687 | 0.37 | 0.35 | 0.19–1.02 |

### Follow-ups and publication

Separate allowances cover short questions, GIFs, repository work and this analysis. The two color GIF requests come from the related export session. These budgets have lower evidential support. Each allowance appears once.

| Stage | Request, condensed in English | Share | Tokens | USD | EUR | EUR range |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| V2 | Check whether the plugin was used | — | 12,250 | 0.11 | 0.10 | 0.05–0.32 |
| GitHub | Prepare comparisons, prompts and repository files | — | 133,000 | 0.88 | 0.82 | 0.39–2.52 |
| GitHub | Create the public repository and publish | — | 75,000 | 0.37 | 0.35 | 0.15–1.30 |
| GitHub | Switch the documentation to English | — | 53,500 | 0.42 | 0.39 | 0.19–1.04 |
| V5 | Convert the animation to a GIF | — | 24,800 | 0.17 | 0.16 | 0.06–0.45 |
| V5 | Export a 1080p GIF | — | 24,700 | 0.17 | 0.16 | 0.06–0.45 |
| V5 | Render and encode the wireframe GIF | — | 77,000 | 0.45 | 0.42 | 0.19–1.42 |
| GitHub | Expand the journal and render the mesh atlas | — | 236,500 | 1.40 | 1.31 | 0.60–4.30 |
| GitHub | Confirm publication permissions | — | 12,200 | 0.10 | 0.10 | 0.05–0.31 |
| GitHub | Review local Git layout and test coverage | — | 37,500 | 0.23 | 0.21 | 0.10–0.70 |
| GitHub | Set up local Git and document the experiments | — | 102,500 | 0.57 | 0.53 | 0.23–1.82 |
| GitHub | Estimate token use and API cost | — | 77,000 | 0.45 | 0.42 | 0.19–1.42 |

## Evidence and assumptions

| Stage | Published Python files | Code units | Local study PNGs | Assumed calls, central |
| --- | ---: | ---: | ---: | ---: |
| V1 | 11 | 44128 | 16 | 42 |
| Orbit | 4 | 7704 | 2 | 8 |
| V2 | 16 | 41896 | 50 | 46 |
| V3 | 16 | 29487 | 82 | 43 |
| V4 | 15 | 23294 | 31 | 28 |
| V5 | 12 | 17022 | 32 | 22 |

<!-- budget -->

The Python sources and study counts anchor the comparison. A code unit is a group of up to six ASCII letters or underscores, up to three digits, or one other non-space character. The script counts these units in the published Python sources for each stage. This simple approximation has no tokenizer calibration. Reused code can inflate the estimate. Discarded experiments and tool interactions may increase actual usage. The local study counts cover PNGs in each original `Etudes` directory, including alternate views.

| Assumption | Low | Central | High |
| --- | ---: | ---: | ---: |
| Input per call | 6,000 | 12,000 | 24,000 |
| Output multiplier on code units | 1.2× | 1.7× | 2.5× |
| Study PNGs grouped per review | 10 | 5 | 3 |
| Reused input after first call | 85% | 75% | 45% |
| Follow-up call and output multiplier | 0.6× | 1× | 1.6× |

For each production stage, output equals code units times the multiplier plus 500 tokens for a summary. This allowance includes assumed reasoning, edits and tool instructions. Calls equal output divided by 2,000 rounded up, plus study groups rounded up. Input per call bundles instructions, repeated context, tool results and visual review into a text-equivalent allowance. A reusable prefix is written once per multi-call stage and read on subsequent calls. All remaining input uses the regular rate. Follow-ups use the explicit call and output allowances in `EXTRAS` in the script. Low and high scenarios are sensitivity tests with no statistical confidence level. The largest uncertainties are context size, actual cache hits and the number of calls.

## Rates and scope

The [OpenAI GPT-6.3 Astra pricing page](https://developers.openai.com/api/docs/models/gpt-6.3-astra) lists Standard short-context prices per million tokens of **$8 regular input**, **$10 for 30-minute cache writes**, **$0.40 cached reads** and **$40 output**. Each simulated request stays below the long-context threshold. The [ECB reference rate for 16 December 2026](https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.xml) was **€1 = $1.0704**. Prices and exchange rates are frozen in the script.

`USD = (8 × regular input + 10 × writes + 0.40 × reads + 40 × output) / 1,000,000`

`EUR = USD / 1.0704`

The calculation excludes generation of the original reference images, abandoned work without artifacts, external tool charges, local GPU rendering, storage, electricity, taxes and subscription fees. Displayed amounts are rounded. Run `python tools/estimate_costs.py` from the repository root to regenerate the tables, chart and CSV. Replace the assumed budgets with API usage records when available.
