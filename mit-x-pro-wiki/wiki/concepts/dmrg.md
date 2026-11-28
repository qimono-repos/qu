---
title: Density matrix renormalization group (DMRG)
type: concept
aliases: [DMRG, density matrix renormalization group, UDMRG]
---
# Density matrix renormalization group (DMRG)

DMRG is a classical numerical method for approximating correlated quantum many-body states by retaining the most significant degrees of freedom. Introduced by Steven White in 1992, it is now commonly formulated as a variational optimization of a matrix product state (MPS).

## Intuition and mathematics

For a bipartition into a block A and environment B, the reduced density matrix is

$$\rho_A=\operatorname{Tr}_B(|\psi\rangle\langle\psi|).$$

Retain the eigenvectors corresponding to the largest $m$ eigenvalues $\lambda_i$ of $\rho_A$. The discarded weight is $\epsilon=1-\sum_{i=1}^{m}\lambda_i$. In modern MPS DMRG, sweeps optimize local tensors to minimize $\langle\psi|H|\psi\rangle/\langle\psi|\psi\rangle$ for a chosen bond dimension. Increasing the bond dimension generally increases computational cost and expressive capacity. The discarded weight is not itself an energy error bound.

## Why it matters to Qimono

Chuang introduces DMRG as a quantum-inspired classical simulation method in the course. Zhai et al. (2026) use unrestricted DMRG (UDMRG) with extrapolation alongside coupled cluster to benchmark a FeMoco resting-state model. See the linked analysis for resource cost and uncertainty. This is a classical competitor to future quantum chemistry, not evidence that every catalytic reaction is classically solved. Compare identical models, accuracy, runtime and cost with VQE or future fault-tolerant phase estimation.

## Connections

- [[concepts/quantum-simulation]] — course context, classical approximations.
- [[concepts/quantum-chemistry]] — electronic structure and nitrogen fixation.
- [[papers/zhai-2026-femoco-classical-chemical-accuracy]] — contemporary application.
- [[analyses/femoco-classical-benchmark-2026]] — numerical benchmark.
- [[concepts/vqe]] — alternative variational method.
- [[concepts/trotterization]] — relation to time-dependent DMRG.
- [[analyses/reflect-rev-draft-003]] — investment and benchmarking thesis.

## Sources

- [Course-recommended DMRG for Dummies source record](../../mit-raw/external/dmrg-for-dummies.md), De Chiara et al., [arXiv](https://arxiv.org/abs/cond-mat/0603842).
- [MIT introduction to quantum simulation](../sources/week-4-00-introduction-quantum-simulation.md).
- [Zhai et al.](https://arxiv.org/abs/2601.04621v2).
