# Reference Index

Use this index to choose the smallest relevant reference file. Do not load every
reference by default.

Reference groups:

| Group | Purpose | Files |
|---|---|---|
| Core references | Main creation/editing behavior for mathematical Beamer decks: paper reconstruction, template structure, theorem/proof slides, and notation-heavy work. | `paper-to-seminar-reconstruction.md`, `reference-template-and-outline.md`, `mathematical-statements.md`, `proof-exposition.md`, `notation-and-dependencies.md` |
| Extension references | Specialized support for multi-paper organization, background visuals, motivation frames, experiments, figures, tables, and result slides. | `paper-organization-and-publications.md`, `background-introduction.md`, `experimental-figures.md` |
| Review and Quality references | Quality checks, issue severity, refinement loops, compile diagnostics, layout review, and stop conditions. | `math-review-checklist.md`, `quality-standards.md` |

| Need | Read |
|---|---|
| Iterative refinement, issue list schema, script/checklist quality standards | `references/quality-standards.md` |
| Title page, outline style, top navigation, template rules, language mode | `references/reference-template-and-outline.md` |
| Multi-paper thematic grouping, internal section grouping, section transitions, Publications, References-frame rules | `references/paper-organization-and-publications.md` |
| Full deck from paper(s), seminar reconstruction, source analysis | `references/paper-to-seminar-reconstruction.md` |
| Background, motivation, historical context, visual search/download/generation, generated conceptual visuals | `references/background-introduction.md` |
| Theorem, lemma, definition, proposition, corollary, assumption, guarantee slides | `references/mathematical-statements.md` |
| Proof roadmap, proof sketch, reductions, invariants, backup proofs | `references/proof-exposition.md` |
| Symbol ledger, notation consistency, dependency ordering | `references/notation-and-dependencies.md` |
| Experiments, numerical results, simulations, plots, source-paper table crops, multi-panel figures, ablations | `references/experimental-figures.md` |
| Read-only review, validation, compile diagnostics, visual QA | `references/math-review-checklist.md` |

Bundled assets:

| Need | Use |
|---|---|
| New English reference deck with mathematical statement frame patterns | `assets/reference-beamer-template.tex` |
| New Chinese reference deck with mathematical statement frame patterns | `assets/chinese-beamer-template.tex` |
| Artifact, validation, and visual-source tracking | `assets/deck-manifest-template.md` |
| Experimental figure, multi-panel, and cropped-table frame patterns | `assets/experimental-figure-layout-patterns.tex` |

Validation scripts:

| Need | Run |
|---|---|
| Check Beamer source invariants | `scripts/validate_deck.py FILE.tex` |
| Summarize LaTeX log diagnostics | `scripts/summarize_latex_log.py FILE.log` |
