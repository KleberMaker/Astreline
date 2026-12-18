[Astreline](../README.md) · [Earlier budgets by request](Costs.md) · [Evidence](v6-cost-evidence.csv) · [All scenarios](v6-cost-scenarios.csv)

# What would the Astreline iterations cost through an API?

**Estimated reproduction budget, 18 December 2026.** Under the repository's central assumptions, V4 would cost **€2.30** to fit an outfit to an existing character. V6 would cost **€35.86** to rebuild a head, body, outfit and animated shot across 24 checkpoints. The scopes differ. The closest wardrobe comparison is V4 against **C18–22 at €9.98**.

The project files contain no billing statement, measured API token totals or reliable model identity for these runs. The figures below simulate a text-model workload from surviving scripts and visual studies. Actual usage and spending remain unknown. ChatGPT subscription charges are separate.

[![Simulated input and output costs per stage. V1 through V5 including the orbit total €15.86, and the 24 V6 checkpoints total €35.86.](images/v6/cost/api-comparison.svg)](images/v6/cost/api-comparison.svg)

## Compare the work behind the numbers

| Question | Earlier work | V6 work | What to look for |
| --- | --- | --- | --- |
| How did the face change? | V3 · €3.08 | C07–10 · €9.41 | V3 integrated the ear. C07–10 adjusted the transition from the cheek to the jaw, then the projection of the lip corners. Repeated helper code has a large effect on this estimate. |
| How did the outfit change? | V4 · €2.30 | C18–22 · €9.98 | Compare the collar, the trim against the cloth and the attachment of the braid ornaments. V6 adds an undersuit, articulated layers, material studies and jewelry. V4 also includes a staff, which arrives later in V6. |
| How did the gesture change? | V5 · €1.75 | C23–24 · €3.10 | Compare the hand around the shaft and the delay in the fabric as the arm rises. V5 animates an existing rig over two shots. V6 extends the rig to the fingers and builds a new staff and spell. |

**C19 and C20 have the largest individual V6 estimates, totaling €6.93.** The production record contains 70,262 code units and 130 study images for these two passes. The later C21 textile pass adds **€0.68** while making the weave and raised borders much easier to inspect in close-up. The size of an estimate says little about the visibility of the change.

## Production by version

The earlier figures combine the production rows of the [request ledger](api-budget.csv). A version's row represents only its incremental work. The original build totals €15.86 with the orbit. Its separately documented [follow-ups](Costs.md#follow-ups-and-publication) add €4.98, including repository work and GIFs.

<!-- scenario-table -->

| Stage | Central tokens | Central USD | Low | Central | High |
| --- | ---: | ---: | ---: | ---: | ---: |
| V1 | 579,518 | 4.27 | €2.29 | **€3.99** | €10.60 |
| Orbit | 109,597 | 0.85 | €0.46 | **€0.80** | €1.96 |
| V2 | 623,723 | 4.22 | €2.21 | **€3.95** | €11.22 |
| V3 | 566,628 | 3.30 | €1.62 | **€3.08** | €9.65 |
| V4 | 376,100 | 2.46 | €1.27 | **€2.30** | €6.50 |
| V5 | 293,437 | 1.87 | €0.96 | **€1.75** | €5.09 |
| **V1–5 with orbit** | 2,549,003 | 16.97 | €8.82 | **€15.86** | €45.03 |

<!-- scenario-table -->

### V6 by phase

<!-- scenario-table -->

| Stage | Central tokens | Central USD | Low | Central | High |
| --- | ---: | ---: | ---: | ---: | ---: |
| C01–06 · Head and first braid | 529,523 | 3.60 | €1.85 | **€3.37** | €9.00 |
| C07–10 · Facial volumes | 1,521,268 | 10.08 | €5.22 | **€9.41** | €26.48 |
| C11–16 · Skin, hair and gaze | 1,437,901 | 8.27 | €4.01 | **€7.73** | €24.05 |
| C17 · Body | 375,345 | 2.43 | €1.24 | **€2.27** | €6.56 |
| C18–22 · Costume and jewelry | 1,692,661 | 10.68 | €5.41 | **€9.98** | €29.43 |
| C23–24 · Rig and invocation | 474,475 | 3.32 | €1.75 | **€3.10** | €8.51 |
| **C01–24** | 6,031,173 | 38.38 | €19.48 | **€35.86** | €104.03 |
| Extra · 1080p video | 39,142 | 0.29 | €0.16 | **€0.28** | €0.67 |
| Extra · 4K still | 51,116 | 0.32 | €0.16 | **€0.30** | €0.77 |
| **V6 with exports** | 6,121,431 | 39.00 | €19.80 | **€36.43** | €105.48 |

