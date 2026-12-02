# AI Predictions Tracker

**[📊 Open the interactive dashboard →](https://vandontduong.github.io/ai-predictions-tracker/)** Filter by person, lab, theme, status and grading type.

A scoreboard of **dated, falsifiable AI predictions** from neolab founders, frontier-lab leaders, industry leaders and independent researchers. Every row links to the original blog post, essay, transcript or report where the claim was made, and is graded after its deadline.

*Last updated Dec 2, 2026.* [Scoreboard](#scoreboard) · [Resolved](#resolved-predictions) · [Pending](#pending-predictions) · [Forecaster tally](#forecaster-tally) · [Full details](#full-details) · [Criteria & methodology](#inclusion-criteria--methodology) · [Contribute](#how-to-contribute)

## Scoreboard

| Total tracked | ⏳ Pending | ✅ Hit | ❌ Miss | 🟡 Partial |
|:-:|:-:|:-:|:-:|:-:|
| **28** | **24** | **0** | **2** | **2** |

| 🎯 Objective | 🧭 Interpretive | With stated probability | Hit rate (hit / (hit + miss)) | Brier score |
|:-:|:-:|:-:|:-:|:-:|
| 6 | 22 | 9 | 0% (0/2) | n=0 resolved probabilistic claims yet — auto-computes as items resolve |

*Objective* entries resolve against a concrete external benchmark, ship date, formal ruling or bet terms; *interpretive* entries need a judgment call. Brier score uses only resolved hit/miss items where the author stated an explicit probability (lower is better; 0.25 = always saying 50%). Partial grades are excluded.

| Who | Total | Pending | Hit | Miss | Partial |
|---|:-:|:-:|:-:|:-:|:-:|
| Neolab founders | 14 | 12 | 0 | 1 | 1 |
| Frontier-lab leaders | 7 | 5 | 0 | 1 | 1 |
| Industry leaders | 3 | 3 | 0 | 0 | 0 |
| Independent researchers | 4 | 4 | 0 | 0 | 0 |

## Resolved predictions

Most recently due first. *Made* is when the prediction was said or published; *Resolves by* is the grading deadline. Grades are judgment calls; the note for each (including the date of any later self-grade) is in [Full details](#full-details).

| Made | Resolves by | Person (Lab) | Prediction | Theme | Grading | Confidence | Status |
|---|---|---|---|---|---|---|---|
| Oct 28, 2025 | Sep 30, 2026 | Sam Altman (OpenAI) | [OpenAI's internal goal: an automated AI research intern, running on hundreds of thousands of GPUs, by September 2026 (Altman: 'we may totally fail at this goal').](https://x.com/sama/status/1983584366547829073) | Automated AI research | 🧭 Interpretive | — | 🟡 Partial |
| May 2025 | Jun 30, 2026 | Jeff Dean (Discovery Loop) | [An AI system operating 24/7 at the level of a junior engineer is probably possible 'in the next year-ish' (said May 2025; the tracker reads that as a mid-2026 deadline).](https://sequoiacap.com/podcast/training-data-jeff-dean) | Automated software engineering | 🧭 Interpretive | probably | 🟡 Partial |
| Oct 9, 2025 | Mar 31, 2026 | Misha Laskin (Reflection AI) | [Reflection releases its first frontier open-weight language model in early 2026 (aimed at the Oct 2025 $2B raise).](https://techcrunch.com/2025/10/09/reflection-raises-2b-to-be-americas-open-frontier-ai-lab-challenging-deepseek/) | Open frontier models | 🎯 Objective | — | ❌ Miss |
| Mar 10, 2025 | Sep 10, 2025 | Dario Amodei (Anthropic) | [AI will be writing 90% of code within three to six months of March 2025, and may be writing essentially all code within twelve months.](https://www.cfr.org/event/ceo-speaker-series-dario-amodei-anthropic) | AI-written code | 🧭 Interpretive | — | ❌ Miss |

## Pending predictions

Sorted by resolve-by date, nearest first. *Made* is when it was said; *Resolves by* is the deadline. Click a prediction to open its primary source.

| Made | Resolves by | Person (Lab) | Prediction | Theme | Grading | Confidence | Status |
|---|---|---|---|---|---|---|---|
| Jan 6, 2026 | Dec 31, 2026 | Jensen Huang (NVIDIA) | [Robots with human-level capabilities arrive in 2026.](https://news.sky.com/story/robots-with-human-type-capabilities-are-coming-this-year-says-nvidia-ceo-13491412) | Humanoid robots | 🧭 Interpretive | — | ⏳ Pending |
| Jan 2026 | Jan 31, 2027 | Dario Amodei (Anthropic) | [Within roughly 6-12 months of Jan 2026, models will do most, maybe all, of what software engineers do end to end.](https://www.weforum.org/podcasts/radio-davos/episodes/ai-agi-dario-amodei-demis-hassabis/) | Software-engineering automation | 🧭 Interpretive | — | ⏳ Pending |
| Nov 2026 | May 31, 2027 | Cong Lu (Recursive) | [An open-weight model (any size) matches OpenAI's GPT-6.2 Astra on Epoch AI's Capabilities Index by the end of May 2027.](https://www.conglu.co.uk/blog/millennium-prize-laptop/) | Open-weight catch-up | 🎯 Objective | ~60% | ⏳ Pending |
| Nov 2026 | Dec 31, 2027 | Cong Lu (Recursive) | [An open-weight model small enough to run on a 48 GB laptop matches GPT-6.2 Astra on Epoch AI's Capabilities Index by the end of 2027.](https://www.conglu.co.uk/blog/millennium-prize-laptop/) | Local / small-model capability | 🎯 Objective | ~55% | ⏳ Pending |
| Jun 2024 | Dec 31, 2027 | Leopold Aschenbrenner (Independent) | [By 2027, models will be able to do the work of an AI researcher or engineer ('AGI by 2027 is strikingly plausible').](https://situational-awareness.ai/from-gpt-4-to-agi/) | Automated AI research | 🧭 Interpretive | — | ⏳ Pending |
| Dec 30, 2024 | Dec 31, 2027 | Gary Marcus (Independent) | [By the end of 2027, AI systems will not be able to perform 8 of 10 listed AGI-flavored tasks. Marcus stakes $2,000 against Brundage's $20,000.](https://garymarcus.substack.com/p/where-will-ai-be-at-the-end-of-2027) | AGI-flavored task benchmark | 🎯 Objective | — | ⏳ Pending |
| Jul 25, 2026 | Dec 31, 2027 | Jeff Dean (Discovery Loop) | [In 2027 there will be a lot more automation of ML systems themselves: systems improving their own capabilities through automated problem decomposition and tight automatic experiment loops (his 'bold prediction' for 2027).](https://www.ycrootaccess.com/p/jeff-dean-the-1-rule-for-building) | Automated AI research | 🧭 Interpretive | — | ⏳ Pending |
| Oct 28, 2025 | Mar 31, 2028 | Sam Altman (OpenAI) | [OpenAI's internal goal: a true automated AI researcher by March 2028 (Altman: 'we may totally fail at this goal').](https://x.com/sama/status/1983584366547829073) | Automated AI research | 🧭 Interpretive | — | ⏳ Pending |
| Sep 11, 2026 | Sep 11, 2028 | John Schulman (Thinking Machines Lab) | [Asked when AI researchers get roughly a 10x productivity uplift (the host's framing), Schulman said about two years from Sep 2026.](https://www.dwarkesh.com/p/john-beren-charlie) | Automated AI research | 🧭 Interpretive | — | ⏳ Pending |
| Oct 26, 2023 | Dec 31, 2028 | Shane Legg (Google DeepMind) | [50% chance of AGI by 2028. AGI is defined as meeting human performance across the full breadth of cognitive tasks.](https://www.dwarkesh.com/p/shane-legg) | AGI timeline | 🧭 Interpretive | 50% | ⏳ Pending |
| Sep 24, 2024 | Dec 31, 2028 | Vlad Tenev (Harmonic) | [A Millennium Prize problem is solved by a human and AI together by 2028 (fully AI by about 2029; Navier–Stokes possibly in 2026, Riemann hypothesis in 2029).](https://sequoiacap.com/podcast/training-data-harmonic) | AI mathematics | 🎯 Objective | — | ⏳ Pending |
| Mar 24, 2026 | Dec 31, 2028 | Tudor Achim (Harmonic) | [The first Millennium Prize problem will be solved with AI by 2028, possibly in 2027.](https://summation.buzzsprout.com/1783651/episodes/18896375-vlad-tenev-and-tudor-achim-on-mathematical-superintelligence-why-math-is-harder-than-code-for-llms-and-the-end-of-buggy-software) | AI mathematics | 🎯 Objective | definitely | ⏳ Pending |
| Feb 13, 2026 | Feb 13, 2029 | Dario Amodei (Anthropic) | [A 'country of geniuses in a data center' arrives within about 1-2 years (maybe 1-3) of Feb 2026, which he calls a 50/50 hunch; he puts 95-99% on it within 10 years.](https://www.dwarkesh.com/p/dario-amodei-2) | AGI timeline | 🧭 Interpretive | ~50% (1-2 yrs); 90% (10 yrs) | ⏳ Pending |
| Mar 1, 2024 | Mar 1, 2029 | Jensen Huang (NVIDIA) | [Huang's guess: within five years of March 2024, AI will do well on every test humans take (math, reasoning, history, biology, medical and bar exams, SAT, MCAT and the like), if AGI is defined as passing human tests.](https://www.youtube.com/watch?v=cEg8cOx7UZk) | AGI as passing human tests | 🧭 Interpretive | guess | ⏳ Pending |
| Aug 16, 2026 | Jan 1, 2030 | Brendan Halstead (AI Futures Project) | [60% chance of an 'Automated Coder' by Jan 2030 and 80% by Jan 2035.](https://blog.aifutures.org/p/q25-2026-timelines-update-uplift) | Automated coding | 🧭 Interpretive | 60% (2030); 80% (2035) | ⏳ Pending |
| Jan 23, 2025 | Jan 23, 2030 | Yann LeCun (AMI Labs) | [Within about five years of Jan 2025, autoregressive LLMs will no longer be the central component of AI systems, replaced by world-model architectures.](https://www.weforum.org/podcasts/agenda-dialogues/episodes/debating-technology/) | Post-LLM architectures | 🧭 Interpretive | — | ⏳ Pending |
| Sep 11, 2026 | Sep 11, 2030 | John Schulman (Thinking Machines Lab) | [An AI that dominates top human experts across every kind of computer-based work, including tasks that take a human three years, arrives in 3-4 years from Sep 2026.](https://www.dwarkesh.com/p/john-beren-charlie) | Automated cognitive work | 🧭 Interpretive | — | ⏳ Pending |
| Sep 12, 2025 | Sep 12, 2030 | Sergey Levine (Physical Intelligence) | [Robots can fully autonomously run a household by about 2030 (median estimate, 5 years from Sep 2025).](https://www.dwarkesh.com/p/sergey-levine) | Robotics | 🧭 Interpretive | ~50% (median) | ⏳ Pending |
| Jan 2026 | Dec 31, 2030 | Demis Hassabis (Google DeepMind) | [50% chance of a system that exhibits all human cognitive capabilities by the end of the decade (Hassabis said in Jan 2026 he is on the same timeline). In May 2026 he put it at 2030 plus or minus a year.](https://www.weforum.org/podcasts/radio-davos/episodes/ai-agi-dario-amodei-demis-hassabis/) | AGI timeline | 🧭 Interpretive | 50% | ⏳ Pending |
| Sep 16, 2025 | Dec 31, 2030 | David Owen (Epoch AI) | [If scaling persists, frontier training clusters in 2030 will cost over $100B and support training runs of about 10^29 FLOP.](https://epoch.ai/publications/what-will-ai-look-like-in-2030) | Compute scaling to 2030 | 🧭 Interpretive | — | ⏳ Pending |
| Mar 27, 2023 | Dec 31, 2030 | Jeff Clune (Recursive) | [30% chance that by 2030 AI does more than 50% of the economically valuable work humans were paid for in 2023.](https://www.talkrl.com/episodes/jeff-clune/transcript) | AGI timelines | 🧭 Interpretive | 30% | ⏳ Pending |
| Nov 2026 | Mar 31, 2032 | Cong Lu (Recursive) | [A Millennium Prize-scale AI math search (equivalent to OpenAI's ~130B-token Navier-Stokes swarm) can run on a ~$2,300, 48 GB laptop in about one month by early 2032.](https://www.conglu.co.uk/blog/millennium-prize-laptop/) | Compute democratization | 🧭 Interpretive | 80% CI 2030-2035 | ⏳ Pending |
| Oct 17, 2025 | Oct 17, 2035 | Andrej Karpathy (Eureka Labs) | [AI agents that work like an employee or intern you would hire (continual learning, multimodality, computer use) take about a decade, i.e. roughly 2035.](https://www.dwarkesh.com/p/andrej-karpathy) | AI agents as coworkers | 🧭 Interpretive | — | ⏳ Pending |
| Mar 2026 | Mar 31, 2036 | Jensen Huang (NVIDIA) | [Huang hopes that in about 10 years (by around March 2036) NVIDIA will have roughly 75,000 employees working with about 7.5 million AI agents.](https://www.youtube.com/watch?v=cwOQUjxyw1Q) | AI agents and the workforce | 🧭 Interpretive | hopefully | ⏳ Pending |

## Forecaster tally

| Person | Lab | Tracked | Pending | Hit | Miss | Partial | Hit rate | Brier |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Dario Amodei | Anthropic | 3 | 2 | 0 | 1 | 0 | 0% | — |
| Cong Lu | Recursive | 3 | 3 | 0 | 0 | 0 | — | — |
| Jensen Huang | NVIDIA | 3 | 3 | 0 | 0 | 0 | — | — |
| Jeff Dean | Discovery Loop | 2 | 1 | 0 | 0 | 1 | — | — |
| Sam Altman | OpenAI | 2 | 1 | 0 | 0 | 1 | — | — |
| John Schulman | Thinking Machines Lab | 2 | 2 | 0 | 0 | 0 | — | — |
| Misha Laskin | Reflection AI | 1 | 0 | 0 | 1 | 0 | 0% | — |
| Andrej Karpathy | Eureka Labs | 1 | 1 | 0 | 0 | 0 | — | — |
| Brendan Halstead | AI Futures Project | 1 | 1 | 0 | 0 | 0 | — | — |
| David Owen | Epoch AI | 1 | 1 | 0 | 0 | 0 | — | — |
| Demis Hassabis | Google DeepMind | 1 | 1 | 0 | 0 | 0 | — | — |
| Gary Marcus | Independent | 1 | 1 | 0 | 0 | 0 | — | — |
| Jeff Clune | Recursive | 1 | 1 | 0 | 0 | 0 | — | — |
| Leopold Aschenbrenner | Independent | 1 | 1 | 0 | 0 | 0 | — | — |
| Sergey Levine | Physical Intelligence | 1 | 1 | 0 | 0 | 0 | — | — |
| Shane Legg | Google DeepMind | 1 | 1 | 0 | 0 | 0 | — | — |
| Tudor Achim | Harmonic | 1 | 1 | 0 | 0 | 0 | — | — |
| Vlad Tenev | Harmonic | 1 | 1 | 0 | 0 | 0 | — | — |
| Yann LeCun | AMI Labs | 1 | 1 | 0 | 0 | 0 | — | — |

**Calibration & Brier score (all forecasters):** hit rate 0% (0/2); Brier n=0 resolved probabilistic claims yet — auto-computes as items resolve.

## Full details

Verbatim quotes, resolution criteria and status notes. Expand any prediction. Grouped by theme; newest first within each group.

### Capability Density & Local Research

*Open-weight catch-up, small-model capability and compute democratization.*

<details>
<summary><b>AP-001</b> · Cong Lu: An open-weight model (any size) matches OpenAI's GPT-6.2 Astra on Epoch AI's Capabilities Index by the end of May 2027.</summary>

**Cong Lu**, Recursive (founding team member; personal blog post, not company-official)  
Made Nov 2026 · resolves by May 31, 2027 · stated confidence: ~60% · ⏳ Pending  
Grading: **🎯 Objective** · stated probability: **0.60**

> End of May 2027: an open-weight model matches GPT-6.2 Astra on that index (~60% chance).

**Resolution criteria:** HIT if, on or before 2027-05-31, Epoch AI's Capabilities Index lists an open-weight model scoring at or above GPT-6.2 Astra's score. MISS otherwise.

**Status:** Not yet resolved; Lu expects an open model to match OpenAI's in spring 2027.

**Source:** [Millennium Prize-Scale AI Research on a Laptop (Cong Lu, Nov 2026)](https://www.conglu.co.uk/blog/millennium-prize-laptop/) (Author's own blog post)
  
**Live tracker / market:** [Epoch Capabilities Index (live)](https://epoch.ai/eci)

</details>

<details>
<summary><b>AP-002</b> · Cong Lu: An open-weight model small enough to run on a 48 GB laptop matches GPT-6.2 Astra on Epoch AI's Capabilities Index by the end of 2027.</summary>

**Cong Lu**, Recursive (founding team member; personal blog post, not company-official)  
Made Nov 2026 · resolves by Dec 31, 2027 · stated confidence: ~55% · ⏳ Pending  
Grading: **🎯 Objective** · stated probability: **0.55**

> End of 2027: an open-weight model small enough to run on a 48 GB laptop matches it too (~55% chance).

**Resolution criteria:** HIT if, on or before 2027-12-31, Epoch AI's Capabilities Index lists an open-weight model that fits in 48 GB of memory (as released or quantized) and scores at or above GPT-6.2 Astra. MISS otherwise.

**Status:** Not yet resolved. Lu's own appendix notes small open models (40B and under) lagged closed ones by 9-12 months in 2026, the widest gap he cites.

**Source:** [Millennium Prize-Scale AI Research on a Laptop (Cong Lu, Nov 2026)](https://www.conglu.co.uk/blog/millennium-prize-laptop/) (Author's own blog post)
  
**Live tracker / market:** [Epoch Capabilities Index (live)](https://epoch.ai/eci)

</details>

<details>
<summary><b>AP-003</b> · Cong Lu: A Millennium Prize-scale AI math search (equivalent to OpenAI's ~130B-token Navier-Stokes swarm) can run on a ~$2,300, 48 GB laptop in about one month by early 2032.</summary>

**Cong Lu**, Recursive (founding team member; personal blog post, not company-official)  
Made Nov 2026 · resolves by Mar 31, 2032 · stated confidence: 80% CI: early 2030 to late 2035 (median early 2032) · ⏳ Pending  
Grading: **🧭 Interpretive** · stated probability: **0.50**

> A laptop, around early 2032. Picture a ~$2,300 Mac mini or M5 Pro laptop with 48 GB of memory ... left running for a month. My 80% range runs from early 2030 to late 2035.

**Resolution criteria:** HIT if, by the 2032-03-31 median date, a comparable search (~130B output tokens at frontier-swarm quality) is publicly demonstrated on a ~$2,300-class 48 GB laptop in about a month. The 80% window runs 2030-01-01 to 2035-12-31. Needs a judgment call on quality parity.

**Status:** Long-horizon. Pooled from four models (compute density, METR time horizon, past milestones, Epoch price decline); Lu calls it very speculative.

**Source:** [Millennium Prize-Scale AI Research on a Laptop (Cong Lu, Nov 2026)](https://www.conglu.co.uk/blog/millennium-prize-laptop/) (Author's own blog post)

</details>

<details>
<summary><b>AP-005</b> · Misha Laskin: Reflection releases its first frontier open-weight language model in early 2026 (aimed at the Oct 2025 $2B raise).</summary>

**Misha Laskin**, Reflection AI (co-founder and CEO)  
Made Oct 9, 2025 · resolves by Mar 31, 2026 · stated confidence: none stated (stated target) · ❌ Miss  
Grading: **🎯 Objective**

> (TechCrunch's wording, from its interview with Laskin) the first of which the company is aiming to release early next year.

**Resolution criteria:** HIT if the first Reflection frontier model (weights) is publicly released by 2026-03-31 (the reading of 'early next year'). Still a MISS under a generous 2026-06-30 cutoff.

**Status:** Beam was previewed on 2026-10-05 and its weights were released on 2026-10-16 under Apache 2.0, about 6.5 months after the target. Reflection says its next model is already in training.

**Source:** [Reflection AI raises $2B to be America's open frontier AI lab (TechCrunch)](https://techcrunch.com/2025/10/09/reflection-raises-2b-to-be-americas-open-frontier-ai-lab-challenging-deepseek/) (Press report of an interview (the target date is TechCrunch's wording, not a direct quote). Reflection's own announcement post (reflection.ai/blog/building-frontier-open-intelligencence) gives no release date, so TechCrunch remains the best available source.)
  
**Resolution source:** https://reflection.ai/blog/beam-is-available
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261128001716/https://techcrunch.com/2025/10/09/reflection-raises-2b-to-be-americas-open-frontier-ai-lab-challenging-deepseek/)

</details>

### Compute, Scaling & Benchmarks

*Trend-based forecasts of compute, cost and benchmark progress.*

<details>
<summary><b>AP-020</b> · David Owen: If scaling persists, frontier training clusters in 2030 will cost over $100B and support training runs of about 10^29 FLOP.</summary>

**David Owen**, Epoch AI (report commissioned by Google DeepMind)  
Made Sep 16, 2025 · resolves by Dec 31, 2030 · stated confidence: none stated ('scaling is likely to continue to 2030') · ⏳ Pending  
Grading: **🧭 Interpretive**

> On current trends, the clusters used for training frontier AI would cost over $100B by 2030. Such clusters could support training runs of about 10^29 FLOP.

**Resolution criteria:** HIT if, by 2030-12-31, a frontier AI training cluster costing over $100B is publicly reported, or Epoch AI's data shows a training run of about 10^29 FLOP (within roughly an order of magnitude). It is a conditional trend extrapolation ('likely to continue'), not a point bet, so grading is interpretive.

**Status:** Not yet resolved. The report says the investments are daunting but surmountable and that power is unlikely to be a bottleneck before 2028.

**Source:** [What will AI look like in 2030? (David Owen, Epoch AI)](https://epoch.ai/publications/what-will-ai-look-like-in-2030) (Research report summary on the author's institute site)
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261119191550/https://epoch.ai/publications/what-will-ai-look-like-in-2030)
  
**Live tracker / market:** [Epoch AI: GPU clusters database](https://epoch.ai/data/gpu-clusters)

</details>

### Autonomous AI Research & Coding

*AI-written code, software-engineering automation, agents and automated AI researchers.*

<details>
<summary><b>AP-004</b> · John Schulman: Asked when AI researchers get roughly a 10x productivity uplift (the host's framing), Schulman said about two years from Sep 2026.</summary>

**John Schulman**, Thinking Machines Lab (chief scientist)  
Made Sep 11, 2026 · resolves by Sep 11, 2028 · stated confidence: none stated (point estimate) · ⏳ Pending  
Grading: **🧭 Interpretive**

> I would say two years. (answering Dwarkesh Patel on when AI researchers get ~10x uplift)

**Resolution criteria:** HIT if, by 2028-09-11, credible lab-reported or independent measurement shows about 10x uplift in AI-research productivity from AI tools. Schulman declined to give a single scalar for productivity overall, and the '10x' framing was restated by the host, so grading is interpretive.

**Status:** OpenAI reported on 2026-09-06 that its models complete over a third of day-long research tasks unaided, but there is no 10x measurement yet.

**Source:** [AI researchers debate how close we are to recursive self-improvement (Dwarkesh Podcast, with Schulman, Millidge, O'Neill)](https://www.dwarkesh.com/p/john-beren-charlie) (Podcast transcript (host's published transcript))
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261201163842/https://www.dwarkesh.com/p/john-beren-charlie)

</details>

<details>
<summary><b>AP-019</b> · Brendan Halstead: 60% chance of an 'Automated Coder' by Jan 2030 and 80% by Jan 2035.</summary>

**Brendan Halstead**, AI Futures Project  
Made Aug 16, 2026 · resolves by Jan 1, 2030 · stated confidence: 60% by Jan 2030; 80% by Jan 2035 (Halstead's all-things-considered view) · ⏳ Pending  
Grading: **🧭 Interpretive** · stated probability: **0.60**

> Overall, the model's 70% on AC by Jan 2030 and nearly 90% by Jan 2035 feels too confident, so I reduce these to 60% and 80%.

**Resolution criteria:** HIT if, by 2030-01-01, an Automated Coder exists, defined by the authors as 'an AI for which the leading AI company would rather fire its human software engineers than forego AI usage for coding'. The 80% tranche resolves 2035-01-01. Interpretive: depends on company behavior, not a benchmark.

**Status:** Not yet resolved. The post's model gives 70% and nearly 90% for the same dates; Halstead lowered them for unknown unknowns. Co-authors Kokotajlo and Lifland give their own medians, which are in charts not quoted here.

**Source:** [Q2.5 2026 Timelines Update: Uplift and Revenue (AI Futures Project; Lifland, Kokotajlo, Halstead)](https://blog.aifutures.org/p/q25-2026-timelines-update-uplift) (Author's own blog post)
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261125183819/https://blog.aifutures.org/p/q25-2026-timelines-update-uplift)
  
**Live tracker / market:** [METR task-completion time horizons (tracker; no longer actively updated)](https://metr.org/time-horizons/)

</details>

<details>
<summary><b>AP-022</b> · Jeff Dean: In 2027 there will be a lot more automation of ML systems themselves: systems improving their own capabilities through automated problem decomposition and tight automatic experiment loops (his 'bold prediction' for 2027).</summary>

**Jeff Dean**, Discovery Loop (co-founder and CEO); said this as Google's chief scientist  
Made Jul 25, 2026 · resolves by Dec 31, 2027 · stated confidence: none stated (his 'bold prediction' for 2027) · ⏳ Pending  
Grading: **🧭 Interpretive**

> I think you will see a lot more automation of ML systems themselves — basically getting ML systems to improve their capabilities by running lots of experiments, breaking things down into subproblems, running those subproblems in a tight automatic experimentation loop, putting the results together, and being able to get some improved system out from that fully automated problem decomposition and automated experimentation.

**Resolution criteria:** HIT if, by 2027-12-31, a lab publicly documents an ML system that was improved by an automated loop that broke the goal into subproblems, ran the experiments and merged the results, with little human help, plus at least one use of the same loop in a non-ML science or engineering field. It is a 'more automation' trend call, so grading is interpretive.

**Status:** Not yet resolved. Dean said this as Google's chief scientist; Discovery Loop, which he co-founded later in 2026, is building toward this kind of automated research loop.

**Source:** [Jeff Dean: The 1% Rule for Building in AI (Y Combinator Root Access transcript, page title 'Jeff Dean: Where Startups Can Still Win'; Startup School 2026 talk with Diana Hu)](https://www.ycrootaccess.com/p/jeff-dean-the-1-rule-for-building) (Talk transcript on Y Combinator's own site (Startup School 2026, July 25; transcript posted July 30))
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261119192337/https://www.ycrootaccess.com/p/jeff-dean-the-1-rule-for-building)

</details>

<details>
<summary><b>AP-028</b> · Jensen Huang: Huang hopes that in about 10 years (by around March 2036) NVIDIA will have roughly 75,000 employees working with about 7.5 million AI agents.</summary>

**Jensen Huang**, NVIDIA (co-founder and CEO)  
Made Mar 2026 · resolves by Mar 31, 2036 · stated confidence: 'hopefully' (stated as a goal) · ⏳ Pending  
Grading: **🧭 Interpretive**

> In 10 years, we will hopefully have 75,000 employees, as small as possible, as big as necessary. They're going to be super busy. Those 75,000 employees will be working with 7.5 million agents.

**Resolution criteria:** HIT if, by 2036-03-31, NVIDIA reports roughly 75,000 employees (within about 15%) and says it runs on the order of 7.5 million AI agents (about 100 per employee). Headcount is in NVIDIA's annual reports, but the agent count would be self-reported and 'hopefully' marks it as an aim, so grading is interpretive.

**Status:** Not yet resolved. NVIDIA had about 42,000 employees when he said this.

**Source:** [CEO Jensen Huang On the Future of Nvidia (CNET video of the GTC 2026 media Q&A); reported by Fortune, Mar 19 2026](https://www.youtube.com/watch?v=cwOQUjxyw1Q) (Video of the GTC 2026 media Q&A posted by CNET (quote checked against Fortune's report and the video's transcript text))
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20260408053331/https://www.youtube.com/watch?v=cwOQUjxyw1Q)

</details>

<details>
<summary><b>AP-011</b> · Dario Amodei: Within roughly 6-12 months of Jan 2026, models will do most, maybe all, of what software engineers do end to end.</summary>

**Dario Amodei**, Anthropic (CEO)  
Made Jan 2026 · resolves by Jan 31, 2027 · stated confidence: none stated ('we might be') · ⏳ Pending  
Grading: **🧭 Interpretive**

> I think, I don't know, we might be six to 12 months away from when the model is doing most, maybe all of what SWEs do end to end.

**Resolution criteria:** HIT if, by 2027-01-31, a deployed model is credibly shown doing most of what a software engineer does end to end. 'Most' is vague, so grading is interpretive. Hedged ('might be').

**Status:** Amodei says Anthropic engineers already let the model write the code and edit it.

**Source:** [The day after AGI: Amodei and Hassabis at Davos 2026 (WEF Radio Davos transcript, speech-recognition generated)](https://www.weforum.org/podcasts/radio-davos/episodes/ai-agi-dario-amodei-demis-hassabis/) (Event transcript (WEF, auto-generated))
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261010220555/https://www.weforum.org/podcasts/radio-davos/episodes/ai-agi-dario-amodei-demis-hassabis/)
  
**Live tracker / market:** [METR task-completion time horizons (tracker; no longer actively updated)](https://metr.org/time-horizons/)

</details>

<details>
<summary><b>AP-008</b> · Sam Altman: OpenAI's internal goal: an automated AI research intern, running on hundreds of thousands of GPUs, by September 2026 (Altman: 'we may totally fail at this goal').</summary>

**Sam Altman**, OpenAI (CEO)  
Made Oct 28, 2025 · resolves by Sep 30, 2026 · stated confidence: none stated ('may totally fail') · 🟡 Partial  
Grading: **🧭 Interpretive**

> We have set internal goals of having an automated AI research intern by September of 2026 running on hundreds of thousands of GPUs ... We may totally fail at this goal.

**Resolution criteria:** HIT if, by 2026-09-30, OpenAI has a system that carries out well-defined research tasks under human direction and that claim is backed by an independent check. An OpenAI-only report counts as partial under the tracker's self-grade rule.

**Status:** OpenAI said on 2026-09-06 that it had reached the goal, and Altman repeated it at DevDay on 2026-09-29, on time. The only evidence is OpenAI's own report of a supervised system (humans still set research priorities), with no independent test, so it is graded partial under the tracker's self-grade rule (same treatment as AP-021). Regraded from hit on 2026-12-02.

**Source:** [Sam Altman on X (OpenAI's own page links this post as the goal's announcement); quote text also confirmed via OpenAI's Sep 2026 post](https://x.com/sama/status/1983584366547829073) (Official X post (page itself not fetched; text confirmed through OpenAI's blog and a repost))
  
**Resolution source:** https://openai.com/index/research-acceleration-view-inside-openai/
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20260302053252/https://x.com/sama/status/1983584366547829073)

</details>

<details>
<summary><b>AP-009</b> · Sam Altman: OpenAI's internal goal: a true automated AI researcher by March 2028 (Altman: 'we may totally fail at this goal').</summary>

**Sam Altman**, OpenAI (CEO; chief scientist)  
Made Oct 28, 2025 · resolves by Mar 31, 2028 · stated confidence: none stated ('may totally fail') · ⏳ Pending  
Grading: **🧭 Interpretive**

> We have set internal goals of having an automated AI research intern by September of 2026 running on hundreds of thousands of GPUs, and a true automated AI researcher by March of 2028. We may totally fail at this goal.

**Resolution criteria:** HIT if, by 2028-03-31, OpenAI credibly reports a system that autonomously delivers on larger research projects. Pachocki described the target as a 'system capable of autonomously delivering on larger research projects'. Self-reported.

**Status:** Not yet resolved. On 2026-09-06 OpenAI wrote that it is 'making strong progress toward creating an automated AI researcher by March of 2028'. Pachocki described the target as a system capable of autonomously delivering on larger research projects.

**Source:** [Sam Altman on X, Oct 28 2025 (summary of OpenAI's livestream; OpenAI restated the goal on Sep 6 2026)](https://x.com/sama/status/1983584366547829073) (Post by OpenAI's CEO on X (OpenAI's own page links this post as the goal's announcement))
  
**Resolution source:** https://openai.com/index/research-acceleration-view-inside-openai/
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20260302053252/https://x.com/sama/status/1983584366547829073)

</details>

<details>
<summary><b>AP-018</b> · Andrej Karpathy: AI agents that work like an employee or intern you would hire (continual learning, multimodality, computer use) take about a decade, i.e. roughly 2035.</summary>

**Andrej Karpathy**, Eureka Labs (founder) when he said this; joined Anthropic in May 2026  
Made Oct 17, 2025 · resolves by Oct 17, 2035 · stated confidence: none stated ('about a decade', an intuition) · ⏳ Pending  
Grading: **🧭 Interpretive**

> You should think of it almost like an employee or an intern that you would hire to work with you... They don't have continual learning. You can't just tell them something and they'll remember it. They're cognitively lacking and it's just not working. It will take about a decade to work through all of those issues.

**Resolution criteria:** HIT if, by 2035-10-17, AI agents are widely preferred over hiring a human employee or intern for knowledge-work tasks, including continual learning, multimodality and computer use. Karpathy calls his decade an intuition from ~15 years of watching predictions, so grading is interpretive.

**Status:** Long-horizon. Not yet resolved; Karpathy calls his decade an intuition and says the problems are tractable but difficult.

**Source:** [Andrej Karpathy: AGI is still a decade away (Dwarkesh Podcast, host's published transcript)](https://www.dwarkesh.com/p/andrej-karpathy) (Podcast transcript (host's published transcript))
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261202074437/https://www.dwarkesh.com/p/andrej-karpathy)

</details>

<details>
<summary><b>AP-021</b> · Jeff Dean: An AI system operating 24/7 at the level of a junior engineer is probably possible 'in the next year-ish' (said May 2025; the tracker reads that as a mid-2026 deadline).</summary>

**Jeff Dean**, Discovery Loop (co-founder and CEO); said this as Google's chief scientist  
Made May 2025 · resolves by Jun 30, 2026 · stated confidence: 'probably' · 🟡 Partial  
Grading: **🧭 Interpretive**

> Not that far. ... Every year in AI seems like a dog seven or something. I will claim that's probably possible in the next year-ish.

**Resolution criteria:** HIT if, by the tracker's cutoff of 2026-06-30 (our reading of 'the next year-ish' counted from May 2025), agents can do the work of a junior software engineer around the clock (long-running coding, testing and debugging with light supervision). 'Year-ish' and 'junior engineer' are loose, so grading is interpretive.

**Status:** Graded after the 2026-06-30 cutoff. At YC's Startup School on 2026-07-25 (transcript posted 2026-07-30), Dean was asked to grade this May 2025 call and said that, depending on the definition of junior engineer, it 'seems pretty spot on', and that progress on long-running agentic coding tasks was faster than he expected. That is his own grade, and there is no agreed test for 'junior engineer', so it is marked partial rather than hit.

**Source:** [Google's Jeff Dean on the Coming Era of Virtual Engineers (Sequoia Training Data, live at AI Ascent 2025)](https://sequoiacap.com/podcast/training-data-jeff-dean) (Official podcast transcript (live Q&A answer))
  
**Resolution source:** https://www.ycrootaccess.com/p/jeff-dean-the-1-rule-for-building
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20260810041546/https://sequoiacap.com/podcast/training-data-jeff-dean)

</details>

<details>
<summary><b>AP-010</b> · Dario Amodei: AI will be writing 90% of code within three to six months of March 2025, and may be writing essentially all code within twelve months.</summary>

**Dario Amodei**, Anthropic (CEO)  
Made Mar 10, 2025 · resolves by Sep 10, 2025 · stated confidence: none stated ('I think') · ❌ Miss  
Grading: **🧭 Interpretive**

> I think we'll be there in three to six months - where AI is writing 90 percent of the code. And then in twelve months, we may be in a world where AI is writing essentially all of the code.

**Resolution criteria:** HIT if, by about 2025-09-10, credible industry-wide measures show AI producing roughly 90% of code written. Anthropic-only figures do not count.

**Status:** Industry-wide figures were far lower in Sep 2025 (Microsoft ~20-30%, Google ~30% in Apr 2025). Anthropic later said Claude writes ~90% of code for most of its teams, but that is one company and disputed. Graders split between wrong and partly right.

**Source:** [CEO Speaker Series with Dario Amodei of Anthropic (Council on Foreign Relations)](https://www.cfr.org/event/ceo-speaker-series-dario-amodei-anthropic) (Event transcript (CFR))
  
**Resolution source:** https://www.itpro.com/technology/artificial-intelligence/anthropic-ceo-dario-amodei-ai-generated-code
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261011200015/https://www.cfr.org/event/ceo-speaker-series-dario-amodei-anthropic)

</details>

<details>
<summary><b>AP-014</b> · Leopold Aschenbrenner: By 2027, models will be able to do the work of an AI researcher or engineer ('AGI by 2027 is strikingly plausible').</summary>

**Leopold Aschenbrenner**, Independent (author of Situational Awareness, June 2024; investor)  
Made Jun 2024 · resolves by Dec 31, 2027 · stated confidence: none stated ('strikingly plausible') · ⏳ Pending  
Grading: **🧭 Interpretive**

> it is strikingly plausible that by 2027, models will be able to do the work of an AI researcher/engineer.

**Resolution criteria:** HIT if, by 2027-12-31, a model can fully do the job of an AI researcher or engineer (his definition: could fully automate his or his friends' jobs). Hedged ('strikingly plausible'), no probability. Source is the public June 2024 essay only.

**Status:** No fully automated AI researcher is publicly shown yet. OpenAI targets March 2028 (AP-009).

**Source:** [Situational Awareness: I. From GPT-4 to AGI: Counting the OOMs (June 2024)](https://situational-awareness.ai/from-gpt-4-to-agi/) (Public essay (situational-awareness.ai))
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261125181910/https://situational-awareness.ai/from-gpt-4-to-agi/)

</details>

### AGI / Transformative AI Timelines

*Dated probability estimates and public bets on general capability.*

<details>
<summary><b>AP-017</b> · John Schulman: An AI that dominates top human experts across every kind of computer-based work, including tasks that take a human three years, arrives in 3-4 years from Sep 2026.</summary>

**John Schulman**, Thinking Machines Lab (chief scientist)  
Made Sep 11, 2026 · resolves by Sep 11, 2030 · stated confidence: none stated (range estimate: 3-4 years) · ⏳ Pending  
Grading: **🧭 Interpretive**

> I would say 3-4 years. (answering Dwarkesh Patel's final rapid-fire question: 'An AI which dominates top human experts across every single field of work that can be done over a computer... if it takes three years or something, the AI will still do better than humans.')

**Resolution criteria:** HIT if, by 2030-09-11 (the 4-year end of his range), an AI system is credibly shown to outperform top human experts across essentially all computer-based work, including multi-year projects. The host framed the question and the co-guest called it 'basically just ASI', so grading is interpretive.

**Status:** Not yet resolved. Schulman adds that physical and 3D work such as mechanical engineering may take longer.

**Source:** [AI researchers debate how close we are to recursive self-improvement (Dwarkesh Podcast, with Schulman, Millidge, O'Neill)](https://www.dwarkesh.com/p/john-beren-charlie) (Podcast transcript (host's published transcript))
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261201163842/https://www.dwarkesh.com/p/john-beren-charlie)

</details>

<details>
<summary><b>AP-016</b> · Dario Amodei: A 'country of geniuses in a data center' arrives within about 1-2 years (maybe 1-3) of Feb 2026, which he calls a 50/50 hunch; he puts 95-99% on it within 10 years.</summary>

**Dario Amodei**, Anthropic (CEO)  
Made Feb 13, 2026 · resolves by Feb 13, 2029 · stated confidence: ~50% for 1-2 (maybe 1-3) years; 90% (in another passage, 95-99%) within 10 years · ⏳ Pending  
Grading: **🧭 Interpretive** · stated probability: **0.50**

> My picture for that, if you made me guess, is one to two years, maybe one to three years. It's really hard to tell. I have a strong view—99%, 95%—that all this will happen in 10 years. I think that's just a super safe bet. I have a hunch—this is more like a 50/50 thing—that it's going to be more like one to two, maybe more like one to three.

**Resolution criteria:** HIT if, by 2029-02-13 (the outer 3-year bound; the 1-2 year window ends 2028-02-13), models are publicly shown to match 'a country of geniuses in a data center', which Amodei illustrates as not preferring a human editor of six months over an AI that has worked with you for six months. Separate 90% claim: by 2036-02-13. Interpretive: no benchmark is specified.

**Status:** Not yet resolved. Amodei separately says coding specifically will be there in 1-2 years (see AP-011).

**Source:** [Dario Amodei: "We are near the end of the exponential" (Dwarkesh Podcast, host's published transcript)](https://www.dwarkesh.com/p/dario-amodei-2) (Podcast transcript (host's published transcript))
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261121053715/https://www.dwarkesh.com/p/dario-amodei-2)

</details>

<details>
<summary><b>AP-013</b> · Demis Hassabis: 50% chance of a system that exhibits all human cognitive capabilities by the end of the decade (Hassabis said in Jan 2026 he is on the same timeline). In May 2026 he put it at 2030 plus or minus a year.</summary>

**Demis Hassabis**, Google DeepMind (co-founder and CEO)  
Made Jan 2026 · resolves by Dec 31, 2030 · stated confidence: 50% by end of decade (2030 plus or minus a year as of May 2026) · ⏳ Pending  
Grading: **🧭 Interpretive** · stated probability: **0.50**

> Yeah, look, I think I'm still on the same kind of timeline. (Davos, Jan 2026, replying to a question about his 50%-by-end-of-decade estimate)

**Resolution criteria:** HIT if, by 2030-12-31, a system shows all the cognitive capabilities humans have, including inventing new hypotheses and theories (his stated bar). His May 2026 window runs 2029-2031. Needs a judgment call.

**Status:** In May 2026 he said progress is 'according to plan' and his confidence interval has narrowed. He names missing memory, long-term reasoning and planning.

**Source:** [The day after AGI: Amodei and Hassabis at Davos 2026 (WEF Radio Davos transcript)](https://www.weforum.org/podcasts/radio-davos/episodes/ai-agi-dario-amodei-demis-hassabis/) (Event transcript (WEF, auto-generated))
  
**Resolution source:** https://www.youtube.com/watch?v=4tVCHeAv0D4
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261010220555/https://www.weforum.org/podcasts/radio-davos/episodes/ai-agi-dario-amodei-demis-hassabis/)
  
**Live tracker / market:** [Metaculus: date of first general AI system](https://www.metaculus.com/questions/5121/date-of-artificial-general-intelligence/)

</details>

<details>
<summary><b>AP-015</b> · Gary Marcus: By the end of 2027, AI systems will not be able to perform 8 of 10 listed AGI-flavored tasks. Marcus stakes $2,000 against Brundage's $20,000.</summary>

**Gary Marcus**, Independent (author and cognitive scientist); counterparty is an independent AI policy researcher  
Made Dec 30, 2024 · resolves by Dec 31, 2027 · stated confidence: none stated (the 10:1 odds reflect Brundage's confidence, not Marcus's) · ⏳ Pending  
Grading: **🎯 Objective**

> If there exist AI systems that can perform 8 of the 10 tasks below by the end of 2027, as determined by our panel of judges, Gary will donate $2,000 to a charity of Miles' choice; if AI can do fewer than 8, Miles will donate $20,000 to a charity of Gary's choice.

**Resolution criteria:** A mutually agreed judge panel decides after 2027-12-31 whether AI can perform 8 of 10 tasks (e.g. follow a new movie, reliably write bug-free code of more than 10,000 lines, convert 3 proofs to symbolic form). Marcus wins if fewer than 8. Feasibility at modest cost counts (the post cites ~$1M compute plus ~10 person-weeks per task).

**Status:** Unresolved. The panel's ruling may come months after the deadline. A third-party tracker (naysayers.charliedeck.com) reports Marcus conceded in Sep 2026 that autoformalization and possibly reliable coding may now be within reach; not independently checked.

**Source:** [Where will AI be at the end of 2027? A bet (Gary Marcus and Miles Brundage)](https://garymarcus.substack.com/p/where-will-ai-be-at-the-end-of-2027) (Bet terms posted by both parties)
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261123083916/https://garymarcus.substack.com/p/where-will-ai-be-at-the-end-of-2027)
  
**Live tracker / market:** [Manifold: Will Miles Brundage win his bet with Gary Marcus?](https://manifold.markets/dreev/will-miles-brundage-win-his-bet-wit)

</details>

<details>
<summary><b>AP-026</b> · Jensen Huang: Huang's guess: within five years of March 2024, AI will do well on every test humans take (math, reasoning, history, biology, medical and bar exams, SAT, MCAT and the like), if AGI is defined as passing human tests.</summary>

**Jensen Huang**, NVIDIA (co-founder and CEO)  
Made Mar 1, 2024 · resolves by Mar 1, 2029 · stated confidence: 'I'm guessing' (conditional on defining AGI as passing human tests) · ⏳ Pending  
Grading: **🧭 Interpretive**

> If I gave an AI a lot of math tests and reasoning tests and a history test and biology tests and medical exams and bar exams and you name it, SATs and MCATs and every single test that you can possibly imagine, you make that list of tests and you put it in front of the computer science industry, I'm guessing in five years' time we'll do well on every single one of them. And so if your definition of AGI is that it passes human tests, then I will tell you five years.

**Resolution criteria:** HIT if, by 2029-03-01, public results show AI systems scoring at or above typical passing or expert-human level on essentially every major human exam category he listed (math, reasoning, history, biology, medical licensing including specialty boards, bar, SAT, MCAT). 'Do well' and 'every single test' are loose, and he said human-level intelligence is a separate, harder question, so grading is interpretive.

**Status:** Not yet resolved. In September 2026 Huang posted that 'AGI has arrived' about OpenAI's GPT-6 Astra; that is his own claim and is not a test-by-test check, so it does not resolve this entry.

**Source:** [Keynote by NVIDIA CEO Jensen Huang at 2024 SIEPR Economic Summit (Stanford SIEPR, official video; Q&A with John Shoven)](https://www.youtube.com/watch?v=cEg8cOx7UZk) (Official event video posted by Stanford SIEPR (quote checked against its captions; SIEPR's own write-up confirms the five-year call))
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261121151255/https://www.youtube.com/watch?v=cEg8cOx7UZk)

</details>

<details>
<summary><b>AP-012</b> · Shane Legg: 50% chance of AGI by 2028. AGI is defined as meeting human performance across the full breadth of cognitive tasks.</summary>

**Shane Legg**, Google DeepMind (co-founder and chief AGI scientist)  
Made Oct 26, 2023 · resolves by Dec 31, 2028 · stated confidence: 50% · ⏳ Pending  
Grading: **🧭 Interpretive** · stated probability: **0.50**

> I think there's a 50% chance that we have AGI by 2028. Now, it's just a 50% chance.

**Resolution criteria:** HIT if, by 2028-12-31, an AI system matches human performance across a broad suite of cognitive tasks, and with real effort no human-level task can be found where it falls short (Legg's own test in the same interview). Needs a judgment call.

**Status:** Same estimate he gave in 2011. Legg says he will not be surprised if it slips into 2029.

**Source:** [Shane Legg (DeepMind Founder) - 2028 AGI, superhuman alignment, new architectures (Dwarkesh Podcast)](https://www.dwarkesh.com/p/shane-legg) (Podcast transcript (host's published transcript))
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261104081831/https://www.dwarkesh.com/p/shane-legg)
  
**Live tracker / market:** [Metaculus: date of first general AI system](https://www.metaculus.com/questions/5121/date-of-artificial-general-intelligence/)

</details>

<details>
<summary><b>AP-023</b> · Jeff Clune: 30% chance that by 2030 AI does more than 50% of the economically valuable work humans were paid for in 2023.</summary>

**Jeff Clune**, Recursive (co-founder); said this as a UBC professor and DeepMind senior research advisor  
Made Mar 27, 2023 · resolves by Dec 31, 2030 · stated confidence: 30% · ⏳ Pending  
Grading: **🧭 Interpretive** · stated probability: **0.30**

> I heard you once predicted a 30% chance of AGI by 2030. ... I still think that's possible. If anything, I might be a little bit more aggressive now, but I think right now I'll stick with it. ... if you define it like I have is something like ... AI doing 50% of the work that got paid for in 2023, that definition, it probably will be something that will hit, I say 2030.

**Resolution criteria:** HIT if, by 2030-12-31, a credible economic study shows AI systems performing more than 50% of the work humans were paid for in 2023. As a 30% call, a miss is the expected outcome; it is scored for calibration.

**Status:** Not yet resolved. First made at the December 2022 AGI Debate and restated in this March 2023 interview.

**Source:** [TalkRL podcast transcript: Jeff Clune (E41)](https://www.talkrl.com/episodes/jeff-clune/transcript) (Official podcast transcript)
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20250124060930/https://www.talkrl.com/episodes/jeff-clune/transcript)

</details>

### AI for Mathematics

*Dated calls on AI solving open problems and Millennium Prize problems.*

<details>
<summary><b>AP-025</b> · Tudor Achim: The first Millennium Prize problem will be solved with AI by 2028, possibly in 2027.</summary>

**Tudor Achim**, Harmonic (co-founder and CEO)  
Made Mar 24, 2026 · resolves by Dec 31, 2028 · stated confidence: 'definitely' by 2028 · ⏳ Pending  
Grading: **🎯 Objective**

> [I] think definitely by 2028, we'll have it, possibly 2027.

**Resolution criteria:** HIT if, by 2028-12-31, the Clay Mathematics Institute recognizes (or the math community broadly accepts) a solution to a Millennium Prize problem that AI substantially produced. A self-announced proof alone does not count.

**Status:** Not yet resolved. Achim repeated 'Millennium Prize, 2028' as Harmonic's five-year vision in October 2026. The September 2026 OpenAI Navier–Stokes claim has not been recognized by the Clay Institute.

**Source:** [Vlad Tenev and Tudor Achim on mathematical superintelligence (Summation with Auren Hoffman)](https://summation.buzzsprout.com/1783651/episodes/18896375-vlad-tenev-and-tudor-achim-on-mathematical-superintelligence-why-math-is-harder-than-code-for-llms-and-the-end-of-buggy-software) (Podcast episode (quote taken from a third-party transcript at about 16:00))
  
**Resolution source:** https://www.claymath.org/news/navier-stokes-announcement/
  
**Live tracker / market:** [Manifold: Will an AI solve a Millennium problem by EOY 2027?](https://manifold.markets/DanielMittelman/will-an-ai-solve-a-millennium-probl)

</details>

<details>
<summary><b>AP-024</b> · Vlad Tenev: A Millennium Prize problem is solved by a human and AI together by 2028 (fully AI by about 2029; Navier–Stokes possibly in 2026, Riemann hypothesis in 2029).</summary>

**Vlad Tenev**, Harmonic (co-founder; also Robinhood CEO)  
Made Sep 24, 2024 · resolves by Dec 31, 2028 · stated confidence: none stated (lightning-round guess) · ⏳ Pending  
Grading: **🎯 Objective**

> Hybrid, I could see 2028. ... Navier–Stokes might be 2026. Riemann hypothesis, I'll give you 2029.

**Resolution criteria:** HIT if, by 2028-12-31, the Clay Mathematics Institute recognizes (or the math community broadly accepts) a solution to a Millennium Prize problem in which AI did a significant share of the work. A self-announced proof alone does not count.

**Status:** Not yet resolved. OpenAI announced an AI proof for Navier–Stokes in September 2026, but the Clay Institute still lists the problem as active and mathematicians have questioned whether the Lean proof matches the written one.

**Source:** [Why Vlad Tenev and Tudor Achim of Harmonic Think AI Is About to Change Math (Sequoia Training Data)](https://sequoiacap.com/podcast/training-data-harmonic) (Official podcast transcript (lightning round))
  
**Resolution source:** https://www.claymath.org/news/navier-stokes-announcement/
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261107133752/https://sequoiacap.com/podcast/training-data-harmonic)
  
**Live tracker / market:** [Metaculus: Will the next Millennium Prize Problem be solved by AI?](https://www.metaculus.com/questions/4923/will-the-next-millennium-prize-problem-be-solved-by-ai/)

</details>

### World Models, Robotics & New Paradigms

*Architectural shifts beyond autoregressive LLMs, and embodied AI.*

<details>
<summary><b>AP-027</b> · Jensen Huang: Robots with human-level capabilities arrive in 2026.</summary>

**Jensen Huang**, NVIDIA (co-founder and CEO)  
Made Jan 6, 2026 · resolves by Dec 31, 2026 · stated confidence: none stated (flat answer: 'This year') · ⏳ Pending  
Grading: **🧭 Interpretive**

> This year. ... Because I know how fast the technology's moving. You're going to see some pretty amazing things. (asked at CES 2026 when robots would have human-level capabilities)

**Resolution criteria:** HIT if, by 2026-12-31, a robot is publicly shown doing a broad range of physical tasks at human level (locomotion, grasping and fine manipulation) outside a staged demo. Huang himself said fine motor skills were still hard, and 'human-level capabilities' has no agreed test, so grading is interpretive.

**Status:** Due at the end of December 2026; not graded yet. At the time Huang said fine motor skills and touch were still hard, and analysts at CES said commercial humanoids were still a long way off.

**Source:** [Robots with human-type capabilities are coming this year, says Nvidia CEO (Sky News, Jan 7 2026; CES 2026 press Q&A)](https://news.sky.com/story/robots-with-human-type-capabilities-are-coming-this-year-says-nvidia-ceo-13491412) (Press Q&A answer reported by the outlet whose correspondent asked the question; also reported by Tom's Hardware, which attended)
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20260215163801/https://news.sky.com/story/robots-with-human-type-capabilities-are-coming-this-year-says-nvidia-ceo-13491412)

</details>

<details>
<summary><b>AP-006</b> · Sergey Levine: Robots can fully autonomously run a household by about 2030 (median estimate, 5 years from Sep 2025).</summary>

**Sergey Levine**, Physical Intelligence (co-founder)  
Made Sep 12, 2025 · resolves by Sep 12, 2030 · stated confidence: ~50% (stated as median) · ⏳ Pending  
Grading: **🧭 Interpretive** · stated probability: **0.50**

> I think five is a good median.

**Resolution criteria:** HIT if, by 2030-09-12, a general-purpose robot is shown fully autonomously running a household (the host's framing; Levine's median, so a 50/50 call). Grading needs a judgment call on 'fully autonomous'.

**Status:** Long-horizon. Physical Intelligence's pi0.5 handles simple cleaning tasks in unseen homes, but not at consumer-grade reliability.

**Source:** [Fully autonomous robots are much closer than you think - Sergey Levine (Dwarkesh Podcast)](https://www.dwarkesh.com/p/sergey-levine) (Podcast transcript (host's published transcript))
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20260905202441/https://www.dwarkesh.com/p/sergey-levine)

</details>

<details>
<summary><b>AP-007</b> · Yann LeCun: Within about five years of Jan 2025, autoregressive LLMs will no longer be the central component of AI systems, replaced by world-model architectures.</summary>

**Yann LeCun**, AMI Labs (co-founder; at Meta when he said this)  
Made Jan 23, 2025 · resolves by Jan 23, 2030 · stated confidence: none stated ('probably three to five years') · ⏳ Pending  
Grading: **🧭 Interpretive**

> I think the shelf life of the current paradigm, large language model, is fairly short, probably three to five years. I think within five years, nobody in their right mind would use them anymore. It is not as kind of the central component of any AI system.

**Resolution criteria:** HIT if, by 2030-01-23, leading deployed AI systems are no longer built around autoregressive LLMs as their central component. Hyperbolic phrasing, so grading is interpretive.

**Status:** LLMs still dominate as of Dec 2026. LeCun's AMI Labs raised ~$1B in Mar 2026 to pursue the world-model path.

**Source:** [Debating Technology (World Economic Forum Annual Meeting 2025, official session transcript; LeCun with Dava Newman and Ina Turpen Fried)](https://www.weforum.org/podcasts/agenda-dialogues/episodes/debating-technology/) (Official WEF session transcript (upgraded from the TechCrunch report, which is the same talk))
  
**Archived source:** [Wayback Machine snapshot](https://web.archive.org/web/20261007203856/https://www.weforum.org/podcasts/agenda-dialogues/episodes/debating-technology/)

</details>

## Inclusion criteria & methodology

AI forecasts are everywhere but rarely written in a form that can be graded. This list keeps only claims that someone can later score as a hit or a miss. An entry must have:

1. **A named person or lab** speaking publicly, with a public primary source (their own blog, essay, paper, official post, or a recorded interview or transcript). Where only a press report exists, the entry says so.
2. **A concrete resolution condition** that an outside observer can check.
3. **A target date or window**, stated by the author or clearly implied by their wording.
4. **A verbatim quote** and an honest note on whether a confidence level was stated.

Vague claims ("AGI soon"), second-hand paraphrases and non-public material are not included. Each entry is tagged `objective` or `interpretive`, and `stated_probability` is filled only when the author gave an explicit number (a stated median counts as 0.50). Where a verified live tracker or prediction market exists it is linked as `market_url`, and sources carry a Wayback Machine `archive_url` when a snapshot exists. Resolved items keep their original wording. `Resolves by` is the author's date, or the end of the window they described. Items are reviewed monthly after their deadline; a grade carries a linked source wherever one exists, and self-reported milestones are flagged as such. Data lives in [`data/predictions.json`](data/predictions.json); this README is generated from it by [`scripts/render_readme.py`](scripts/render_readme.py).

## How to contribute

Open a [prediction submission issue](../../issues/new?template=submit-prediction.yml), or send a pull request that appends an object to `data/predictions.json` (copy an existing entry for the schema) and then runs:

```bash
python3 scripts/render_readme.py          # regenerate README.md
python3 scripts/render_readme.py --check  # validate schema and README freshness
```

CI runs the check on every pull request. To propose a grade, open an issue with the evidence link.

## License

[MIT](LICENSE)
