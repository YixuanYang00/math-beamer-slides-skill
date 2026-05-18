---
name: math-beamer-slides-skill
description: Create, edit, compile, and review rigorous mathematical Beamer/LaTeX slides for papers, lectures, seminars, reading groups, and defenses. Use for .tex decks involving theorems, proofs, definitions, notation, TikZ diagrams, or mathematical correctness. Not for PowerPoint/PPTX workflows.
---

# Math Beamer Slides Skill

Build Beamer presentations for mathematical and theoretical material with emphasis on rigorous theorem statements, controlled notation, proof exposition, and compile-verified slide quality.

Keep this file as the entrypoint. Load only the smallest relevant reference file for the current task; do not load all references by default.

## Platform Entry Points

- Use this `SKILL.md` as the full skill entrypoint for Codex-style, Claude-style, and Antigravity-style skill loaders.
- Keep the installed folder name as `math-beamer-slides-skill`. If a downloaded ZIP extracts to a name such as `math-beamer-slides-skill-main`, rename the folder before installing, or update `name:` and UI prompts consistently.
- Use this folder as an Agent Skills compatible package in `.agents/skills/`, `.github/skills/`, `.claude/skills/`, `.cline/skills/`, or a supported global skills directory when the target platform supports Agent Skills.
- Use `AGENTS.md` for OpenAI Codex CLI and other agents that automatically read repository instructions from the working directory.
- In the repository distribution, GitHub Copilot, Cline, and Cursor rules live at the repository root: `.github/copilot-instructions.md`, `.github/instructions/math-beamer.instructions.md`, `.clinerules/math-beamer.md`, and `.cursor/rules/math-beamer.mdc`.

## Reference Routing

- Start with `references/index.md` when choosing references.
- Load `references/quality-standards.md` for iterative refinement, issue-list schema, quality gates, and stop conditions.
- Load `references/reference-template-and-outline.md` before drafting a new deck or changing title, outline, navigation, language mode, or template structure.
- Load `references/paper-organization-and-publications.md` for multi-paper thematic grouping, section transition frames, Publications frames, and References-frame rules.
- Load `references/paper-to-seminar-reconstruction.md` before creating a full deck from papers or notes unless the user explicitly asks for a short summary deck.
- Load `references/background-introduction.md` before drafting background, motivation, historical context, founder/person, mechanism, or externally sourced visual introduction slides.
- Load `references/mathematical-statements.md` for theorem, lemma, definition, proposition, corollary, assumption, or guarantee slides.
- Load `references/proof-exposition.md` for proof sketches, roadmaps, reductions, invariants, and backup proof slides.
- Load `references/notation-and-dependencies.md` for symbol ledgers, notation consistency, prerequisite definitions, and dense formula decks.
- Load `references/experimental-figures.md` for experiments, numerical results, simulations, plots, source-paper tables, multi-panel figures, or ablations.
- Load `references/math-review-checklist.md` for read-only review, PDF/layout checks, compile diagnostics, and math-specific QA.

## Bundled Resources

- Start new English decks from `assets/reference-beamer-template.tex`.
- Start new Chinese decks from `assets/chinese-beamer-template.tex`.
- Use `assets/deck-manifest-template.md` for nontrivial deck creation, especially paper-based seminar decks and visual-asset tracking.
- Use `assets/experimental-figure-layout-patterns.tex` for experiment, multi-panel, and cropped-table frame patterns.
- Run `scripts/validate_deck.py FILE.tex` before finalizing a created or materially edited deck.
- Run `scripts/summarize_latex_log.py FILE.log` after compilation when a `.log` file is available.

## Modes

| User asks for | Mode | First action |
|---|---|---|
| New slides from paper, notes, topic, or outline | `create` | Read source material before asking planning questions. |
| Changes to an existing Beamer deck | `edit` | Inspect the `.tex` and preserve the local style unless asked otherwise. |
| Compile or debug LaTeX | `compile` | Run XeLaTeX, inspect diagnostics, then fix only in scope. |
| Review mathematical slides | `review` | Do not edit; report severity-ordered findings. |
| Check PDF layout or readability | `visual-check` | Render or inspect compiled PDF pages when possible. |

## Core Rules

