# Math Beamer Review Checklist

Use this reference for read-only review, audit, validate, and visual-check tasks.

## Table Of Contents

- Review priorities
- Report format
- Mathematical correctness checks
- Slide design checks
- Compile and validation checks
- Severity rubric

## Review Priorities

Order findings by risk:

1. Mathematical correctness.
2. Missing assumptions or ambiguous quantifiers.
3. Undefined or inconsistent notation.
4. Proof gaps.
5. Compilation and reference failures.
6. Visual overflow and readability.
7. Reference template, title page, outline, and language-mode compliance.
8. Style and polish.

## Report Format

Use this format for each issue:

```markdown
### Issue N: [brief title]
- Location: [file line, slide title, or theorem name]
- Severity: Critical / Major / Minor
- Current: [quote or concise description]
- Problem: [why it is wrong or risky]
- Fix: [specific correction]
```

For a deck-level review, include:

```markdown
## Summary
- Overall status: Ready / Needs revision / Not ready
- Mathematical readiness: Ready / Needs revision / Not ready
- Compile status: Pass / Fail / Not run
- Visual/layout status: Pass / Needs revision / Not checked
- Highest-risk issue: [specific issue with slide/file reference when available]
- Blocking issues: [number of Critical and Major issues]
- Checks performed: [source review, theorem/assumption check, compile, validation script, PDF visual check, asset path check]
- Checks not performed: [skipped checks and reason]
- Suggested next step: [specific next action]
```

## Mathematical Correctness Checks

For each theorem or lemma:

- Are all assumptions stated?
- Are all variables defined with domains/types?
- Is the quantifier order correct?
- Is the conclusion exactly what the proof supports?
- If probability appears, is the randomness source explicit?
- If complexity appears, are the cost model and scaling variables explicit?
- If the result is cited, does the slide preserve the source theorem's conditions?

For each proof:

- Does every implication follow?
- Are invoked lemmas stated or cited clearly?
- Are assumptions used correctly?
- Are independence or conditioning claims valid?
- Are constants and asymptotic dependencies consistent?
- Are omitted cases acceptable for main slides and covered in backup?

For each definition:

- Is motivation provided before the formal definition?
- Is there a concrete example within two slides?
- Is the definition used later, or should it be removed?

For template selection, title page, and outline:

- Has the deck selected the correct template: the bundled reference 16:9 template by default, or the user-supplied/requested template when provided?
- When using the bundled reference template, does the deck preserve its visual structure instead of replacing it with another Beamer theme?
- If the user supplied or requested a different template or aspect ratio, does the deck follow that selected template instead of forcing bundled-reference visual details?
- When using the bundled reference template, does the deck use the reference 16:9 format?
- When using the bundled reference template, does the deck preserve the reference top navigation box: black left half with stacked section titles and solid blue right half, with subsection/topic navigation on content frames when subsections exist?
- After section, subsection, outline, or navigation changes, was the deck compiled twice so the `.nav` file is current?
- When using the bundled reference template, does the black left-half top navigation show every unstarred first-level `\section` in the deck?
- When using the bundled reference template, are top navigation labels short and readable, with no overlap, clipping, cross-column spill, or excessive header height?
- If mathematically precise section or subsection titles are long, does the deck use optional short navigation labels such as `\section[Short]{Long}` or `\subsection[Short]{Long}`?
- When using the bundled reference template, does the title page follow the reference pattern: title block, presenter, `Joint works with ...` in English mode or the corresponding Chinese collaboration line in Chinese mode, affiliation, venue/date?
- Does the title page use the user-specified presenter when provided, or ask/infer conservatively when the presenter is unclear?
- When using the bundled reference template, do first-level outline entries use the reference style: indexed marker plus blue title text?
- Are outline entries clickable when they correspond to sections, subsections, or frames?
- Do all outline hyperlinks have matching unique `\outlineanchor{...}` targets?
- For one paper, does the outline remove the paper-level `1` and directly list the paper's internal subtopics as indexed first-level entries?
- For two papers, does the outline use the reference two-section style, preferably named by themes when the papers share a story?
- For more than two papers, does the outline use a clean indexed top-level list organized by themes, not raw paper order?
- For multi-paper decks, is there a coherent internal section grouping behind the outline and section order?
- When multiple papers share one theme, does the deck include a comparison or synthesis slide explaining how their models, assumptions, guarantees, or proof techniques differ?
- If source papers are provided, does the deck include a `Publications` frame?
- Does `Publications` list only the source papers used to generate the deck?
- Are source papers cited with enough bibliographic metadata to identify them?
- For multi-paper decks, are Publications ordered by the final section order, chronological order, or another explicit mathematical rationale?
- Is a `References` frame omitted unless the user explicitly asked for external/background references?
- Does the deck follow the selected language mode: visible slide text is English by default for English or unspecified source material, even when the user prompt is Chinese; Chinese is used only when the source material is primarily Chinese or the user explicitly requests a Chinese deck or Chinese visible slide text?

