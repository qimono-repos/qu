# AGENTS.md: Kad-VANTEJO

Kad-VANTEJO is a group monorepo of Qimono (TM). The quantum lab of Qimono (TM): learning quantum computing in public, experiments, and quantum-ready tools.

| Folder | Member | What it is |
|---|---|---|
| `qu/` | QU | learning in public: course logs, circuits, the newsletter The Quantum Chapter |
| `proxora/` | PROXORA | next-value predictor: classical and quantum regression side by side, with an MCP server |
| `torcxo/` | TORCXO | machine-learning engine for the quantum era, on PyTorch and AMD Radeon |
| `elstaru/` | ELSTARU | quantum-learning app for foldable phones |
| `mit-x-pro-wiki/` | mit-x-pro-wiki | the LLM wiki of the MIT xPRO course 2 |
| `mit-prox-rd/` | mit-prox-rd | MIT xPRO research notes, essays and charts |
| `qu-katao/` | qu-katao | Q# katas from Microsoft Learn |
| `ai-quantum/` | ai-quantum | quantum machine learning sandbox (uv, Python) |

Each member folder has its own `AGENTS.md` for local rules (how to build, test
and run it). Read the root file first, then the member's.

## Qimono (TM) rules

This repository follows [FUNDAMENTO](https://github.com/qimono-repos/fundamento),
the policies of Qimono (TM). Read its `AGENTS.md` first.
If the human says "TS" or "troubleshooting", follow policy P10 at once.
Project knowledge: [wiki/index.md](wiki/index.md).
Work is tracked in Linear, team QIM, initiative Kad-VANTEJO (policy P13).

## Rules for this monorepo

1. **Work inside one member folder** unless the task is about the group.
2. **CI:** GitHub only runs workflows in the root `.github/workflows/`. A
   member's own `.github/` folder is inert; move a workflow to the root, with a
   `paths:` filter, before relying on it.
3. **No submodules, no subtrees.** A new member arrives with its history merged
   into a folder (`git filter-repo --to-subdirectory-filter`).
4. **Wiki:** group knowledge goes in the root `wiki/`; member knowledge goes in
   the member's `wiki/`.
