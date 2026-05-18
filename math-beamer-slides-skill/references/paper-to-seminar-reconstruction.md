# Paper To Seminar Reconstruction

Use this reference when building a mathematical Beamer deck from papers or notes. The goal is a full seminar-style reconstruction, not a short paper summary.

## Table Of Contents

- Default scope
- Default assumptions
- Paper analysis
- Planning before drafting
- Page budget
- Background introduction
- Section design
- Slide expansion patterns
- Mathematical content retention
- Figures and comparisons
- Experimental figures
- Ending frames

## Default Scope

Default to a full seminar deck unless the user explicitly asks for a short talk, a summary, or a fixed duration.

Target lengths:

- One paper: 30-45 slides.
- Two related papers: 45-60 slides.
- Three or more papers: 55-80 slides.
- Short talk requested by user: scale down to the requested duration and state what was compressed.

Do not produce a 10-15 slide overview by default for mathematical papers. A default mathematical seminar should include background, motivation, problem setup, formal results, proof development, and concluding synthesis.

## Default Assumptions

When the user omits details and proceeding is not risky:

- Duration: 45-60 minutes for a full paper-based seminar deck.
- Audience: mathematically trained graduate audience.
- Proof depth: theorem statements, proof roadmap, and selected key lemmas.
- Deck length: full seminar reconstruction unless the user requests a short talk.
- Presenter: use the user-specified presenter when provided. Otherwise infer the corresponding author only for author-presented research talks; for reading groups, course talks, or unclear contexts, ask before finalizing the title page.
- Language: visible slide text is English unless the source material is primarily Chinese or the user explicitly requests Chinese slides, Chinese title/outline text, or a Chinese Beamer deck.

## Paper Analysis

Extract more than title, abstract, and main theorem. Build a working map from:

- Paper section and subsection headings.
- Introduction problem chain: motivation, obstruction, previous limitation, contribution.
- Formal problem statements and models.
- Main theorem(s), corollaries, propositions, and named assumptions.
- Key definitions and examples needed before the theorems.
- Proof architecture: main lemmas, reductions, estimates, and probability or complexity tools.
- Figures, diagrams, algorithms, experiments, or tables.
- Remarks, comparisons, open problems, sharp thresholds, and discussion paragraphs.
- Bibliographic metadata for the provided source paper(s): authors, title, venue or preprint venue, year, DOI/arXiv identifier, and corresponding-author markers when available.
- PDF title, abstract, author list, venue, year, DOI/arXiv, and corresponding-author markers when available. Do not rely only on filenames.
- Candidate slide-worthy formulas: optimization programs, measurement models, sample complexity, probability guarantees, thresholds, convergence rates, and algorithm updates.
- Experimental metadata when present: figure/table numbers, captions, page numbers, datasets, metrics, baselines, parameter regimes, and the main conclusion supported by each figure or table.
- Scope decisions: what belongs in main slides versus backup slides.
- Paper count: one paper, two papers, or more than two papers. This determines the outline style.
- Language mode: visible slide text is English by default, regardless of the user's conversation language; Chinese only when the paper/source is Chinese or the user explicitly requests Chinese visible slide text.
- Internal section groupings for multiple papers: shared problem, shared method, shared assumptions, shared theorem type, or application area.
- Publication list: source papers used to generate the deck. External/background references are not included by default.
- Cited background works only when they are explicitly used in the talk narrative; record them separately from `Publications` unless the user asks for a `References` frame.
- Background and motivation visual candidates: external intuitive visuals, public-domain historical/context images, open-license application images, educational mechanism diagrams, generated conceptual bitmap visuals, historically relevant contributor visuals when tied to the mathematical narrative, and mechanisms that can be reconstructed with TikZ, LaTeX, or vector drawing as supplements. For full seminar decks, TikZ-only visuals do not satisfy the required background bitmap-image quota.

Prefer the paper's own mathematical language for section names when it is concise and informative. Preserve terms such as `Motivation`, `Problem Setup`, `Model`, `Open Question`, `Sharp Threshold`, `Analysis Framework`, and `Summary` when they are central to the paper.

Ask only questions that affect the deck:

- Duration and audience.
- Desired proof depth: intuition only, proof sketch, selected full proof, or theorem statement only.
- Which result should be the narrative center.
- Which prerequisites the audience already knows.
- Presenter override.

If the corresponding author is not identifiable from the provided material, use the first author only when the source strongly implies it; otherwise ask before finalizing the title page.

## Planning Before Drafting

For nontrivial decks, present a slide plan before writing the full `.tex`:

