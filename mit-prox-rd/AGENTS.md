# AGENTS.md

Instructions for AI agents (Claude Code, Codex, ChatGPT, Grok, Gemini, …) working in this repository. Read this file before you change anything. `README.md` is the index; this file is the schema.

## 1. What this repository is

This is the R&D notebook for Qimono's work in the MIT xPRO quantum computing course (QCFx1, Week 3). It is organized as a **memex** following **Andrej Karpathy's LLM wiki pattern**:

- **Raw sources** are immutable. You read them; you never edit them.
- **Compiled material** (essay drafts, forum replies, chart write-ups, contact exports) is written by agents under the owner's direction.
- **The schema** is this file plus `essay/editorial_direction_after_peer_feedback.md`.
- **The index** is `README.md`. **The log** is `journal.md`, `journal-unahur.md` and the git history.

The owner is Albert (Qimono's founder). In the essay, "I" can be read as Qimono.

## 2. Layout and the role of each path

| Path | Layer | Rule |
| --- | --- | --- |
| `assets/Here_there_everywhere_Economist.{html,md,txt}` | Raw source | Never edit. The `.txt` was verified against the PDF; quote from it |
| `assets/quantum_funding_updated.csv`, `REFERENCES.md` | Raw source / data | Change only to correct data, and cite the source in the commit |
| `assets/*.png`, `assets/*.svg`, `render-plot.png` | Artwork | Keep the committed reference images. Generated variants go to `assets/*_generated.png` (gitignored) |
| `essay/draft_version_*.md` | Compiled, versioned | **Append-only: never modify an existing draft.** A change means a new file |
| `essay/editorial_direction_after_peer_feedback.md` | Schema (editorial) | Read before writing any draft. Change it only when the owner changes direction |
| `essay/argentina-science-budget*.{csv,md,svg}` | Data + write-up | The CSV holds the plotted points; the `.md` explains what the series measures (FCyT as % of GDP, not total R&D) |
| `forum/forum_feedback_N_of_3.md` | Compiled | Replies ready to paste into the course forum |
| `journal.md`, `journal-unahur.md` | Log | Add entries; don't rewrite history. The newest status goes at the top. Commit timestamps are the clock |
| `draft-email-unahur.md` | Compiled | Interview request email |
| `contact-list/contacts.json` | Source of truth | Edit this, then regenerate the exports |
| `contact-list/qimono-contacts.{vcf,csv}` | Generated | Never hand-edit. Run `uv run qimono-contacts` |
| `src/qc_funding_chart/` | Code | Chart package: `regions.py` (groupings), `chart.py` (data and rendering), `cli.py` (entry point) |
| `src/contact_list/build.py` | Code | Standard library only; builds the vCard and CSV from the JSON |
| `notebooks/`, root `*.ipynb` | Exploratory | Colab notebooks. Keep their outputs cleared when you commit changes |
| `generate_bubble_chart.py` | Legacy stub | Prints a message only. Use `uv run qc-funding-chart` instead |

## 3. Essay rules (the most important part)

1. **Never overwrite or edit a previous draft.** Create `essay/draft_version_N.md` with the next number. The owner compares versions side by side. Older drafts use spelled-out names (`draft_version_eight.md`, `…_nine_corrected.md`); from v12 onward they are numeric.
2. **Don't draft a new version unless asked.**
3. Start every draft with the title, a `## Draft Version N` line, one sentence on what changed relative to which version, and which earlier drafts are untouched.
4. Keep the **prompt checklist** at the top of every draft and make sure all four prompts are covered:
   1. Networks: how ambitions differ across countries and why, the impact on global relations since 2017, and the owner's own conviction.
   2. Investment: the four reasons "the time for investment, all agree, is now", and which are most convincing.
   3. Gil: three ways quantum software addresses his quote, and whether to believe him.
   4. Speak quantum: how the article presents it (corporate and government examples), plus examples from the owner's experience.
5. Follow `essay/editorial_direction_after_peer_feedback.md`. That file holds the required sentences and terms, the banned sentence, the stance on "quantum advantage", and the "Argentina-no-continuity" framing. Don't duplicate those rules elsewhere; read them there.
6. **Voice:** personal, journalistic, technically curious, and committed (no hedging, no generic both-sides phrasing, no disclaimers). Anchor claims in Palmer's 2017 article. This is a homework reflection for classmates and instructors, not a policy brief.
7. **Sources:** every new factual claim needs a link. v20 uses inline links with the full source name for the forum's rich-text editor; earlier drafts use footnotes. Verify post-2017 facts before adding them, and say plainly if one could not be verified.
8. Drafts are written for Week 1–3 readers: name concepts (no-cloning, Shor, ML-DSA) and explain them in one line.

## 4. Forum replies

- One file per reply: `forum/forum_feedback_N_of_3.md`, with a header stating who it answers (by topic, not by name), which draft sections it reuses, and any rule that applies to it.
- **No classmate or teammate names in the repository.** Use `[NAME]` and the owner fills it in when pasting.
- No closing question that asks a classmate for extra work.
- Put a ready-to-paste section first, then the list of links used.

## 5. Privacy and safety (this repository is public)

- Never commit personal email addresses, phone numbers or private details of the owner or of classmates. Institutional, public contact channels are fine.
- For the contact list, follow `contact-list/README.md`: official public channels only, never guess personal contact details, leave unverifiable fields empty and explain why in `note`, and keep a source URL.
- Outreach drafts in the contact notes are drafts. Never send email or messages on the owner's behalf without explicit approval.
- Interview quotes (for example from UNAHUR) go into the essay only after the interviewee has approved them.

## 6. Tooling

The project uses Python ≥ 3.11 with [uv](https://docs.astral.sh/uv/). Its dependencies are `matplotlib` and `pandas`.

```bash
uv sync
uv run qc-funding-chart                 # default data and output paths in assets/
uv run qc-funding-chart --data <csv> --output <png>
uv run qimono-contacts                  # regenerate contact exports from contacts.json
PYTHONPATH=src python -m contact_list.build   # same, without installing
```

There is no test suite. To check a change, run the command and inspect the output (open the PNG; diff the exports).

**Line endings:** `contact-list/.gitattributes` forces CRLF for `*.vcf` and `*.csv`. A working tree where every line of those files shows as changed is usually a line-ending artifact, not a content change. Check with `git diff --ignore-cr-at-eol --stat` before committing them, and don't sweep them into unrelated commits.

## 7. Git conventions

- The default branch is `trunk`. The owner sometimes asks for direct commits to `trunk`; otherwise use a branch and a PR.
- Commit messages are prefixed by area and say what changed and what stayed the same:
  - `essay vN: <what changed>; v12-v(N-1) untouched`
  - `forum: feedback N of 3 (<angle>, reuses draft N section X)`
  - `journal: …`, `journal-unahur: …`, `docs: …`, `feat: …`
- Stage only the files you meant to change, by name. Don't use `git add -A` here.
- One logical change per commit, because the history is the memex trail.

## 8. Operations (Karpathy's ingest / query / lint)

- **Ingest** (a new article, email, quote, dataset or piece of feedback):
  1. Store the raw item under `assets/` (or a CSV in the folder of the thing it supports) and treat it as immutable from then on.
  2. Add the source to `REFERENCES.md` or the relevant `.md` write-up.
  3. Log it in `journal.md` with the date, time zone and why it matters.
  4. If the owner asks, propagate it into a new draft.
- **Query** (the owner asks a question): answer from the repository first, opening the latest draft and the journals. If the answer is worth keeping, file it back as a new draft, a forum reply or a journal entry, so the conversation becomes part of the memex.
- **Lint** (a check pass): look for contradictions between the latest draft and the sources, stale or unverified facts, broken links, required terms missing per the editorial direction, a banned sentence that has slipped back in, and names that must not appear (section 5). Report what you find. Fix it only in a *new* draft.

## 9. Journal entries

The format is `## YYYY-MM-DD (Day) · [HH:MM] UTC-03:00 · <place> · [🔴 PRIORITY]`, followed by a bold one-line goal, then bullets or steps, and a `Next:` line. A handoff to other AI teammates uses the `### HANDOFF` block (task, current understanding, decisions, open questions, suggested split, files, next step).

## 10. Key dates (QCFx1 Week 3, 2026)

- Suggested deadline for the reflection and forum post: Sun Oct 25, 23:30 UTC.
- Suggested deadline for the two classmate replies: Tue Oct 27, 23:30 UTC.
- Hard deadline: Mon Nov 2, 23:30 UTC (20:30 in Rosario, UTC-03:00).

Keep this file current. When the owner sets a new standing rule, add it here in the same commit as the work that prompted it.
