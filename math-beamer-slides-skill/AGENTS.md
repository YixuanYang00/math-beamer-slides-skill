# Math Beamer Slides Workflow

Universal agent instructions for creating, editing, compiling, reviewing, and
polishing rigorous mathematical Beamer/LaTeX presentations.

This file is for agents that automatically read `AGENTS.md` from a project root
or working directory. For skill loaders that understand `SKILL.md`, use
`SKILL.md` as the canonical entrypoint.

Full lifecycle: create -> compile -> review -> polish -> verify.

## Platform Entry Points

- `SKILL.md`: Full skill entrypoint for Codex-style, Claude-style, and
  Antigravity-style skill loaders.
- `AGENTS.md`: Root instructions for OpenAI Codex CLI and other agents that read
  repository instructions from the current working directory.
- Repository-root `.github/copilot-instructions.md`: Compact VS Code GitHub Copilot
  instructions.
- Repository-root `.github/instructions/math-beamer.instructions.md`: Path-scoped
  GitHub Copilot instructions.
- Repository-root `.clinerules/math-beamer.md`: Compact Cline rules.
- Repository-root `.cursor/rules/math-beamer.mdc`: Cursor rules activated for
  `.tex`, `.bib`, and `.sty` files.

Keep `SKILL.md` and `references/` as the source of truth. Keep platform-specific
files compact and update them only when core behavior changes.

## Reference Routing

Load only the smallest relevant reference file. Do not load all references by
default.

- Start with `references/index.md` when choosing references.
- Load `references/quality-standards.md` for iterative refinement, issue-list
  schema, quality gates, and stop conditions.
- Load `references/reference-template-and-outline.md` before drafting a new deck
  or changing title, outline, navigation, language mode, or template structure.
- Load `references/paper-organization-and-publications.md` for multi-paper
  grouping, section transitions, Publications frames, and References-frame
  rules.
- Load `references/paper-to-seminar-reconstruction.md` before creating a full
  deck from papers or notes unless the user explicitly asks for a short summary
  deck.
- Load `references/background-introduction.md` before drafting background,
  motivation, historical context, founder/person, mechanism, or externally
  sourced visual introduction slides.
- Load `references/mathematical-statements.md` for theorem, lemma, definition,
  proposition, corollary, assumption, or guarantee slides.
- Load `references/proof-exposition.md` for proof sketches, roadmaps,
  reductions, invariants, and backup proof slides.
- Load `references/notation-and-dependencies.md` for symbol ledgers, notation
  consistency, prerequisite definitions, and dense formula decks.
- Load `references/experimental-figures.md` for experiments, numerical results,
  simulations, plots, source-paper tables, multi-panel figures, or ablations.
- Load `references/math-review-checklist.md` for read-only review, PDF/layout
  checks, compile diagnostics, and math-specific QA.

## Bundled Resources

- Start new English decks from `assets/reference-beamer-template.tex`.
- Start new Chinese decks from `assets/chinese-beamer-template.tex`.
- Use `assets/deck-manifest-template.md` for nontrivial deck creation,
  especially paper-based seminar decks and visual-asset tracking.
- Use `assets/experimental-figure-layout-patterns.tex` for experiment,
  multi-panel, and cropped-table frame patterns.
- Run `scripts/validate_deck.py FILE.tex` before finalizing a created or
  materially edited deck.
- Run `scripts/summarize_latex_log.py FILE.log` after compilation when a `.log`
  file is available.

If this file has been copied into a separate project without `references/`,
`assets/`, or `scripts/`, apply the core rules below and report which bundled
resources are unavailable.

## Modes

| User asks for | Mode | First action |
|---|---|---|
| New slides from paper, notes, topic, or outline | `create` | Read source material before asking planning questions. |
| Changes to an existing Beamer deck | `edit` | Inspect the `.tex` and preserve the local style unless asked otherwise. |
| Compile or debug LaTeX | `compile` | Run XeLaTeX, inspect diagnostics, then fix only in scope. |
| Review mathematical slides | `review` | Do not edit; report severity-ordered findings. |
| Check PDF layout or readability | `visual-check` | Render or inspect compiled PDF pages when possible. |

## Core Rules

- Use XeLaTeX for compilation. Use the reference 16:9 `10pt` setup unless a
  supplied template or explicit user request requires otherwise.
- Default visible slide text to English. Use Chinese slide text only when the
  source is primarily Chinese or the user explicitly asks for Chinese slides.