<!-- scenario-table -->

Together, the two production paths model **8,580,176 tokens and €51.72**. That total includes the orbit and excludes follow-ups, the two extra V6 exports and publication. The V6-only figure including the two export requests is **€36.43**. The simulation covers the scripts and review work for those exports. Rendering the 132 video frames in Blender does not incur 132 model calls. The GPU's time and energy are outside the calculation.

## Every V6 checkpoint

Each stage has a separate model budget. A single user request can cover several checkpoints. For example, the C21–24 brief spans four stages. The PNG column counts available visual studies, and the calls column applies an assumed review frequency. The [scenario CSV](v6-cost-scenarios.csv) also gives the regular input, cache writes, cache reads and output for every row in all three scenarios.

<!-- scenario-table -->

| Step | Work | Units | PNGs | Assumed calls | Central tokens | Low | Central | High |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| C01 | Head assembly and alignment | 4,089 | 8 | 6 | 79,451 | €0.28 | **€0.51** | €1.42 |
| C02 | Skull and lower face | 2,588 | 6 | 5 | 64,900 | €0.21 | **€0.39** | €0.97 |
| C03 | Orbits and cheeks | 3,056 | 7 | 5 | 65,695 | €0.24 | **€0.42** | €1.22 |
| C04 | Nose, lips and chin | 2,629 | 6 | 5 | 64,969 | €0.21 | **€0.40** | €0.98 |
| C05 | Eyelids and first studio portrait | 7,699 | 12 | 10 | 133,588 | €0.47 | **€0.85** | €2.27 |
| C06 | Braid and motion test | 7,306 | 8 | 9 | 120,920 | €0.44 | **€0.80** | €2.13 |
| C07 | Continuous transitions across the face | 25,689 | 38 | 31 | 416,171 | €1.39 | **€2.53** | €7.24 |
| C08 | Jaw and lip corners | 23,290 | 34 | 28 | 376,093 | €1.27 | **€2.30** | €6.60 |
| C09 | Jaw silhouette | 24,587 | 21 | 27 | 366,298 | €1.33 | **€2.36** | €6.31 |
| C10 | Lip projection | 22,474 | 32 | 27 | 362,706 | €1.23 | **€2.22** | €6.32 |
| C11 | Detailed skin, brows and eyes | 12,198 | 16 | 15 | 201,237 | €0.70 | **€1.26** | €3.51 |
| C12 | Hair and expression study | 18,720 | 58 | 29 | 380,324 | €1.06 | **€2.04** | €6.38 |
| C13 | Stylized complexion and irises | 8,014 | 28 | 14 | 182,124 | €0.50 | **€0.97** | €3.02 |
| C14 | Facial proportions | 10,131 | 77 | 25 | 317,723 | €0.65 | **€1.39** | €5.07 |
| C15 | Lips, skin and eye reflections | 9,068 | 17 | 12 | 159,916 | €0.54 | **€0.98** | €2.81 |
| C16 | Gaze | 9,457 | 26 | 15 | 196,577 | €0.57 | **€1.09** | €3.26 |
| C17 | Full body in T-pose | 22,850 | 38 | 28 | 375,345 | €1.24 | **€2.27** | €6.56 |
| C18 | Graphite suit | 14,298 | 45 | 22 | 288,807 | €0.83 | **€1.57** | €4.94 |
| C19 | Layered garments and motion | 36,112 | 61 | 44 | 589,890 | €1.93 | **€3.53** | €10.37 |
| C20 | Accessories and trim | 34,150 | 69 | 44 | 586,555 | €1.84 | **€3.40** | €10.08 |
| C21 | Woven cloth, embroidery and patina | 5,952 | 8 | 8 | 106,618 | €0.37 | **€0.68** | €1.80 |
| C22 | Braid and jewelry | 7,230 | 10 | 9 | 120,791 | €0.44 | **€0.79** | €2.23 |
| C23 | Body, fingers and costume rig | 10,782 | 23 | 15 | 198,829 | €0.63 | **€1.17** | €3.38 |
| C24 | Staff, spell and animated shot | 20,674 | 8 | 20 | 275,646 | €1.11 | **€1.93** | €5.13 |
| HD | 1080p video export | 1,554 | 3 | 3 | 39,142 | €0.16 | **€0.28** | €0.67 |
| 4K | 4K cowboy still | 1,539 | 6 | 4 | 51,116 | €0.16 | **€0.30** | €0.77 |

