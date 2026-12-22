---
title: "Reflect & Review Draft 004 — The way back home"
type: analysis
status: working-draft
created: 2026-11-28
previous: "[[analyses/reflect-rev-draft-003]]"
---

# Reflect & Review Draft 004 — The way back home

## Questions 1 and 2 (combined, ~300 words)

![Trapped-ion technology evolution](plot-waterfall/waterfall.svg)

*Four distinct experimental milestones, 2017–2026; the present is in the foreground. Physical qubit counts are experimental; the remaining five axes are illustrative hypotheses, including news press visibility, not measured mention counts. See [[analyses/plot-waterfall/README]] and [[analyses/trapped-ion-technology-evolution]].*

Do I think Zhang et al. had the largest influence of the three papers? **Yes, in my assessment, five of the six dimensions of the waterfall support my choice.**

**Qubit count:** Zhang demonstrated many-body quantum simulation with 53 trapped ions in November 2017, compared with three superconducting qubits in O'Malley's 2016 phase-estimation experiment and six in Kandala's September 2017 molecular simulations. Zhang was already operating at a remarkable experimental scale.

**Academia and R&D (30% → 80%):** subsequent trapped-ion experiments extended this research direction into optimization (2020), entanglement characterization (2023), and digital quantum magnetism (2026), using 40, 51 and 56 qubits respectively. Progress meant increasingly sophisticated experiments rather than simply more qubits.

**Industry (10% → 40%):** the potential applications now extend toward materials and molecular simulation. For fertilizer research, more capable quantum hardware could eventually help investigate nitrogen fixation and alternative ammonia catalysts.

**Corporate adoption (15% → 75%) and financial relevance (10% → 40%):** IonQ and Quantinuum demonstrate the commercial maturation of trapped-ion technology, while ZuriQ's $25.5 million seed round in 2026 demonstrates investor interest in improving its scalability.

**News press (15% → 12%) deserves an honorable mention.** IBM's 50-qubit prototype announcement preceded Zhang's publication by nineteen days, and Zhang shared coverage with Harvard/MIT's 51-atom experiment. Corporate superconducting research encouraged expectations of commercialization; university atomic-qubit research emphasized scientific discovery.

O'Malley and Kandala provided more direct molecular-chemistry demonstrations. Nevertheless, Zhang's experimental scale and the subsequent evolution of trapped-ion technology make it my strongest investment choice.

The waterfall represents my assessment of that technological trajectory, rather than a measured ranking of the three papers. **Zhang's research direction aged better scientifically, industrially and commercially than it did in the news press.**

## Question 3 (~300 words)

Yes, I would invest in my chosen paper’s project, but as a staged, benchmark-driven investment rather than as a blind bet on hardware hype. In fact, our recent work already reflects that decision. Through Qimono, we prepared a $275,000 six-month pre-seed proposal, opened a Y Combinator application, and launched outreach to nine prospective clients across agriculture, fintech, and logistics. The most relevant near-term target is the fertilizer sector, beginning with Profertil, because nitrogen fixation connects quantum simulation with food production, one of the most important industries on Earth.

The reason to invest is not that Zhang et al. already solved an industrial chemistry problem. The reason is that the paper demonstrated a trapped-ion hardware direction with strong long-term relevance for simulation. That is exactly the category of work I would fund if the goal were to enable future molecular simulation, catalyst discovery, and better models for nitrogen-related chemistry. Our investment thesis therefore has two tracks. First, on the capital side, we seek seed funding for software development, scientific benchmarking, and industrial validation. Second, on the commercial side, we seek consultancy and pilot opportunities where companies can evaluate quantum advantage, optimization opportunities, and quantum-readiness strategy.

At the same time, I would not invest naively. Recent classical work on FeMoco shows that methods such as DMRG and coupled cluster remain formidable competitors. That does not weaken the case for investment; it strengthens the need for rigor. The correct strategy is to compare classical and quantum approaches on the same chemistry targets, with transparent metrics for accuracy, cost, and scalability. For that reason, my answer is yes: I would invest in Zhang et al.’s project, because it is scientifically durable, strategically aligned with simulation, and already strong enough to anchor both an investor pitch and a realistic industry campaign.

## Supporting research and presentation

- [[analyses/reflect-rev-draft-002]] — historical comparison and news press evidence; comparative press claims remain qualitative.
- [[analyses/reflect-rev-draft-003]] — investment, humanitarian motivation, chemistry, funding, founder speech and campaigns.
- [[papers/zhang-2017-53-ion-dynamical-phase-transition]]
- [[papers/omalley-2016-h2-molecular-energies]] — [original publication](https://doi.org/10.1103/PhysRevX.6.031007), phase-estimation circuit uses three qubits.
- [[papers/kandala-2017-hardware-efficient-vqe]] — six-qubit molecular simulations.
- Contemporary press: [Science News, IBM prototype, November 10](https://www.sciencenews.org/article/quantum-computing-steps-forward-50-qubit-prototype); [UMD, shared coverage, November 29](https://cmns.umd.edu/news-events/news/quantum-simulators-wield-control-over-more-50-qubits-setting-new-record).
- [[papers/reiher-2017-nitrogenase-quantum-reaction-mechanisms]]
- [[papers/zhai-2026-femoco-classical-chemical-accuracy]]
- [[concepts/dmrg]]
- [[sources/food-security-humanitarian-motivation]]
- [[analyses/qimono-venture-pilot]]
- [[analyses/qimono-assessment-slides]]
- [PROXORA Vega kiosk source](https://github.com/qimono-repos/proxora/tree/trunk/frontend/vega/demo-kiosk)

The proposed presentation is named `vega-kiosk-demo-001.pptx` and was delivered separately in chat; the binary is not included in this commit.

This is an expanded working draft, not the final journal submission. The original assignment calls for 150–300 words total; see [[sources/week-4-08-reflect-and-review]].
