# AI Predictions Tracker

A curated, community-maintainable list of **dated, falsifiable predictions** about AI progress made by neolab founders, frontier-lab leaders and independent researchers, each linked to the original blog post, essay, interview or talk where it was made.

*Last updated Dec 2, 2026.*

### Background

AI forecasts are everywhere, but they are rarely written down in a form that can be graded. This list keeps only claims that someone can later score as a hit or a miss, so it works as a calibration scoreboard rather than a collection of quotes. Where possible a link goes to the primary source.

### Inclusion criteria

An entry must have:

1. **A named person or lab** speaking publicly, with a public primary source (their own blog, essay, paper, official post, or a recorded interview/transcript).
2. **A concrete resolution condition**: something an outside observer can check.
3. **A target date or window**, stated by the author or clearly implied by their wording.
4. **A verbatim quote** and an honest note on whether a confidence level was stated.

Vague claims ("AGI soon"), second-hand paraphrases and non-public material are not included. Entries are never edited after the fact to look better; resolved items keep the original wording.

### Format

Within each category, entries are listed in reverse chronological order by the date the prediction was made (newest first). Resolved predictions are moved to [Resolved predictions](#resolved-predictions).

### Scoreboard

15 predictions tracked: **12 pending**, **1 hit**, **2 miss**, **0 partial**.

**Next deadlines**

| Resolves by | Person | Prediction | Confidence |
|---|---|---|---|
| Jan 31, 2027 | Dario Amodei | Within roughly 6-12 months of Jan 2026, models will do most, maybe all, of what software engineers do end to end. | none stated ('we might be') |
| May 31, 2027 | Cong Lu | An open-weight model (any size) matches OpenAI's GPT-6.2 Astra on Epoch AI's Capabilities Index by the end of May 2027. | ~60% |
| Dec 31, 2027 | Cong Lu | An open-weight model small enough to run on a 48 GB laptop matches GPT-6.2 Astra on Epoch AI's Capabilities Index by the end of 2027. | ~55% |
| Dec 31, 2027 | Leopold Aschenbrenner | By 2027, models will be able to do the work of an AI researcher or engineer ('AGI by 2027 is strikingly plausible'). | none stated ('strikingly plausible') |
| Dec 31, 2027 | Gary Marcus (bet with Miles Brundage) | By the end of 2027, AI systems will not be able to perform 8 of 10 listed AGI-flavored tasks. Marcus stakes $2,000 against Brundage's $20,000. | none stated (the 10:1 odds reflect Brundage's confidence, not Marcus's) |

### Categories

[Capability Density & Local Research](#capability-density--local-research)  
[Autonomous AI Research & Coding](#autonomous-ai-research--coding)  
[AGI / Transformative AI Timelines](#agi--transformative-ai-timelines)  
[World Models, Robotics & New Paradigms](#world-models-robotics--new-paradigms)  
[Resolved predictions](#resolved-predictions)  
[Methodology](#methodology)  
[How to contribute](#how-to-contribute)

### Capability Density & Local Research

*Open-weight catch-up, small-model capability and compute democratization.*

**An open-weight model (any size) matches OpenAI's GPT-6.2 Astra on Epoch AI's Capabilities Index by the end of May 2027.**  
Cong Lu, Recursive (founding team member; personal blog post, not company-official).  
*Made Nov 2026 · resolves by May 31, 2027 · stated confidence: ~60% · ⏳ Pending*  
> End of May 2027: an open-weight model matches GPT-6.2 Astra on that index (~60% chance).  
*Resolution:* HIT if, on or before 2027-05-31, Epoch AI's Capabilities Index lists an open-weight model scoring at or above GPT-6.2 Astra's score. MISS otherwise.  
*Status:* Not yet resolved; Lu expects an open model to match OpenAI's in spring 2027.  
[[Author's own blog post: Millennium Prize-Scale AI Research on a Laptop (Cong Lu, Nov 2026)](https://www.conglu.co.uk/blog/millennium-prize-laptop/)]

**An open-weight model small enough to run on a 48 GB laptop matches GPT-6.2 Astra on Epoch AI's Capabilities Index by the end of 2027.**  
Cong Lu, Recursive (founding team member; personal blog post, not company-official).  
*Made Nov 2026 · resolves by Dec 31, 2027 · stated confidence: ~55% · ⏳ Pending*  
> End of 2027: an open-weight model small enough to run on a 48 GB laptop matches it too (~55% chance).  
*Resolution:* HIT if, on or before 2027-12-31, Epoch AI's Capabilities Index lists an open-weight model that fits in 48 GB of memory (as released or quantized) and scores at or above GPT-6.2 Astra. MISS otherwise.  
*Status:* Not yet resolved. Lu's own appendix notes small open models (40B and under) lagged closed ones by 9-12 months in 2026, the widest gap he cites.  
[[Author's own blog post: Millennium Prize-Scale AI Research on a Laptop (Cong Lu, Nov 2026)](https://www.conglu.co.uk/blog/millennium-prize-laptop/)]

**A Millennium Prize-scale AI math search (equivalent to OpenAI's ~130B-token Navier-Stokes swarm) can run on a ~$2,300, 48 GB laptop in about one month by early 2032.**  
Cong Lu, Recursive (founding team member; personal blog post, not company-official).  
*Made Nov 2026 · resolves by Mar 31, 2032 · stated confidence: 80% CI: early 2030 to late 2035 (median early 2032) · ⏳ Pending*  
> A laptop, around early 2032. Picture a ~$2,300 Mac mini or M5 Pro laptop with 48 GB of memory ... left running for a month. My 80% range runs from early 2030 to late 2035.  
*Resolution:* HIT if, by the 2032-03-31 median date, a comparable search (~130B output tokens at frontier-swarm quality) is publicly demonstrated on a ~$2,300-class 48 GB laptop in about a month. The 80% window runs 2030-01-01 to 2035-12-31. Needs a judgment call on quality parity.  
*Status:* Long-horizon. Pooled from four models (compute density, METR time horizon, past milestones, Epoch price decline); Lu calls it very speculative.  
[[Author's own blog post: Millennium Prize-Scale AI Research on a Laptop (Cong Lu, Nov 2026)](https://www.conglu.co.uk/blog/millennium-prize-laptop/)]

### Autonomous AI Research & Coding

*AI-written code, software-engineering automation and automated AI researchers.*

**AI researchers get roughly a 10x productivity uplift within about two years of Sep 2026.**  
John Schulman, Thinking Machines Lab (chief scientist).  
*Made Sep 11, 2026 · resolves by Sep 11, 2028 · stated confidence: none stated (point estimate) · ⏳ Pending*  
> I would say two years. (answering Dwarkesh Patel on when AI researchers get ~10x uplift)  
*Resolution:* HIT if, by 2028-09-11, credible lab-reported or independent measurement shows about 10x uplift in AI-research productivity from AI tools. Schulman declined to give a single scalar for productivity overall, and the '10x' framing was restated by the host, so grading is interpretive.  
*Status:* OpenAI reported on 2026-09-06 that its models complete over a third of day-long research tasks unaided, but there is no 10x measurement yet.  
[[Podcast transcript (host's published transcript): AI researchers debate how close we are to recursive self-improvement (Dwarkesh Podcast, with Schulman, Millidge, O'Neill)](https://www.dwarkesh.com/p/john-beren-charlie)]

**Within roughly 6-12 months of Jan 2026, models will do most, maybe all, of what software engineers do end to end.**  
Dario Amodei, Anthropic (CEO).  
*Made Jan 2026 · resolves by Jan 31, 2027 · stated confidence: none stated ('we might be') · ⏳ Pending*  
> I think, I don't know, we might be six to 12 months away from when the model is doing most, maybe all of what SWEs do end to end.  
*Resolution:* HIT if, by 2027-01-31, a deployed model is credibly shown doing most of what a software engineer does end to end. 'Most' is vague, so grading is interpretive. Hedged ('might be').  
*Status:* Amodei says Anthropic engineers already let the model write the code and edit it.  
[[Event transcript (WEF, auto-generated): The day after AGI: Amodei and Hassabis at Davos 2026 (WEF Radio Davos transcript, speech-recognition generated)](https://www.weforum.org/podcasts/radio-davos/episodes/ai-agi-dario-amodei-demis-hassabis/)]

**OpenAI builds a fully automated AI researcher by March 2028.**  
Sam Altman (with Jakub Pachocki), OpenAI (CEO; chief scientist).  
*Made Oct 28, 2025 · resolves by Mar 31, 2028 · stated confidence: none stated ('may totally fail') · ⏳ Pending*  
> We are making strong progress toward creating an automated AI researcher by March of 2028. (OpenAI, 2026-09-06)  
*Resolution:* HIT if, by 2028-03-31, OpenAI credibly reports a system that autonomously delivers on larger research projects. Pachocki described the target as a 'system capable of autonomously delivering on larger research projects'. Self-reported.  
*Status:* OpenAI reaffirmed the date on 2026-09-06 ('strong progress'). The Oct 2025 TechCrunch report describes it as a fully automated 'legitimate AI researcher'.  
[[Company blog post: Research acceleration: The view inside OpenAI (OpenAI, Sep 6 2026) - restates the Oct 2025 goal](https://openai.com/index/research-acceleration-view-inside-openai/)] [[resolution source](https://openai.com/index/research-acceleration-view-inside-openai/)]

**By 2027, models will be able to do the work of an AI researcher or engineer ('AGI by 2027 is strikingly plausible').**  
Leopold Aschenbrenner, Independent (author of Situational Awareness, June 2024; investor).  
*Made Jun 2024 · resolves by Dec 31, 2027 · stated confidence: none stated ('strikingly plausible') · ⏳ Pending*  
> it is strikingly plausible that by 2027, models will be able to do the work of an AI researcher/engineer.  
*Resolution:* HIT if, by 2027-12-31, a model can fully do the job of an AI researcher or engineer (his definition: could fully automate his or his friends' jobs). Hedged ('strikingly plausible'), no probability. Source is the public June 2024 essay only.  
*Status:* No fully automated AI researcher is publicly shown yet. OpenAI targets March 2028 (AP-009).  
[[Public essay (situational-awareness.ai): Situational Awareness: I. From GPT-4 to AGI: Counting the OOMs (June 2024)](https://situational-awareness.ai/from-gpt-4-to-agi/)]

### AGI / Transformative AI Timelines

*Dated probability estimates and public bets on general capability.*

**50% chance of a system that exhibits all human cognitive capabilities by the end of the decade (Hassabis said in Jan 2026 he is on the same timeline). In May 2026 he put it at 2030 plus or minus a year.**  
Demis Hassabis, Google DeepMind (co-founder and CEO).  
*Made Jan 2026 · resolves by Dec 31, 2030 · stated confidence: 50% by end of decade (2030 plus or minus a year as of May 2026) · ⏳ Pending*  
> Yeah, look, I think I'm still on the same kind of timeline. (Davos, Jan 2026, replying to a question about his 50%-by-end-of-decade estimate)  
*Resolution:* HIT if, by 2030-12-31, a system shows all the cognitive capabilities humans have, including inventing new hypotheses and theories (his stated bar). His May 2026 window runs 2029-2031. Needs a judgment call.  
*Status:* In May 2026 he said progress is 'according to plan' and his confidence interval has narrowed. He names missing memory, long-term reasoning and planning.  
[[Event transcript (WEF, auto-generated): The day after AGI: Amodei and Hassabis at Davos 2026 (WEF Radio Davos transcript)](https://www.weforum.org/podcasts/radio-davos/episodes/ai-agi-dario-amodei-demis-hassabis/)] [[resolution source](https://www.youtube.com/watch?v=4tVCHeAv0D4)]

**By the end of 2027, AI systems will not be able to perform 8 of 10 listed AGI-flavored tasks. Marcus stakes $2,000 against Brundage's $20,000.**  
Gary Marcus (bet with Miles Brundage), Independent (author and cognitive scientist); counterparty is an independent AI policy researcher.  
*Made Dec 30, 2024 · resolves by Dec 31, 2027 · stated confidence: none stated (the 10:1 odds reflect Brundage's confidence, not Marcus's) · ⏳ Pending*  
> If there exist AI systems that can perform 8 of the 10 tasks below by the end of 2027, as determined by our panel of judges, Gary will donate $2,000 to a charity of Miles' choice; if AI can do fewer than 8, Miles will donate $20,000 to a charity of Gary's choice.  
*Resolution:* A mutually agreed judge panel decides after 2027-12-31 whether AI can perform 8 of 10 tasks (e.g. follow a new movie, reliably write bug-free code of more than 10,000 lines, convert 3 proofs to symbolic form). Marcus wins if fewer than 8. Feasibility at modest cost counts (the post cites ~$1M compute plus ~10 person-weeks per task).  
*Status:* Unresolved. The panel's ruling may come months after the deadline. A third-party tracker (naysayers.charliedeck.com) reports Marcus conceded in Sep 2026 that autoformalization and possibly reliable coding may now be within reach; not independently checked.  
[[Bet terms posted by both parties: Where will AI be at the end of 2027? A bet (Gary Marcus and Miles Brundage)](https://garymarcus.substack.com/p/where-will-ai-be-at-the-end-of-2027)]

**50% chance of AGI by 2028. AGI is defined as meeting human performance across the full breadth of cognitive tasks.**  
Shane Legg, Google DeepMind (co-founder and chief AGI scientist).  
*Made Oct 26, 2023 · resolves by Dec 31, 2028 · stated confidence: 50% · ⏳ Pending*  
> I think there's a 50% chance that we have AGI by 2028. Now, it's just a 50% chance.  
*Resolution:* HIT if, by 2028-12-31, an AI system matches human performance across a broad suite of cognitive tasks, and with real effort no human-level task can be found where it falls short (Legg's own test in the same interview). Needs a judgment call.  
*Status:* Same estimate he gave in 2011. Legg says he will not be surprised if it slips into 2029.  
[[Podcast transcript (host's published transcript): Shane Legg (DeepMind Founder) - 2028 AGI, superhuman alignment, new architectures (Dwarkesh Podcast)](https://www.dwarkesh.com/p/shane-legg)]

### World Models, Robotics & New Paradigms

*Architectural shifts beyond autoregressive LLMs, and embodied AI.*

**Robots can fully autonomously run a household by about 2030 (median estimate, 5 years from Sep 2025).**  
Sergey Levine, Physical Intelligence (co-founder).  
*Made Sep 12, 2025 · resolves by Sep 12, 2030 · stated confidence: ~50% (stated as median) · ⏳ Pending*  
> I think five is a good median.  
*Resolution:* HIT if, by 2030-09-12, a general-purpose robot is shown fully autonomously running a household (the host's framing; Levine's median, so a 50/50 call). Grading needs a judgment call on 'fully autonomous'.  
*Status:* Long-horizon. Physical Intelligence's pi0.5 handles simple cleaning tasks in unseen homes, but not at consumer-grade reliability.  
[[Podcast transcript (host's published transcript): Fully autonomous robots are much closer than you think - Sergey Levine (Dwarkesh Podcast)](https://www.dwarkesh.com/p/sergey-levine)]

**Within about five years of Jan 2025, autoregressive LLMs will no longer be the central component of AI systems, replaced by world-model architectures.**  
Yann LeCun, AMI Labs (co-founder; at Meta when he said this).  
*Made Jan 23, 2025 · resolves by Jan 23, 2030 · stated confidence: none stated ('probably three to five years') · ⏳ Pending*  
> I think within five years, nobody in their right mind would use them anymore, at least not as the central component of an AI system.  
*Resolution:* HIT if, by 2030-01-23, leading deployed AI systems are no longer built around autoregressive LLMs as their central component. Hyperbolic phrasing, so grading is interpretive.  
*Status:* LLMs still dominate as of Dec 2026. LeCun's AMI Labs raised ~$1B in Mar 2026 to pursue the world-model path.  
[[Press report quoting a public talk (not a transcript): Meta's Yann LeCun predicts 'new paradigm of AI architectures' within 5 years (TechCrunch, Davos 'Debating Technology' session)](https://techcrunch.com/2025/01/23/metas-yann-lecun-predicts-a-new-ai-architectures-paradigm-within-5-years-and-decade-of-robotics/)]

### Resolved predictions

Graded predictions, most recently due first. Grades are judgment calls; each carries a short note explaining the call so you can disagree with it.

**OpenAI has an automated AI research intern, running on hundreds of thousands of GPUs, by September 2026.**  
Sam Altman, OpenAI (CEO).  
*Made Oct 28, 2025 · resolves by Sep 30, 2026 · stated confidence: none stated ('may totally fail') · ✅ Hit*  
> We have set internal goals of having an automated AI research intern by September of 2026 running on hundreds of thousands of GPUs ... We may totally fail at this goal.  
*Resolution:* HIT if OpenAI credibly reports a system that carries out well-defined research tasks under human direction by 2026-09-30. Self-reported, so no independent verification.  
*Status:* OpenAI said on 2026-09-06 it had reached the goal, and Altman repeated it at DevDay on 2026-09-29. Self-reported and defined as a supervised system; OpenAI says humans still set research priorities.  
[[Official X post (page itself not fetched; text confirmed through OpenAI's blog and a repost): Sam Altman on X (OpenAI's own page links this post as the goal's announcement); quote text also confirmed via OpenAI's Sep 2026 post](https://x.com/sama/status/1983584366547829073)] [[resolution source](https://openai.com/index/research-acceleration-view-inside-openai/)]

**Reflection releases its first frontier open-weight language model in early 2026 (aimed at the Oct 2025 $2B raise).**  
Misha Laskin, Reflection AI (co-founder and CEO).  
*Made Oct 9, 2025 · resolves by Mar 31, 2026 · stated confidence: none stated (stated target) · ❌ Miss*  
> (TechCrunch's wording, from its interview with Laskin) the first of which the company is aiming to release early next year.  
*Resolution:* HIT if the first Reflection frontier model (weights) is publicly released by 2026-03-31 (the reading of 'early next year'). Still a MISS under a generous 2026-06-30 cutoff.  
*Status:* Beam was previewed on 2026-10-05 and its weights were released on 2026-10-16 under Apache 2.0, about 6.5 months after the target. Reflection says its next model is already in training.  
[[Press report of an interview (the target date is TechCrunch's wording, not a direct quote): Reflection AI raises $2B to be America's open frontier AI lab (TechCrunch)](https://techcrunch.com/2025/10/09/reflection-raises-2b-to-be-americas-open-frontier-ai-lab-challenging-deepseek/)] [[resolution source](https://reflection.ai/blog/beam-is-available)]

**AI will be writing 90% of code within three to six months of March 2025, and essentially all code within twelve months.**  
Dario Amodei, Anthropic (CEO).  
*Made Mar 10, 2025 · resolves by Sep 10, 2025 · stated confidence: none stated ('I think') · ❌ Miss*  
> I think we'll be there in three to six months - where AI is writing 90 percent of the code. And then in twelve months, we may be in a world where AI is writing essentially all of the code.  
*Resolution:* HIT if, by about 2025-09-10, credible industry-wide measures show AI producing roughly 90% of code written. Anthropic-only figures do not count.  
*Status:* Industry-wide figures were far lower in Sep 2025 (Microsoft ~20-30%, Google ~30% in Apr 2025). Anthropic later said Claude writes ~90% of code for most of its teams, but that is one company and disputed. Graders split between wrong and partly right.  
[[Event transcript (CFR): CEO Speaker Series with Dario Amodei of Anthropic (Council on Foreign Relations)](https://www.cfr.org/event/ceo-speaker-series-dario-amodei-anthropic)] [[resolution source](https://www.itpro.com/technology/artificial-intelligence/anthropic-ceo-dario-amodei-ai-generated-code)]

### Methodology

- **Sources:** primary only. Where a quote comes from a podcast or interview, the link goes to the recording or its transcript.
- **Dates:** `date made` is when the claim was published; `resolve by` is the author's date, or the end of the window they described. Month-only dates are shown as months.
- **Grading:** items are reviewed monthly after their deadline. A grade needs a linked public source wherever one exists; self-reported milestones are flagged as such.
- **Confidence:** only stated when the author gave one. Point estimates and "median" claims are noted as such.
- **Data:** everything is in [`data/predictions.json`](data/predictions.json); this README is generated from it by [`scripts/render_readme.py`](scripts/render_readme.py).

### How to contribute

Pull requests and issues are welcome. To add a prediction, append an object to `data/predictions.json` (copy an existing entry for the schema), then run:

```bash
python3 scripts/render_readme.py          # regenerate README.md
python3 scripts/render_readme.py --check  # validate schema and README freshness
```

Please include the exact quote, a link to the primary source, and a resolution condition. To propose a grade, open an issue with the evidence link.

### License

[MIT](LICENSE)