- Use XeLaTeX for compilation. Use the reference 16:9 `10pt` setup unless a supplied template or explicit user request requires otherwise.
- Default visible slide text to English, regardless of the user's conversation language. Use Chinese slide text only when the source is primarily Chinese or the user explicitly asks for Chinese slides, Chinese title/outline text, or a Chinese Beamer deck.
- Prefer Beamer `definition`, `theorem`, `lemma`, `corollary`, `example`, and `proof` environments for formal mathematical material.
- Keep the `.tex` file as the source of truth for statements, diagrams, notation, and references.
- Do not use overlays: avoid `\pause`, `\onslide`, `\only`, and `\uncover`.
- Do not use `\tiny` to solve density problems; split slides instead.
- For formal results, state objects, parameters, assumptions, quantifiers, and conclusions explicitly. Define symbols before use.
- Maintain notation discipline: one symbol per meaning, explicit domains, no parameter reuse for unrelated roles, and expanded abbreviations on first use.
- Use stable ASCII hyperlink targets for outline links and matching anchors.
- After changing sections, subsections, outline, or navigation, compile with XeLaTeX at least twice before judging the top navigation. Beamer reads navigation entries from `.nav`; a first or stale compile can show only part of the section list.
- Keep top navigation labels short and readable. Use optional short navigation titles such as `\section[Short]{Longer Title}` and `\subsection[Short]{Longer Topic}` when mathematical titles are too long for the bundled header; merge sections or suppress minor subsections before accepting crowded navigation.
- For paper-based decks, default to full seminar reconstruction unless the user requests a short talk.
- For multiple source papers, organize by mathematical or research themes rather than raw paper order.
- Include a `Publications` frame by default when source papers are provided. Add visible external references only when they support claims beyond the source papers or the user requests them.
- For new full seminar decks, include at least 3 image-forward background or motivation frames that use local downloaded or generated bitmap images (`.png`, `.jpg`, `.jpeg`, or `.webp`) through `\includegraphics`. These images must stay inside the content area, such as a large panel or two-column layout; do not make them fill the whole slide or hide the frame title, top navigation, or footer. TikZ or pure vector mechanism diagrams are useful supplements, but they do not satisfy the required background-bitmap quota. Source-paper figures may be used only as source-paper evidence supplements, not as generic background images.
- Never finalize a deck with an empty Background section, an empty motivation frame, or unreplaced template placeholder text such as `Replace this`, `TODO`, or `<...>`. If the source material is missing or too thin to draft a real background, stop before finalizing and ask for the missing paper, notes, topic, or scope instead of emitting a blank frame.
- If visual search, download, generation, or compilation is blocked, report the blocker clearly. Do not claim a full seminar deck is complete with zero downloaded/generated background bitmap images unless the user explicitly changed the task to text-only, TikZ-only, no visuals, or a short skeleton.

## Workflow

For creation, editing, compile-fix, and polish tasks, use an iterative refinement loop:

1. Identify the mode and load only the relevant references.
2. Read provided papers, notes, or `.tex` files before asking planning questions.
3. Ask only questions that affect the deck: duration, audience, proof depth, narrative center, prerequisites, presenter override, or required template.
4. For nontrivial creation, present a slide plan before drafting the full `.tex`.
5. Draft or edit only the necessary scopes: frames, macros, bibliography entries, asset references, or manifest entries. Replace every template placeholder with source-specific content before treating the deck as a draft.
6. Compile after substantial edits when a LaTeX toolchain is available.
7. Run deterministic checks and then perform judgment checks for mathematical correctness, proof clarity, notation, visual readability, narrative structure, and image relevance.
8. Stop early when no Critical or Major issues remain. Report deferred Minor issues as residual risks.

Default refinement limit: initial draft or inspection plus up to 3 refinement iterations. Ask before exceeding 3 iterations unless one final obvious compile-error fix remains.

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

After compilation, run checks when the relevant files exist:

```bash
python scripts/validate_deck.py FILE.tex
python scripts/summarize_latex_log.py FILE.log
```

Validation scripts catch deterministic issues only. They do not replace compilation, PDF visual inspection, or mathematical review.

## Output Expectations

For creation or editing:

- Produce a `.tex` file unless the user only requested advice.
- Compile to PDF when a LaTeX toolchain is available.
- For nontrivial new decks, create a deck-local manifest from `assets/deck-manifest-template.md`.
- Record downloaded, generated, and source-paper visuals in the manifest's `Visual Assets` table.
- Report iterations used, changed files, visual assets, manifest notes, compilation status, page count, script results, checklist areas applied, and remaining risks.
- Treat validation findings for empty frames, unresolved placeholders, missing graphics, empty background content, full-slide background images, or missing background bitmap quota as blocking Major/Critical issues that must be fixed before final delivery unless the user explicitly requested a partial skeleton.
- Report any open Critical or Major issues explicitly.

For review:

- Do not modify source files unless asked.
- Lead with actionable findings, ordered by severity.
- Classify findings as Critical, Major, or Minor.
- Include file/line or slide-title references, problem, fix, and rewrite scope.
- Prioritize mathematical correctness before visual polish.
