---
title: "Reflect & Review Forum Post 001 — Share part"
type: analysis
status: forum-candidate
created: 2026-11-28
journal: "[[analyses/reflect-rev-draft-006]]"
---

# Reflect & Review Forum Post 001

Forum version of [[analyses/reflect-rev-draft-006]]. No word limit; informal; professional experience and an open invitation to collaborate are in scope (the activity page calls the forum "an ideal time to share professional experiences and resources"). Upload the waterfall as PNG on edX (rendered from [plot-waterfall/waterfall.svg](plot-waterfall/waterfall.svg)). Bullets instead of tables, since edX forum markdown may not render tables.

---

**Title:** Zhang et al. 2017: lost the press cycle, won the decade (and why I'd point it at fertilizer)

Hi everyone! I chose the 53-ion paper. Here's the short version of my journal entry, plus the bits that didn't fit in 300 words.

**1. One chart, nine years**

*(waterfall image)*

Live, animated version: https://qimono-qc-wiki.grok.me/

Four trapped-ion experiments, back to front: Zhang 2017 (53 ions), Pagano 2020 (40), Joshi 2023 (51) and Haghshenas 2026 (56). The qubit counts are real. The other five profiles are my own illustrative scores, not measurements.

My favourite detail is the summary line on the live page: **Qubits +3**. Nine years of trapped-ion progress added three qubits. Everything else changed: from analog quench dynamics to variational optimization, then large-scale entanglement characterization, and in 2026 gate-based digital quantum magnetism on a commercial machine. Progress meant more sophisticated experiments, not more qubits.

**2. The press story (prompt 2)**

- **10 Nov 2017:** IBM announces a 50-qubit prototype and a 20-qubit cloud system. AP and Bloomberg frame it as IBM vs Google.
- **29 Nov 2017:** Zhang publishes, sharing the Nature issue (and most headlines) with Lukin's 51-atom Rydberg simulator from Harvard/MIT.
- Physics World quoted a researcher calling both simulators "textbook examples of not being quantum computers."

Corporate superconducting work got a product story; university atomic work got a physics story. The twist is that UMD's own press release introduced Chris Monroe as co-founder of the startup IonQ and pitched the simulator as part of a blueprint for a general-purpose quantum computer. Nine years later IonQ trades on the NYSE and Quantinuum, also trapped ions, went public in 2026.

The press measured who announced; the market rewarded what scaled.

**3. Then vs now**

- **Chemistry:** in 2016–17, H₂ (O'Malley, Google) and up to BeH₂ on six qubits (Kandala, IBM). In 2026, IBM talks about protein–ligand "quantum-centric" simulations with Cleveland Clinic and RIKEN.
- **Trapped ions:** a 53-ion analog simulator then; Quantinuum's 98-qubit, all-to-all Helios in Nature now.
- **Unchanged:** the hybrid loop. VQE in 2017 was quantum state preparation plus classical optimization; IBM's 2026 "quantum-centric supercomputing" is still QPU plus HPC.

What changed is the size of the promise. An investor's job is to discount the promises and price the results.

**4. Would I invest? (prompt 3)**

Yes. Professor Chuang's lecture on nitrogen fixation changed my career direction. Ammonia sustains modern agriculture and uses about 2% of global final energy (IEA), while the enzyme nitrogenase does the same chemistry under mild conditions. Its FeMoco cofactor is hard to model because many coupled metal spins interact. That's correlated many-body physics, the same family Zhang's simulator explored. It's a conceptual bridge, not a lineage: the 2017 Ising experiment never touched chemistry.

The honest catch: Zhai et al. (2026) got a FeMoco model close to chemical accuracy with classical DMRG and coupled cluster. So I'd invest in stages: classical baseline first, then classical and quantum methods side by side on the same reduced model, with accuracy, cost and hardware requirements reported, and scale-up only on evidence. A negative result still has value if it stops a company buying hype.

**5. From the professional side**

That's what I'm building with Qimono (qimono.vip): vendor-neutral benchmarking that helps industrial R&D teams find out whether and where quantum computing could give them an advantage.

Fertilizer is a real market. In October 2026, Profertil, the Bahía Blanca ammonia and urea producer, announced a planned expansion estimated at US$1.7 billion, with a final decision expected in 2027. I've completed their supplier registration and proposed an exploratory conversation with their technology team. It's a prospect, not a client.

The plan is a six-month program in twelve two-week sprints, with process quality (ISO 9001, which I've applied at a previous company) and information security (ISO/IEC 27001, which I've started working on) built into every sprint rather than bolted on at the end.

**6. Want to team up?**

If you bring computational chemistry, ISO 27001 or security, or agri-industry experience and this sounds interesting, reply here or find Qimono (TM) on LinkedIn. Happy to compare notes even if you chose O'Malley or Kandala.

**A question back to you:** if you picked one of the chemistry papers, does VQE's influence (it's everywhere now) beat the trapped-ion lineage? I go back and forth on it.

**Sources:** [Zhang et al., Nature 2017](https://doi.org/10.1038/nature24654) · [IBM 50-qubit prototype, Science News](https://www.sciencenews.org/article/quantum-computing-steps-forward-50-qubit-prototype) · [Physics World on both simulators](https://physicsworld.com/a/quantum-simulators-shed-new-light-on-magnetic-phase-transitions/) · [UMD release](https://cmns.umd.edu/news-events/news/quantum-simulators-wield-control-over-more-50-qubits-setting-new-record) · [Haghshenas et al., Nature 2026](https://doi.org/10.1038/s41586-026-10445-3) · [Helios, Nature 2026](https://doi.org/10.1038/s41586-026-10676-4) · [Zhai et al. FeMoco](https://arxiv.org/abs/2601.04621) · [IEA ammonia roadmap](https://www.iea.org/reports/ammonia-technology-roadmap) · [Profertil announcement](https://www.profertil.com.ar/index.php/noticias-recientes/profertil-da-un-nuevo-paso-hacia-la-expansion-de-su-capacidad-productiva)

---

## Notes for Albert

- **Tagging the ISO 27001 learner:** if they post, reply under their post with a pointer to section 6 rather than adding their name here; this repo is public.
- **Before posting:** the forum post must come after the journal submission (activity rule). Upload the PNG; the live link carries the animation.