<!-- scenario-table -->

## What changes the result?

**Reused code.** The 117 Python files counted for C01–24 contain 343,043 code units. Counting each stripped line only on its first occurrence across those checkpoints leaves 218,523 units. Keeping every visual study and the central settings gives **€25.19** for V6 production instead of €35.86. C07–10 alone falls from **€9.41 to €3.39**. Reused hair and studio scripts across these four checkpoints contribute to this difference. Identical lines can also represent genuine repeated work, so this test illustrates sensitivity rather than a correction to the ledger.

**Context and review frequency.** Across C01–24, changing the assumptions together moves the estimate from **€19.48 to €104.03**. The endpoints describe hypothetical workflows. There is no statistical confidence level or known bound on the real usage.

| Assumption | Low | Central | High |
| --- | ---: | ---: | ---: |
| Input tokens per call | 6,000 | 12,000 | 24,000 |
| Output tokens per code unit | 1.2 | 1.7 | 2.5 |
| Study images per review | 10 | 5 | 3 |
| Reused input fraction after first call | 85% | 75% | 45% |

## How to reproduce the estimate

1. **Count the evidence.** The [frozen inventory](v6-cost-evidence.csv) records the V6 production files and studies by stage. The [scanner](../tools/v6/cost/scan.py) counts top-level Python scripts in the original production folder. The 4K camera script lives in the C24 study folder. The two video delivery scripts and the still have their own export rows. C01 includes initial setup and alignment. PNG counts use the early control folder through C06 and the separate study folders from C07 onward. The 1080p framing tests and six cowboy angles belong to their respective export rows. Animation frame sequences are excluded.
2. **Estimate output.** A code unit is up to six ASCII letters or underscores, up to three digits or any other single non-space character. The historical method rounds units times the output multiplier and adds 500 tokens per stage. This is a rough proxy for edits, tool instructions, reasoning and summaries. It has no tokenizer calibration.
3. **Estimate calls and inputs.** Round output divided by 2,000 up to a whole call. Add the study count divided by images per review, also rounded up. Each call includes a text-equivalent allowance for instructions, context, tool responses and images. For a multi-call stage, the simulation writes a reusable prefix once and reads it on later calls. Regular input fills the rest. The cache restarts at each checkpoint.
4. **Apply the historical assumptions.** The [earlier comparison](Costs.md#rates-and-scope) freezes US dollar prices per million tokens at $8 for regular input, $10 for writes, $0.40 for reads and $40 for output. It converts at $1.0704 per euro. This comparison holds those assumptions fixed across all versions. They do not establish current pricing or identify the model used.

For example, C21's 5,952 units yield 10,618 modeled output tokens. Six writing calls and two reviews of eight study images give eight calls. Their 96,000 input tokens split into 24,000 regular, 9,000 written and 63,000 read. The resulting 106,618 total tokens cost **$0.73192**, or **€0.68**, under these assumptions. All totals use unrounded costs before display.

The benchmark leaves out C# and PowerShell utilities, nested prototype and diagnostic scripts except for the 4K delivery script, and iterations without surviving artifacts. The V1–5 inventory uses published Python files while V6 uses the original production snapshot. Differences in archiving, reused code, tool calls and cache behavior can all affect comparisons. The estimate excludes reference generation, human time, external tools, GPU rendering, storage, electricity, taxes and publication.

### Rebuild offline

Run the following command at the repository root with Python 3.10 or later. It uses the two published CSV inputs, the standard library and no network calls. The original production folder is needed only to rescan the evidence. Changing the rates or inventory also requires revisiting the worked example and prose.

```sh
python tools/v6/cost/budget.py
```

[Calculation script](../tools/v6/cost/budget.py) · [Archived request ledger](api-budget.csv) · [V6 evidence](v6-cost-evidence.csv) · [Machine-readable results](v6-cost-scenarios.csv)