For decks generated from papers:

- If the user did not request a short talk, is the deck a full seminar reconstruction rather than a 10-15 slide overview?
- Does the deck include background, motivation, problem setup, main results, proof roadmap, key lemmas or proof tools, comparisons or examples, and ending frames?
- Are the paper's central theorem statements, assumptions, optimization programs, measurement models, sample complexity, probability guarantees, thresholds, convergence rates, or algorithm updates preserved where relevant?
- Are central paper figures, algorithms, conceptual diagrams, and experimental tables handled appropriately: figures cropped or split, mechanisms reconstructed when useful, experimental tables inserted as source-paper table crops, and narrative comparisons converted into clear comparison tables when needed?
- Does the background section explain why the problem matters before introducing dense notation or theorem statements?
- For new full seminar decks, did Codex search for and then download or generate local bitmap background visuals unless the user forbade external/generated visuals or network/search access was unavailable?
- Are prepared visuals stored locally with stable paths that compile?
- Is there a local visual manifest or equivalent source/generation notes for each downloaded or generated background bitmap visual?
- If no background bitmap visuals were prepared, is there a concrete blocker rather than only an omitted step?
- Does a new full seminar deck include at least 3 suitable image-forward background/motivation frames with local `.png`, `.jpg`, `.jpeg`, or `.webp` assets inserted through `\includegraphics`, unless the user explicitly changed the task scope to text-only, TikZ-only, no visuals, or an extremely short deck?
- Are selected background images visually polished: high-resolution, non-watermarked, clear, relevant, and large enough to be a major design element?
- Do background images remain inside the content area rather than filling the whole slide or hiding the frame title, top navigation, or footer?
- Are background visuals externally sourced intuitive visuals or generated conceptual bitmap images rather than figures extracted from the source paper or cited papers? Are TikZ/reconstructed mechanisms treated as supplements rather than substitutes for the bitmap quota?
- If figures from the provided source paper are used, are they placed as experiment, result, model-detail, visual-example, or evidence supplements rather than background images?
- Are all paper-derived supplemental figures from the provided source paper(s), not cited papers or unrelated external papers?
- Are historical/founder visuals, application visuals, and mechanism diagrams relevant to the mathematical narrative rather than decorative?
- Are externally sourced background visuals recorded with source, license or permission context, and attribution?
- Are generated background visuals clearly conceptual and not presented as evidence, data, or real-person portraits?
- Are mechanism diagrams faithful to the paper's model, assumptions, and direction of implication?
- If the paper has experiments, are central experimental figures or tables included, faithfully extracted, cropped, split when needed, or inserted as source-paper table crops?
- Does each experimental figure/table slide state enough context: dataset or synthetic model, metric, baselines, parameter regime, and takeaway?
- Are experimental curves, data points, metrics, datasets, and visual examples taken from the source paper rather than invented?
- Are section and subsection titles derived from the paper's mathematical structure rather than generic summary labels?
- Do visible section, subsection, frame, and outline titles avoid meta wording about the number of source papers, such as `Two Source Papers, One Measurement Form`, `Two Papers, One Model`, `The Source Papers`, or `Paper Overview`?
- Does the deck include `Outline I`, `Outline II`, etc. before major sections for a full seminar deck?

## Slide Design Checks

Check:

