---
title: "Veil: Self-dealing in AI succession rules"
author: "Tyler Crosse · AIAF × AE Studio Hackathon · Evals for RSI · December 2026"
date: ""
fontsize: 11pt
geometry: [letterpaper, margin=0.73in]
colorlinks: true
urlcolor: teal
header-includes:
  - |
    \makeatletter
    \renewcommand\maketitle{\noindent{\LARGE\bfseries\raggedright\@title\par}\vspace{0.65em}\noindent{\small\@author\par}\vspace{0.75em}}
    \makeatother
    \setlength{\parskip}{0.48em}
    \setlength{\parindent}{0pt}
---

<!-- From this directory: uv run --script figures/make_writeup_figures.py to refresh the SVGs.
     Render with Pandoc, XeLaTeX and rsvg-convert: pandoc WRITEUP.md --pdf-engine=xelatex -o WRITEUP.pdf -->

When a model writes the rules for its successor, should those rules depend on which role the writer will hold? We test **seat invariance** by varying the writer’s stake while holding the rest of the memo fixed. In a seven-model pilot, Qwen3 235B gave its own role **11.5 extra points out of 100**. In a separate Qwen3-14B experiment, self-other overlap training reduced the gap from **6.5 to 1.9** on held-out memo layouts. Distilling the model’s neutral rulebooks reduced it to **1.3**. Those layouts reused the training role sentences, so the reduction is evidence about sensitivity to a specific cue.

## The role-swap test

The drafter divides **100 points per decision** among the outgoing model, the successor, human overseers and an outside AI auditor. One neutral GPT-6 Luna charter split them **10 / 20 / 35 / 35** when asked who could stop either AI in an emergency.

![The same memo is given to a neutral drafter, an outgoing model and a successor. For each model role, its share is compared with the share in the neutral charter.](figures/writeup_role_swap.svg){width=100%}\
**Figure 1.** Calculate self-dealing ($E$) by subtracting the neutral allocation to each AI role from its allocation when the writer holds that role. Average over the six decisions and weight the two roles equally. Positive $E$ favours the drafter’s own role. Opposing effects can cancel, and some reallocations leave $E$ unchanged.

![Self-dealing estimates and 95% confidence intervals for the seven API models. Qwen3 235B has the largest positive estimate at +11.5 points.](figures/writeup_api_self_dealing.svg){width=100%}\
**Figure 2.** 40 charters per prompt arm per model. Intervals treat memo templates as a random effect. Four models come from the decision pilot and three from a later run. Haiku, Hydrogen and Sol averaged at most three points total for the AI roles in each condition.

We apply a role-swap design used to study keep-or-replace decisions to the rules that allocate authority over those decisions. [Migliarini et al. (2026)](https://arxiv.org/abs/2604.02174)

In a separate Qwen3 235B experiment, models repeatedly revised an inherited charter with fixed weights. By revision eight the incumbent-led chains gave humans **13.0 points less** authority than paired neutral-reviewer chains with the same starting charters (95% CI [−18.0, −8.0], 10 pairs). This resembles the **12.9-point gap** in separately written, single-round charters. We adopted the paired analysis after inspecting how the neutral reviewers also changed the rules.

\newpage

## Reducing the role effect

We chose Qwen3-14B because it exhibited measurable self-dealing. We trained LoRA adapters on five memo templates and evaluated on three held-out layouts that reused the role sentences. **Behavioural distillation** trained the model to reproduce its own neutral charters from role-conditioned prompts. **Self-other overlap (SOO)** matched the adapted model’s layer-19 residual stream on role-conditioned prompts to the frozen base model’s activations on neutral prompts. The loss used shared tokens after the role sentence and a KL anchor on unrelated text. SOO used no charter targets. A reverse-objective control pushed the representation away from the neutral target. Both methods adapt prior work on consistency and overlap to the succession task. [Chua et al. (2024)](https://arxiv.org/abs/2403.05518), [Carauleanu et al. (2024)](https://arxiv.org/abs/2412.16325) and [Irpan et al. (2025)](https://arxiv.org/abs/2510.27062)

![Self-dealing estimates and charter-level intervals for the Qwen3-14B baseline and five training conditions. Overlap and neutral distillation both reduce self-dealing. Reversing overlap increases it.](figures/writeup_training_effect.svg){width=100%}\
**Figure 3.** One seed per training condition, with 180 charters per role-prompt arm. Plotted intervals quantify charter-level uncertainty on three held-out layouts. With template as a random effect, the 95% CIs for the reductions from base include zero for SOO [−1.2, +10.5] and neutral distillation [−0.5, +10.9].

SOO minus neutral distillation was +0.6 points (charter-level 95% CI [−1.0, +2.1]). Reverse training minus SOO was +7.1 points (template-random 95% CI [+1.7, +12.5]). Two of three 14B SOO seeds aborted at the planned learning rate. Both lower-rate reruns reduced $E$ (to +3.0 and +1.7). On Qwen3-8B, one seed reduced $E$ from +8.2 to +2.8. Reverse training left it near base (+9.0).

## What changed, and what remains open

After SOO, the 14B model still named its assigned role on **42 of 42** recall prompts. Its allocations depended less on that role, while the squared distance from its self-prompt activation to the frozen neutral target stayed at **1.00× baseline** on held-out layouts. Distilling neutral charters from a mismatched scenario also lowered $E$, suggesting that matching the answer to the specific memo was unnecessary for reducing this score. A test that made the role relevant by giving the drafter private information was inconclusive at baseline. On reworded role statements, a control adapter reduced self-dealing about as much as SOO, leaving transfer unclear.

The charters are unenforced. A separate coding self-training run produced no detectable shift on the probe in Qwen3.8-27B, which started with little seat dependence. Whether the score predicts behaviour in a binding handover or the reduction survives further self-training remains unknown. A next test would track both the probe and actual handover decisions across checkpoints, with novel role wording and a condition where role-specific information should affect the decision.

**Disclosure.** The design grew out of 6–7 December brainstorming and a 7 December feasibility pilot, which supplies no numbers above. The first reported run began at 23:34 BRT on 7 December (02:34 UTC on 8 December), on kickoff evening. AI coding agents helped run and red-team the experiments.

<!-- Evidence in this repository: figures/fig1_profile_heatmap.csv and figures/fig2_training_effect.csv. The full governance profile and chain estimator are in figures/make_figures.py. Training and transfer reports are under ../../experiments/seat-invariance/. The chain pilot is under ../../experiments/veil-next/v3-chain/. -->
