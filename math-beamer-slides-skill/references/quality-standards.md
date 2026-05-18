# Quality Standards And Iteration Protocol

Use this reference for creation, editing, compile-fix, and polish tasks. The skill
follows iterative refinement.

Validation scripts catch deterministic issues only. They do not replace compilation, PDF visual inspection, source-paper fidelity checks, or mathematical review.

## Iteration Contract

- Default maximum refinement iterations: 3 after the initial draft or initial inspection.
- Stop early when no Critical or Major issues remain and Minor issues are either fixed or explicitly reported as residual.
- Ask the user before exceeding 3 iterations unless the only remaining work is a single obvious compile-error fix.
- Each iteration must produce an issue list before rewriting anything.
- Each issue must identify severity, source, location, problem, fix, and rewrite scope.
- Rewrite only affected frames, macros, bibliography entries, asset references, or manifest entries.
- Do not rewrite the full deck in every iteration.
- Full-deck rewrite is allowed only for the initial draft, explicit user request, or when the issue list shows the structure is globally invalid.

Issue list schema:

```markdown
| ID | Source | Severity | Location | Problem | Fix | Rewrite scope | Status |
|---|---|---|---|---|---|---|---|
| Q1 | script/checklist/user | Critical/Major/Minor | file:line or slide title | ... | ... | frame/macro/file | open/fixed/deferred |
```

## Script-Determined Standards

Use scripts for checks that can be decided mechanically.

Run when a `.tex` file exists:

```bash
python scripts/validate_deck.py FILE.tex
```

Script-determined quality gates:

- No Beamer overlays: `\pause`, `\onslide`, `\only`, `\uncover`.
- No `\tiny` for user-facing content.
- Document class is `beamer` or `ctexbeamer`.
- Default reference deck uses 16:9 unless the user supplied or requested a different aspect ratio.
- Outline link targets have matching `\outlineanchor{...}` commands.
- Outline anchors are unique and stable ASCII.
- Included graphics exist locally.
- Graphics decks have a local image source manifest or deck manifest.
- No frame exceeds the mechanical density checks in the script.

Run when a `.log` file exists:

```bash
python scripts/summarize_latex_log.py FILE.log
```

Log-determined quality gates:

- No undefined control sequences.
- No LaTeX errors.
- No missing graphics files.
- No undefined references or citations after the final compile cycle.
- No duplicate hyperlink destinations.
- No overfull boxes that affect readability.
- No missing glyphs or broken Chinese font setup.
- Page count is known and reported.
- After section, subsection, outline, or navigation changes, the deck has been compiled twice so Beamer's `.nav` file is current.

Treat failed script gates as open issues. Fix Critical and Major script issues
before checklist-only polish unless the user asks for review-only output.

## Checklist-Determined Standards

Use checklist judgment for qualities that require mathematical or visual reasoning.
Load `references/math-review-checklist.md` for a full review.

Checklist-determined quality gates:

- Theorem statements include objects, domains, assumptions, quantifiers, and conclusions.
- Probability guarantees name the randomness source, event, failure probability, and parameter regime.
- Complexity guarantees name the model, input size, scaling variable, and hidden dependencies.
- Definitions are motivated and followed soon by examples when useful.
- Proof slides separate theorem statements from proof sketches unless both are short.
- Proof roadmaps name the key lemmas, reductions, invariants, and dependency flow.
- Symbols are introduced before use and do not collide across unrelated meanings.
- Multi-paper decks are organized by mathematical theme, not raw file order.
- Publications include only source papers used for generation.
- Required background bitmap visuals are relevant, high quality, locally stored, inserted with `\includegraphics`, recorded in the manifest, and not used as evidence.
- Background bitmap visuals are bounded within the content area and do not use full-slide sizing, `\usebackgroundtemplate`, `plain`, or hidden navigation chrome.
- Experimental figures preserve source-paper data, labels, metrics, and conclusions.
- Slide layout is readable: formulas, theorem blocks, TikZ labels, tables, and figures do not overlap or overflow.
- Bundled-template top navigation is complete: the black left half includes every unstarred first-level `\section` after a two-pass compile.
- Bundled-template top navigation is readable: section/subsection labels are short, not clipped, not overlapping, and not so numerous that the header consumes excessive vertical space.
- The deck follows the selected language mode.

Checklist issues should be fixed by targeted rewrites of the affected slide or
local section. Do not regenerate unrelated slides.

## Iteration Steps

For each refinement iteration:

1. Run available scripts and collect script issues.
2. Apply the relevant checklist and collect judgment issues.
3. Merge duplicate issues and sort by severity.
4. Present or internally record the issue list, depending on whether the user asked to see each iteration.
5. Rewrite only the listed scopes.
6. Recompile or re-run the affected checks.
7. Mark issues fixed, deferred, or still open.

Final response must include:

- Iterations used, e.g. `2/3`.
- Open Critical and Major issues, if any.
- Deferred Minor issues or residual risks.
- Script checks run and their result.
- Checklist areas applied.

## Common Task Patterns

Paper to seminar deck:

- Read the paper metadata and mathematical structure.
- Choose a full seminar plan unless the user requests a short talk.
- Load the template, reconstruction, and relevant topic references.
- Prepare local visual assets when in scope.
- Draft `.tex`, then run up to 3 refinement iterations.
- Rewrite only affected frames or assets during each iteration.

Review existing theorem slides:

- Do not edit source files unless asked.
- Inspect theorem assumptions, quantifiers, notation, proof flow, compile/layout status when available.
- Report a severity-ordered issue list with file lines or slide titles.

Compile and fix:

- Run XeLaTeX.
- Summarize `.log` diagnostics as issues.
- Fix only the in-scope LaTeX errors.
- Recompile, run `scripts/validate_deck.py`, and report iteration count, page count, fixed issues, and remaining warnings.

## Troubleshooting

- XeLaTeX missing: report the missing tool and skip compile; do not claim a PDF was produced.
- Chinese glyph failure: switch to `ctexbeamer` or a Chinese-capable XeLaTeX setup.
- Missing image file: fix the `\includegraphics` path, add the file locally, or remove the image before final compile.
- Undefined outline target: add the matching `\outlineanchor{...}` or remove the clickable outline link.
- Duplicate hyperlink destination: rename targets to unique stable ASCII names.
- Incomplete top navigation after edits: remove stale `.aux`, `.nav`, `.snm`, `.toc`, and `.out` files, then run XeLaTeX twice.
- Crowded top navigation: shorten labels with `\section[Short]{Long}` or `\subsection[Short]{Long}`, merge adjacent sections, or remove minor subsection navigation from the blue half.
- Overfull theorem or proof block: split statement and proof across frames instead of using `\tiny`.
- Dense proof slide: move long derivations to backup slides and keep the main proof slide as a roadmap plus key estimate.
- Web image search blocked or low quality: generate a conceptual bitmap visual, then report the blocker. Use TikZ mechanism diagrams only as supplements; they do not satisfy the full-seminar background bitmap-image quota.
- Source-paper figure or table unreadable: crop more tightly, split dense multi-panel figures, or resize/rotate a cropped table image without changing values.
- Bibliographic metadata incomplete: use the best available citation and report missing DOI, arXiv, venue, or year.