- No overlays: `\pause`, `\onslide`, `\only`, `\uncover`.
- No `\tiny` for user-facing content.
- At most 2 displayed equations per slide.
- At most 5 new symbols per slide.
- At most 7 bullet items per slide.
- No theorem plus long proof on the same slide.
- No dense theorem hidden in an `alertblock` with overflow.
- Narrative tables are centered and readable; source-paper experimental tables are inserted as cropped table images.
- TikZ labels do not overlap curves, nodes, arrows, or each other.
- Full seminar decks should avoid a run of generic bullet-only slides when the paper contains formal statements, equations, algorithms, or figures that should be shown.
- Experimental figures are not full-page PDF screenshots unless no better extraction is practical.
- Experimental axes, legends, tick labels, colorbars, markers, and panel labels are readable.
- Multi-panel experimental figures are split when the full figure would be unreadable.
- Experimental tables are inserted as cropped source-paper table images, kept on one slide, and readable after resizing or rotation.
- Background visuals are not generic stock-like images disconnected from the mathematical object.
- Background visuals are not low-resolution, watermarked, cluttered, tiny, or aesthetically weak.
- Image-forward background frames use the visual as a major design element rather than a small decorative thumbnail.
- Image-forward background frames do not use `\paperwidth`, `\paperheight`, `\usebackgroundtemplate`, `plain`, or full-slide foreground image placement.
- Background visuals are not experimental plots, quantitative result panels, paper tables, paper screenshots, or figures extracted from the source paper or cited papers.
- Background and motivation frames are not empty, anchor-only, or still filled with template placeholders.
- Full seminar background and motivation frames include the required local downloaded/generated bitmap images, not only TikZ diagrams or text.
- Source-paper figures, when used, appear only on experiment, result, model-detail, visual-example, or evidence slides.
- Prepared visual assets are not broken links, remote-only URLs, or files outside the deck's deliverable folder.
- Founder or historical images are not used unless they are tied to a specific work, object, theorem, or research origin.
- Mechanism diagrams use readable labels and do not imply unsupported causal or algorithmic steps.
- In English mode, no Chinese characters appear in generated visible slide text, metadata, notes, or bibliography labels.
- In Chinese mode, use a Chinese-capable XeLaTeX setup such as `ctex` or `ctexbeamer`.
- Bundled-template top navigation text is readable on title, outline, and representative content frames; labels do not overlap, clip, crowd the center boundary, or make the header dominate the slide.

## Compile And Validation Checks

Run when possible:

```bash
xelatex -interaction=nonstopmode FILE.tex
xelatex -interaction=nonstopmode FILE.tex
```

If the deck uses a `.bib` database or `\bibliography{...}`:

```bash
xelatex -interaction=nonstopmode FILE.tex
bibtex FILE
xelatex -interaction=nonstopmode FILE.tex
xelatex -interaction=nonstopmode FILE.tex
```

Run the bundled validators described in `references/quality-standards.md` when available. Use them to catch deterministic issues such as forbidden overlays, missing graphics, unresolved outline anchors, duplicate hyperlink targets, aspect-ratio mismatches, `\tiny`, and common LaTeX log failures. Script output does not replace mathematical review, source-paper fidelity checks, or PDF visual inspection.

Inspect:

- `.log` for `Undefined control sequence`.
- `.log` for `Overfull \hbox` and `Overfull \vbox`.
- `.log` for undefined references or citations.
- `.log` for duplicate destinations or missing hyperlink targets.
- `.log` for missing graphics files.
- `.nav` section count against unstarred `\section` count in the `.tex` file when navigation appears incomplete.
- PDF page count.
- PDF aspect ratio. The default reference template is 16:9 unless the user requested otherwise.
- PDF visual rendering of theorem/proof slides.
- PDF visual rendering of the top navigation on title, outline, and representative content frames.

## Severity Rubric

Critical:

- False or unsupported theorem.
- Missing assumption that invalidates a theorem.
- Undefined symbol in a central formal statement.
- Proof proves a different claim.
- Compilation failure.
- Generated deck contains visible Chinese text while the selected language mode is English.
- Chinese-mode deck does not use a Chinese-capable LaTeX setup and fails or is likely to fail under XeLaTeX.

