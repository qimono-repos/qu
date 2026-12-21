# mit-prox-rd

**A working memex for one course: the R&D notebook behind Qimono's MIT xPRO quantum computing coursework (QCFx1, Week 3), kept as plain Markdown, CSV and code in git, and maintained by a human working with LLM agents.**

The repository holds everything produced while writing the Week 3 reflection *"The Tipping Point of Quantum Computing"*, based on The Economist's Technology Quarterly article *"Here, there and everywhere"* (2017). That includes the source article, the datasets and charts, an outreach contact list, every essay draft (v6 to v20), the forum replies to classmates, and a dated journal of decisions. Nothing is thrown away; every step is a commit.

---

## Why "memex"

In *As We May Think* (1945), Vannevar Bush imagined the **memex**: a personal device that stores a person's books, records and notes and links them into associative **trails**, so the path of thought can be followed again and shared. Bush's design never had an answer for the hard part: someone has to do the tedious cross-referencing and upkeep.

This repository is a small, real memex:

| Memex idea (Bush, 1945) | Where it lives here |
| --- | --- |
| Stored record of everything read | `assets/` (the Economist article as HTML, Markdown and plain text), `REFERENCES.md`, the source CSVs |
| The user's own additions and annotations | `essay/`, `forum/`, `journal*.md`, `contact-list/` |
| Associative trails | The draft chain `draft_version_six.md` → … → `draft_version_20.md`, each one an unmodified snapshot, plus commit messages that say what changed and why ("v19: voice-review feedback …; v12-v18 untouched") |
| Permanence | Git history. Drafts are never overwritten, and commit timestamps are the clock for the journals |
| Sharing a trail with someone else | Handoff sections in `journal.md` for other AI teammates, and forum replies that cite the exact draft sections they reuse |

## Why it follows Karpathy's LLM wiki pattern

In April 2026 Andrej Karpathy described a pattern ([LLM Wiki gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)) in which an LLM agent does the memex's missing job, the bookkeeping. It has three layers and three operations:

**Layers**

1. **Raw sources**: immutable. The agent reads them and never edits them.
2. **The wiki**: Markdown that the LLM writes and maintains, compiled from the sources.
3. **The schema**: a control file (`AGENTS.md` / `CLAUDE.md`) telling the agent how the wiki is structured and which workflows to follow.

These are supported by an **index** (the map the agent reads first) and a **log** (an append-only timeline of what was done).

**Operations**: *ingest* a new source into the wiki, *query* the wiki and file the useful answers back into it, and *lint* it for contradictions, stale facts and broken links.

How this repository maps onto the pattern:

| Karpathy layer / tool | In this repository |
| --- | --- |
| Raw sources (immutable) | `assets/Here_there_everywhere_Economist.*`, `assets/quantum_funding_updated.csv`, `essay/*.csv`, `REFERENCES.md`, `contact-list/contacts.json` (the curated source of truth for contacts) |
| Wiki (LLM-maintained, human-directed) | `essay/draft_version_*.md`, `forum/*.md`, the chart write-ups `essay/argentina-science-budget*.md`, and the generated contact exports |
| Schema | [`AGENTS.md`](AGENTS.md) (repo-wide rules for agents) and [`essay/editorial_direction_after_peer_feedback.md`](essay/editorial_direction_after_peer_feedback.md) (editorial rules for the essay) |
| Index | This README |
| Log | [`journal.md`](journal.md), [`journal-unahur.md`](journal-unahur.md) and the git log |
| Ingest | Example: a SpinQ price quote received by email on Oct 20, 2026 became essay v12 ("add SpinQ price …") |
| Query → file back | Live Q&A sessions became new drafts (v13 "from live Q&A refinement") and the forum replies reuse marked sections of draft 19 |
| Lint | Fact-check passes: v15 "verified post-2017 network events", the source text checked against the PDF (99.2% word match), and the corrected drafts (`*_corrected.md`, `*_correction.md`) |

One difference from the gist: here the "wiki" is a sequence of versioned drafts rather than a web of topic pages. The trail of drafts is the knowledge, so the rule is **add a new file, never rewrite an old one**.

---

## What's inside

```
.
├── README.md                     # this index
├── AGENTS.md                     # schema: rules for AI agents working here
├── journal.md                    # log: course work, priorities, AI-team handoffs
├── journal-unahur.md             # log: plan for the UNAHUR (Hurlingham) interview
├── draft-email-unahur.md         # interview request email
├── REFERENCES.md                 # sources for the quantum funding dataset and chart
├── assets/                       # raw sources: Economist article, funding CSV, charts, world SVG
├── essay/                        # the essay drafts (v6–v20), editorial direction, Argentina budget charts
├── forum/                        # replies to classmates (feedback 1–3 of 3), ready to paste
├── contact-list/                 # outreach contacts: contacts.json → .vcf + .csv
├── src/qc_funding_chart/         # Python package: quantum-funding geographic bubble chart
├── src/contact_list/             # Python package: builds the contact exports
├── notebooks/                    # Colab notebooks for the smooth-world chart (v1–v3)
├── *.ipynb                       # earlier Colab / matplotlib chart notebooks
└── pyproject.toml                # uv project (matplotlib, pandas)
```

### The essay

*The Tipping Point of Quantum Computing* answers the four Week 3 prompts: quantum networks and geopolitics, the four reasons "the time for investment is now", Gil's quote on quantum software, and "engineers will have to learn to speak quantum". It is anchored in the Economist text and written from an Argentine point of view. That point of view brings in UNAHUR's SpinQ machine, the first quantum computer in Argentina's public university system; CNEA's fluxonium work; and the contrast with Argentina's falling science budget (charted in `essay/argentina-science-budget*.svg`). It also has a practical post-quantum thread: ML-DSA (FIPS 204) package signing in [Proxora](https://github.com/qimono-repos/proxora), Ubuntu 26.10, and Algorand's Falcon state proofs.

The latest draft is [`essay/draft_version_20.md`](essay/draft_version_20.md) (the same text as v19, with inline links for the forum editor).

### The quantum funding chart

This is a geographic bubble chart of public quantum funding by country and region (2026 update), drawn from `assets/quantum_funding_updated.csv`. The sources are in `REFERENCES.md`.

```bash
uv sync
uv run qc-funding-chart                       # writes assets/quantum_funding_2026_geographic_bubble_chart.png
uv run qc-funding-chart --data assets/quantum_funding_updated.csv --output assets/my-chart.png
```

### The contact list

These are public institutional contacts for quantum outreach in Argentina and abroad. Edit `contact-list/contacts.json`, then run `uv run qimono-contacts` to regenerate the vCard and CSV exports. The data quality rules are in [`contact-list/README.md`](contact-list/README.md).

---

## Working with an agent

Point your agent at [`AGENTS.md`](AGENTS.md) first. It explains which files are sources and which are compiled output, how drafts are versioned, the privacy rules for this public repository, and how to ingest, query and lint the material.

*Qimono · MIT xPRO QCFx1 · 2026*