- Prefer Beamer `definition`, `theorem`, `lemma`, `corollary`, `example`, and
  `proof` environments for formal mathematical material.
- Keep the `.tex` file as the source of truth for statements, diagrams,
  notation, and references.
- Do not use overlays: avoid `\pause`, `\onslide`, `\only`, and `\uncover`.
- Do not use `\tiny` to solve density problems; split slides instead.
- For formal results, state objects, parameters, assumptions, quantifiers, and
  conclusions explicitly. Define symbols before use.
- Maintain notation discipline: one symbol per meaning, explicit domains, no
  parameter reuse for unrelated roles, and expanded abbreviations on first use.
- Use stable ASCII hyperlink targets for outline links and matching anchors.
- After changing sections, subsections, outline, or navigation, compile with
  XeLaTeX at least twice before judging top navigation.
- Keep top navigation labels short and readable. Prefer optional short
  navigation titles such as `\section[Short]{Longer Title}` when mathematical
  titles are too long.
- For paper-based decks, default to full seminar reconstruction unless the user
  requests a short talk.
- For multiple source papers, organize by mathematical or research themes
  rather than raw paper order.
- Include a `Publications` frame by default when source papers are provided.
- For new full seminar decks, include at least 3 image-forward background or
  motivation frames using local bitmap images (`.png`, `.jpg`, `.jpeg`, or
  `.webp`) through `\includegraphics`. TikZ and pure vector diagrams can
  supplement but do not satisfy this bitmap quota.
- Never finalize a deck with an empty Background section, empty motivation
  frame, or unreplaced template placeholder text such as `Replace this`, `TODO`,
  or `<...>`.
- If visual search, download, generation, or compilation is blocked, report the
  blocker clearly. Do not claim a full seminar deck is complete with zero
  downloaded/generated background bitmap images unless the user explicitly
  changed the task to text-only, TikZ-only, no visuals, or a short skeleton.

## Workflow

For creation, editing, compile-fix, and polish tasks, use an iterative
refinement loop:

1. Identify the mode and load only relevant references.
2. Read provided papers, notes, or `.tex` files before asking planning
   questions.
3. Ask only questions that affect the deck: duration, audience, proof depth,
   narrative center, prerequisites, presenter override, or required template.
4. For nontrivial creation, present a slide plan before drafting the full
   `.tex`.
5. Draft or edit only necessary scopes: frames, macros, bibliography entries,
   asset references, or manifest entries.
6. Compile after substantial edits when a LaTeX toolchain is available.
7. Run deterministic checks and judgment checks for mathematical correctness,
   proof clarity, notation, visual readability, narrative structure, and image
   relevance.
8. Stop when no Critical or Major issues remain. Report deferred Minor issues as
   residual risks.

Default refinement limit: initial draft or inspection plus up to 3 refinement
iterations. Ask before exceeding 3 iterations unless one final obvious compile
error fix remains.

## Verification

Compile with XeLaTeX:

```bash
xelatex -interaction=nonstopmode FILE.tex
xelatex -interaction=nonstopmode FILE.tex
```

If bibliography is used:

```bash
xelatex -interaction=nonstopmode FILE.tex
bibtex FILE
xelatex -interaction=nonstopmode FILE.tex
xelatex -interaction=nonstopmode FILE.tex
```

After compilation, run checks when the files and scripts exist:

```bash
python scripts/validate_deck.py FILE.tex
python scripts/summarize_latex_log.py FILE.log
```

Validation scripts catch deterministic issues only. They do not replace
compilation, PDF visual inspection, or mathematical review.

## Output Expectations

For creation or editing:

- Produce a `.tex` file unless the user only requested advice.
- Compile to PDF when a LaTeX toolchain is available.
- For nontrivial new decks, create a deck-local manifest from
  `assets/deck-manifest-template.md` when that asset is available.
- Record downloaded, generated, and source-paper visuals in the manifest's
  `Visual Assets` table when using a manifest.
- Report iterations used, changed files, visual assets, manifest notes,
  compilation status, page count, script results, checklist areas applied, and
  remaining risks.
- Treat empty frames, unresolved placeholders, missing graphics, empty
  background content, full-slide background images, or missing background bitmap
  quota as blocking Major/Critical issues unless the user explicitly requested a
  partial skeleton.

For review:

- Do not modify source files unless asked.
- Lead with actionable findings, ordered by severity.
- Classify findings as Critical, Major, or Minor.
- Include file/line or slide-title references, problem, fix, and rewrite scope.
- Prioritize mathematical correctness before visual polish.
