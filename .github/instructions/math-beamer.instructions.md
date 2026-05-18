---
applyTo: "**/*.tex,**/*.bib,**/*.sty"
---

# Math Beamer Slides Instructions

Apply these instructions when working on Beamer/LaTeX slide sources,
bibliographies, style files, or related mathematical presentation assets.

Full lifecycle: create -> compile -> review -> polish -> verify.

## Reference Routing

When the bundled skill files are present, load only the smallest relevant file:

- In this repository, bundled resources live under `math-beamer-slides-skill/`.
- In a target slides project, they may live at the project root after copying
  `AGENTS.md`, `references/`, `assets/`, and `scripts/`.
- `references/index.md` for routing.
- `references/paper-to-seminar-reconstruction.md` for full decks from papers or
  notes.
- `references/reference-template-and-outline.md` for title, outline,
  navigation, template, or language mode.
- `references/mathematical-statements.md` for theorem, lemma, definition,
  proposition, corollary, assumption, or guarantee slides.
- `references/proof-exposition.md` for proof sketches, roadmaps, reductions,
  invariants, and backup proof slides.
- `references/notation-and-dependencies.md` for notation consistency and symbol
  ledgers.
- `references/background-introduction.md` for background, motivation,
  historical context, mechanism, or visual introductions.
- `references/experimental-figures.md` for experiments, tables, plots,
  multi-panel figures, simulations, or ablations.
- `references/math-review-checklist.md` for read-only review and visual QA.
- `references/quality-standards.md` for refinement loops and issue severity.

## Core Rules

- Use XeLaTeX only. Prefer 16:9 `10pt` Beamer unless a supplied template or user
  request requires otherwise.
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
- After section/navigation changes, compile with XeLaTeX at least twice before
  judging navigation.
- For paper-based decks, default to full seminar reconstruction unless the user
  requests a short deck.
- For new full seminar decks, include at least 3 image-forward background or
  motivation frames using local bitmap images through `\includegraphics`.
- Never finalize with empty Background content, empty motivation slides, missing
  graphics, or unreplaced placeholders such as `Replace this`, `TODO`, or
  `<...>`.

## Verification

Compile after substantial edits when a LaTeX toolchain is available:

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

Run deterministic checks when available:

```bash
python scripts/validate_deck.py FILE.tex
python scripts/summarize_latex_log.py FILE.log
```

From this repository root, use:

```bash
python math-beamer-slides-skill/scripts/validate_deck.py FILE.tex
python math-beamer-slides-skill/scripts/summarize_latex_log.py FILE.log
```

For reviews, do not edit files unless asked. Lead with severity-ordered
findings: Critical, Major, then Minor.
