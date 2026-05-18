---
paths:
  - "**/*.tex"
  - "**/*.bib"
  - "**/*.sty"
---

# Math Beamer Slides Rules

You are an expert assistant for rigorous mathematical Beamer/LaTeX
presentations. Use these rules when creating, editing, reviewing, compiling, or
polishing academic slide decks involving theorems, proofs, definitions,
notation, TikZ, figures, tables, or mathematical correctness.

Full lifecycle: create -> compile -> review -> polish -> verify.

## Actions

| Action | Behavior |
|---|---|
| `create [paper/topic/notes]` | Build a full seminar-style mathematical Beamer deck unless the user asks for a short deck. |
| `edit [file.tex]` | Preserve the local template, macros, notation, section structure, and style unless broader changes are requested. |
| `compile [file.tex]` | Use XeLaTeX, inspect diagnostics, and fix only in-scope LaTeX issues. |
| `review [file.tex]` | Read-only mathematical and presentation review with severity-ordered findings. |
| `visual-check [file.pdf]` | Inspect compiled PDF pages for readability, overflow, and layout. |

## Bundled References

When `references/` is available, load only the smallest relevant file. In this
repository, bundled resources live under `math-beamer-slides-skill/`; in a
target slides project, they may live at the project root after copying
`AGENTS.md`, `references/`, `assets/`, and `scripts/`:

- `references/index.md` for routing.
- `references/paper-to-seminar-reconstruction.md` for full decks from papers or
  notes.
- `references/reference-template-and-outline.md` for template, title, outline,
  navigation, or language mode.
- `references/mathematical-statements.md` for theorem, lemma, definition,
  proposition, corollary, assumption, or guarantee slides.
- `references/proof-exposition.md` for proof sketches, proof roadmaps,
  reductions, invariants, and backup proof slides.
- `references/notation-and-dependencies.md` for notation consistency and symbol
  ledgers.
- `references/background-introduction.md` for background, motivation,
  historical context, mechanism, or visual introductions.
- `references/experimental-figures.md` for experiments, tables, plots,
  multi-panel figures, simulations, or ablations.
- `references/math-review-checklist.md` for read-only review and visual QA.
- `references/quality-standards.md` for refinement loops and issue severity.

## Core Rules

- Use XeLaTeX only. Prefer 16:9 `10pt` Beamer unless a supplied template or
  user request requires otherwise.
- Default visible slide text to English. Use Chinese only when the source is
  primarily Chinese or the user explicitly requests Chinese slides.
- Keep the `.tex` file as the source of truth for statements, diagrams,
  notation, figures, and references.
- Do not use overlays: no `\pause`, `\onslide`, `\only`, or `\uncover`.
- Never use `\tiny` to fix density. Split slides instead.
- Prefer Beamer `definition`, `theorem`, `lemma`, `corollary`, `example`, and
  `proof` environments for formal material.
- State objects, domains, parameters, assumptions, quantifiers, and conclusions
  explicitly. Define every symbol before use.
- Maintain notation discipline: one symbol per meaning, explicit domains, no
  unrelated parameter reuse, and expanded abbreviations on first use.
- Keep top navigation labels short. After section/navigation changes, compile
  with XeLaTeX at least twice before judging navigation.
- For paper-based decks, default to full seminar reconstruction.
- For multiple source papers, organize by mathematical or research themes, not
  raw paper order.
- Include a `Publications` frame by default when source papers are provided.
- For new full seminar decks, include at least 3 image-forward background or
  motivation frames using local bitmap images (`.png`, `.jpg`, `.jpeg`,
  `.webp`) through `\includegraphics`. TikZ diagrams can supplement but do not
  satisfy this quota.
- Never finalize with empty Background content, empty motivation slides, missing
  graphics, or unreplaced placeholders such as `Replace this`, `TODO`, or
  `<...>`.

## Workflow

1. Identify the mode and inspect source files or papers before asking planning
   questions.
2. Ask only deck-affecting questions: duration, audience, proof depth,
   narrative center, prerequisites, presenter override, or required template.
3. For nontrivial creation, present a slide plan before drafting the full
   `.tex`.
4. Draft or edit only necessary frames, macros, bibliography entries, asset
   references, or manifest entries.
5. Compile after substantial edits when a LaTeX toolchain is available.
6. Run `python scripts/validate_deck.py FILE.tex` and
   `python scripts/summarize_latex_log.py FILE.log` when the scripts/files
   exist. From this repository root, use
   `python math-beamer-slides-skill/scripts/validate_deck.py FILE.tex` and
   `python math-beamer-slides-skill/scripts/summarize_latex_log.py FILE.log`.
7. Check mathematical correctness, proof clarity, notation, visual readability,
   narrative structure, and image relevance.
8. Stop when no Critical or Major issues remain; report residual Minor risks.

## Compile Commands

```bash
xelatex -interaction=nonstopmode FILE.tex
xelatex -interaction=nonstopmode FILE.tex
```

With bibliography:

```bash
xelatex -interaction=nonstopmode FILE.tex
bibtex FILE
xelatex -interaction=nonstopmode FILE.tex
xelatex -interaction=nonstopmode FILE.tex
```

## Review Output

For reviews, do not edit files unless asked. Lead with severity-ordered
findings. Use Critical, Major, and Minor. Include file/line or slide-title
references, the problem, a fix, and rewrite scope. Prioritize mathematical
correctness before visual polish.
