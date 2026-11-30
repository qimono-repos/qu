---
title: "Reflect & Review — peer reply drafts (Review part)"
type: analysis
status: draft
created: 2026-11-30
related: "[[analyses/reflect-rev-draft-006]] · [[sources/week-4-08-reflect-and-review]]"
---

# Reflect & Review — peer reply drafts

Review part: reply to at least two fellow learners, preferably posts with no responses yet. Learner names are deliberately left out of this public repo. Both target posts had no responses when drafted (2026-11-30).

## Reply A — to a post comparing all three papers

*Post in short: all three papers show progress; sources lean academic with few business results; the first paper's push to more qubits measured together at about 99% accuracy is the most fundamental, while VQE-style methods may be "a patch".*

Great overview, and I agree with your ranking: the first paper is the one I picked too. One detail that helped me read it: the 99% figure in Zhang et al. is the single-shot readout of each ion, not the accuracy of the computation. That readout is what let them measure correlations across all 53 ions at once, which is why the result was hard to reproduce on a classical computer.

On the business side, I found the same thing you did in the papers themselves, but it shows up when you follow the line forward. Monroe, one of the authors, co-founded IonQ, and in 2026 Quantinuum's 98-qubit trapped-ion machine was published in Nature with all-to-all connectivity. I charted that path here: https://qimono-qc-wiki.grok.me/

I'd push back a little on "patch" though. VQE is hybrid by design, and IBM's 2026 roadmap is still quantum plus classical. Maybe it's less a patch and more how useful work gets done before fault tolerance?

## Reply B — to a post on Kandala et al. (2017)

*Post in short: IBM's hardware-efficient VQE on up to six qubits (H₂, LiH, BeH₂) is a practical milestone; would fund it for pharma, chemistry and materials, but with a gradual strategy because of decoherence, accuracy and scale.*

Nice choice, and I like that you'd invest gradually. I went with Zhang et al. instead, so it's interesting to see the chemistry side argued well.

Your gradual strategy has even more support in 2026 than when the paper came out. The classical baseline keeps moving: Zhai et al. reached chemical accuracy on a model of FeMoco, the nitrogenase cluster that quantum chemistry papers often use as a benchmark, using classical DMRG and coupled cluster. And this year a neural-network wavefunction beat state-of-the-art DMRG on the same cluster with less compute. So a staged investment that benchmarks quantum against the best classical and AI methods at each step looks like exactly the right call.

One question for you: the hardware-efficient ansatz trades chemical intuition for shorter circuits. Do you think that trade still pays off as hardware improves, or would you fund chemistry-inspired circuits once error rates drop?

## Status

Not yet posted. After posting, mark the Review part done in [[sources/week-4-08-reflect-and-review]] and complete the Todoist task "Complete MIT Week 3 peer assessments".