- Sections and target slide counts.
- Full seminar page budget unless the user requested a short talk.
- Slide expansion plan: background, motivation, setup, main results, proof roadmap, key lemmas, comparisons, discussion, and ending frames.
- Background visual plan: externally sourced intuitive images, open-license educational visuals, public-domain images, and generated conceptual bitmap images that will introduce the problem. List any TikZ reconstructions separately as mechanism supplements.
- Visual search/download/generation plan: search queries, candidate source types, selected downloads or generated bitmap assets, local filenames, intended slides, and attribution or generation notes.
- Source-paper figure supplement plan: if the provided paper(s) contain useful experiments, result plots, visual examples, model diagrams, or tables, extract or crop them for experiment/result/evidence slides.
- Multi-paper section rationale when needed, without presenting a separate mapping slide or table unless the user asks for one.
- Main theorem or concept per section.
- Definitions and assumptions to introduce.
- Proof sketches and backup proofs.
- Figures, TikZ diagrams, tables, or examples.
- Quality plan: list which script checks and which checklist areas will be used, and keep the default maximum at 3 refinement iterations unless the user asks otherwise.
- Experimental asset plan when experiments are present: which figures to crop or extract, which tables to crop as source-paper table images, and which multi-panel figures to split.
- Outline style selected from `references/reference-template-and-outline.md`.
- Title wording check: section, subsection, frame, and outline titles should name mathematics or narrative function, not the number of papers or the fact that papers are the source material.
- Hyperlink plan: assign a unique ASCII target to every outline entry and place the corresponding `\outlineanchor{target}` in the destination frame.
- Publications plan: list only the source papers used to generate the deck. Add a separate `References` plan only if external scholarly sources support claims beyond the source papers or the user asks for visible references.

Do not hide unresolved mathematical choices. If a theorem has unclear assumptions, source mismatch, or missing definitions, surface it explicitly.

## Page Budget

Plan slide counts before drafting.

For a one-paper seminar:

```text
Title: 1
Outline: 1
Background and motivation: 4-8, with image-forward frames governed by `background-introduction.md`
Problem setup and notation: 4-7
Main results: 5-8
Proof roadmap and key lemmas: 8-14
Examples, diagrams, or comparisons: 3-6
Experimental setup and results: 3-8 when experiments are central
Extensions, limitations, or open problems: 2-4
Publications and Thank You: 1-3
```

For each major theme in a multi-paper seminar:

```text
Motivation: 1-2
Model or setup: 1-3
Main theorem(s): 2-4
Proof idea or key tool: 2-5
Comparison or synthesis: 1-2
```

Adjust for audience and duration, but avoid collapsing a major theme into a single summary slide unless the user requested a concise deck.

## Background Introduction

When the deck needs problem background, historical context, founder or contributor images, mechanism visuals, application images, or generated conceptual visuals, load `background-introduction.md`.

Use `background-introduction.md` as the source of truth for visual search, download/generation, local bitmap-asset requirements, image-forward quotas, quality gates, attribution, and TikZ/mechanism supplements. This file only decides where the background section belongs in the seminar narrative.

Use 4-8 background and motivation slides for a full one-paper seminar unless the user requests a shorter talk. The default chain is:

```text
Big Picture -> Historical Origin -> Core Mechanism -> Classical Formulation -> Limitation -> This Paper's Question
```

Keep source-paper figures out of the background track; route paper figures, result plots, model-detail diagrams, and tables through `experimental-figures.md` or the relevant evidence workflow.

## Section Design

Use sections and subsections as a narrative scaffold.

Recommended single-paper outline:

```text
Background and Motivation
Problem Setup and Models
Main Results
Proof Strategy
Technical Ingredients
Experimental Evaluation or Numerical Evidence, when experiments are central
Discussion
```

Recommended two-paper outline:

```text
Theme or Paper Topic 1
Theme or Paper Topic 2
Experimental Evidence or Empirical Comparison, when experiments are central
Discussion
```

Recommended multi-paper outline:

```text
Common Background
Theme 1
Theme 2
Theme 3
Experimental Evidence or Benchmark Comparison, when experiments are central
Discussion
```

For multi-paper decks, title sections and frames by the mathematical object, model class, assumption regime, theorem type, proof technique, application setting, or narrative role, not by the number of input papers. Do not use titles like `Two Source Papers, One Measurement Form`, `Two Papers, One Model`, `The Source Papers`, or `Paper Overview`.

Choose titles from the source material itself: the actual shared object, model class, architecture, equation, assumption regime, target quantity, task, proof tool, theorem comparison, application setting, or empirical benchmark. Avoid generic placeholders such as `Common Model`, `Shared Principle`, or `Paper Comparison` unless they are made specific by the surrounding words.

When experiments, simulations, numerical examples, ablation studies, or empirical tables are central to the source paper, give them an explicit section or subsection. Do not bury central evidence as one figure slide after the conclusion. Place experimental sections after the relevant model, method, or theorem so the setup, metric, baselines, and parameter regime are already defined.

