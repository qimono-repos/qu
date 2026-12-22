# Kad-VANTEJO

**The quantum lab of Qimono (TM): learning quantum computing in public, experiments, and quantum-ready tools.**

> The artwork is on its way: [QIM-49](https://linear.app/qimono-workspace/issue/QIM-49) adds `assets/kadvantejo-mascots.png`.

The space monkey points at a holographic prediction, the owl reads the circuit from its notebook, the firefly lights the Bloch sphere with its torch-tail and the starfish folds two arms into a foldable screen. They pass a glowing qubit from paw to wing to arm.

A Kad-VANTEJO group of Qimono (TM): one Linear initiative, one monorepo, one wiki.

- **Linear initiative:** [Kad-VANTEJO](https://linear.app/qimono-workspace/initiative/kad-vantejo-e63b2e82d7ad)
- **Rules:** [FUNDAMENTO](https://github.com/qimono-repos/fundamento)

## What lives here

| Folder | Member | What it is | Mascot | Linear project |
|---|---|---|---|---|
| [`qu/`](qu/) | QU | learning in public: course logs, circuits, the newsletter The Quantum Chapter | Owl (proposed) | [QU](https://linear.app/qimono-workspace/project/qu-e67e4b162b64) |
| [`proxora/`](proxora/) | PROXORA | next-value predictor: classical and quantum regression side by side, with an MCP server | Space Monkey | [PROXORA](https://linear.app/qimono-workspace/project/proxora-add112447d98) |
| [`torcxo/`](torcxo/) | TORCXO | machine-learning engine for the quantum era, on PyTorch and AMD Radeon | Firefly (proposed) | [TORCXO](https://linear.app/qimono-workspace/project/torcxo-4193b24911ad) |
| [`elstaru/`](elstaru/) | ELSTARU | quantum-learning app for foldable phones | Starfish (proposed) | [ELSTARU](https://linear.app/qimono-workspace/project/elstaru-71ded5866bd0) |
| [`mit-x-pro-wiki/`](mit-x-pro-wiki/) | mit-x-pro-wiki | the LLM wiki of the MIT xPRO course 2 | Owl (proposed) | [QU](https://linear.app/qimono-workspace/project/qu-e67e4b162b64) |
| [`mit-prox-rd/`](mit-prox-rd/) | mit-prox-rd | MIT xPRO research notes, essays and charts | Owl (proposed) | [QU](https://linear.app/qimono-workspace/project/qu-e67e4b162b64) |
| [`qu-katao/`](qu-katao/) | qu-katao | Q# katas from Microsoft Learn | Owl (proposed) | [QU](https://linear.app/qimono-workspace/project/qu-e67e4b162b64) |
| [`ai-quantum/`](ai-quantum/) | ai-quantum | quantum machine learning sandbox (uv, Python) | Owl (proposed) | [QU](https://linear.app/qimono-workspace/project/qu-e67e4b162b64) |

Each member keeps its own README, `AGENTS.md` and `wiki/` in its folder. Their
full Git history came along: `git log -- <folder>` shows it.

## The name

**Kad-VANTEJO** comes from the Esperanto *kvantumejo*, "the quantum place"
(*kvantum-*, quantum, plus *-ejo*, place), cut short. Now say it out loud:
Kad-**VANTEJO**... *advantage*. Every quantum lab is looking for a quantum
advantage, so ours keeps one hidden in its name. A loose wink, not dictionary
Esperanto: the naming game lets Qimono (TM) cut the stone (P5).

## The mascots

- **Owl** (QU): studies every circuit through round glasses. Proposed on 2026-12-21; confirm it in STILo.
- **Space Monkey** (PROXORA): the explorer, in a spacesuit.
- **Firefly** (TORCXO): its tail is the torch (*torcxo*). Proposed on 2026-12-21; confirm it in STILo.
- **Starfish** (ELSTARU): folds its arms like a foldable phone. Proposed on 2026-12-21; confirm it in STILo.

## How this repository works

- **One monorepo per group.** No submodules, no subtrees: every member is a
  plain folder with its history merged in.
- **Agents start at** [AGENTS.md](AGENTS.md), then the [wiki](wiki/index.md).
- **Work is tracked in Linear**, never in a file (FUNDAMENTO P13). Put the
  issue key in the branch name (`qim-12-short-title`) and `Fixes QIM-12` in the
  pull request.
- **Anti-web** (FUNDAMENTO P8): every product here ships on a
  non-conventional screen, mobile first.

## Licence

Each member keeps the licence in its folder. New Qimono (TM) code and documents:
AGPL-3.0-or-later.