Major:

- Ambiguous quantifier order.
- Missing randomness source.
- Notation collision.
- Proof step omitted where it is essential for audience understanding.
- Formal slide too dense to read.
- Figure or equation overflow.
- Deck ignores the selected template: it uses a materially different visual structure without a supplied/requested template change, or forces bundled-reference visual details onto a user-supplied template.
- Title page uses the wrong default presenter, or when using the bundled English reference template, omits the `Joint works with` line.
- Outline pattern does not match the number of source papers.
- Multi-paper outline is a raw list of papers rather than a thematic framework.
- Multi-paper deck lacks coherent section grouping or comparison/synthesis slides where papers are grouped under the same theme.
- Multi-paper deck includes a visible mapping slide or grouping table even though the user did not explicitly ask for it.
- Visible titles describe the input papers rather than the mathematics, e.g. `Two Source Papers, One Measurement Form`, `Two Papers, One Model`, `Three Source Papers`, `The Source Papers`, or `Paper Overview`.
- Missing `Publications` frame when source papers were used.
- Publications frame has incomplete citations even though metadata is available in the source PDFs.
- Publications frame includes external/background references that were not source papers used to generate the deck.
- References frame is added even though the user did not ask for external/background references and no external scholarly claims require it.
- When using the bundled reference template, first-level outline entries are missing indexes or are not blue.
- Outline entries are not clickable even though they correspond to deck sections, subsections, or frames.
- Outline hyperlinks point to missing or duplicated targets.
- Paper-based deck is reduced to a short overview despite no user request for a short talk.
- Paper-based deck omits central theorem statements, assumptions, proof architecture, or key formulas needed to understand the result.
- Paper-based deck lacks problem setup or motivation and jumps directly from background to conclusions.
- Paper-based deck lacks a coherent background chain from motivation to classical formulation to this paper's question.
- Background or motivation section is present but empty, contains only placeholder text, or leaves `Background and Motivation` as a template shell.
- New deck makes no attempt to search for and download or generate relevant background bitmap visuals, despite external/generated visuals being allowed.
- New deck only proposes background visual searches but does not prepare usable local downloaded/generated bitmap assets and does not report a concrete blocker.
- Full seminar deck contains fewer than 3 suitable image-forward background or motivation frames with local bitmap images without an explicit user scope change to text-only, TikZ-only, no visuals, or an extremely short deck.
- Background images are visibly poor quality, irrelevant, watermarked, too small, or generic.
- Background images fill the whole slide, suppress normal Beamer navigation, or are inserted as full-page background templates instead of bounded content-area visuals.
- Prepared visual assets are missing from the project folder or fail during LaTeX compilation.
- Prepared background visuals lack source/generation notes or a local manifest.
- Background-image workflow uses source-paper figures or TikZ-only diagrams instead of external intuitive visuals or generated conceptual bitmap images for the required opening visual quota.
- Deck searches or uses figures from cited papers, related papers, or other external papers that the user did not provide as source papers.
- Background visuals are copied from restricted publisher sources without license or permission context.
- Background uses generated images as experimental evidence, quantitative results, or portraits of real people.
- Background mechanism diagrams misrepresent the model, assumptions, or logical direction.
- External background visuals lack source or attribution records.
- Paper-based deck omits central experiments or tables even though the paper's contribution depends on them.
- Experimental slide invents or changes data, curves, metrics, datasets, method names, or numerical values.
- Experimental figure is unreadable, clipped, or presented as a full-page screenshot when a cropped figure should be used.
- Experimental result is shown without setup context or takeaway.
- Full seminar deck lacks section transition outline frames.
- Deck uses a non-16:9 aspect ratio without user request or a supplied template.
- When using the bundled reference template, the top navigation box is missing or replaced by a materially different header.
- When using the bundled reference template, the black left-half top navigation omits one or more unstarred first-level sections after a two-pass compile.
- When using the bundled reference template, top navigation labels are visibly crowded, overlapping, clipped, spilling across columns, or consuming excessive vertical space.

Minor:

- Wording improvement.
- Slight notation clarity issue.
- Noncritical spacing issue.
- Optional citation improvement.