For purely theoretical papers, omit the experimental section and use examples, geometric interpretation, sharpness discussion, or open problems as the evidence/comparison layer instead.

Use `Discussion` as the default closing section title. Its content should follow the source material: synthesis and comparison for multi-paper decks, limitations when the paper states them, open problems only when supported by the source or requested by the user, and takeaways when the contribution is primarily constructive, algorithmic, or empirical. Do not invent open problems to fill the section.

Use `\subsection{...}` for local topics when the top navigation right half should display topic-level navigation. Keep subsection titles short enough for the header, and use `\subsection[Short]{Longer Topic}` or omit minor subsections when the right half would become crowded.

Insert transition outline frames before major sections for full seminar decks:

```text
Outline
Outline I
Outline II
...
```

These transition frames should reuse clickable outline targets.

## Slide Expansion Patterns

Use full mathematical pacing.

Canonical slide roles include motivation, historical/background, problem introduction, definition, example, assumption, theorem, proof roadmap, key lemma, proof sketch, comparison, experimental setup, experimental result, theme synthesis, backup proof, Publications, and Thank You. Use only the roles that serve the source material and requested talk length.

Background sequence:

```text
Problem context -> classical formulation -> limitation -> new question
```

Setup-to-result sequence:

```text
Core object and question -> setting/model/structure -> assumptions and regime -> target quantity or task -> method, construction, objective, or algorithm when relevant -> informal result -> formal statement -> interpretation or comparison
```

Use this as pacing, not as fixed slide titles. Introduce assumptions once at the point where they first matter; if the condition set is long, split it into an assumptions/regime slide and a formal-statement slide rather than repeating it. Specialize the middle steps to the paper: inverse problems may use measurement model, noise model, and recovery program; neural network theory may use architecture, loss, training dynamics, scaling regime, and generalization or approximation quantity; pure theory may use objects, hypotheses, invariants, and the resulting theorem.

Proof sequence:

```text
Proof roadmap -> key lemma 1 -> key lemma 2 -> main estimate -> conclusion
```

For multi-paper themes:

```text
Shared setup -> result A -> result B -> difference in assumptions -> difference in proof tool
```

Avoid replacing these sequences with one generic summary slide.

## Mathematical Content Retention

Preserve paper-level mathematical content.

Must keep when available:

- Core mathematical objects, domains, and target quantities.
- Formal problem setup: data, model, architecture, dynamics, operator, equation, objective, or task, as appropriate to the paper.
- Main definitions, assumptions, regimes, and scope restrictions needed to understand the results.
- Main theorem statements, propositions, corollaries, or guarantees with their assumptions and conclusions.
- Quantitative rates, bounds, sample or computational complexity, approximation/error estimates, convergence claims, stability claims, or threshold/phase-transition claims.
- Probability statements, randomness sources, failure probabilities, asymptotic regimes, or limiting processes when relevant.
- Key proof ingredients: structural conditions, named inequalities, concentration or comparison tools, geometric identities, approximation bounds, invariants, reductions, or problem-specific lemmas.
- Algorithm updates, pseudocode, estimator definitions, constructions, or implementation-relevant steps if the paper is algorithmic or constructive.

Split dense statements across slides rather than deleting assumptions. Put long calculations or secondary lemmas in backup slides only when the main deck already explains their role.

## Figures And Comparisons

If the paper has important figures, tables, experiments, or conceptual diagrams:

- Reuse the figure when available and legally/local-file appropriate.
- Redraw simple conceptual diagrams with TikZ when reuse is impractical.
- Convert narrative comparisons into compact tables when the paper compares methods, assumptions, sample complexity, or noise models. For source-paper experimental tables, use cropped table images through `experimental-figures.md`.

Every multi-paper deck should include at least one comparison or synthesis slide.

## Experimental Figures

When the paper contains experiments, numerical results, simulations, plots, ablation studies, empirical evaluations, or experimental tables, load `experimental-figures.md`.

Use `experimental-figures.md` as the source of truth for detection, figure/table inventory, asset extraction, cropped source-paper tables, panel splitting, layout rules, and quality checks. This file only decides whether experiments deserve their own section and where that section belongs in the seminar.

Default experiment sequence:

```text
Experimental Setup
Datasets and Metrics
Main Quantitative Results
Ablation Study
Robustness or Sensitivity
Experimental Takeaways
```

## Ending Frames

End with seminar-style closure:

- `Summary` or `Takeaways` when the paper contains a clear conclusion.
- `Open Problems` when the narrative is driven by conjectures, thresholds, or limitations.
- `Publications` for the source papers used to generate the deck; use `references/paper-organization-and-publications.md` for Publications and References-frame rules.
- `Thank You` as the final main-deck frame unless the user asks otherwise.

Do not use vague publication bullets such as `Papers on ...` when metadata can be extracted. Use full author, title, venue/preprint, and year for each source paper.
