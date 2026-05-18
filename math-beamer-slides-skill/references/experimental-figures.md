# Experimental Figures

Use this reference when a paper contains experiments, numerical results, simulations, empirical evaluation, plots, ablation studies, tables, visual examples, or algorithmic comparisons.

## Table Of Contents

- Core principle
- Detection
- Figure and table inventory
- Asset extraction
- Slide structure
- Layout rules
- Tables
- Quality checks

## Core Principle

Experimental figures are source evidence, not decoration. Preserve the paper's visual evidence when possible, keep it readable in Beamer, explain the setup before showing results, and attach a clear takeaway to every experimental figure.

Do not invent experimental curves, data points, metrics, datasets, or visual examples. Redraw experimental plots only when the source paper provides the underlying data or when the user explicitly asks for a schematic rather than a faithful result.

Use only figures and tables from the provided source paper(s) used to generate the deck. Do not search cited papers, related papers, benchmark papers, survey papers, or other external papers for supplemental experiment figures unless the user explicitly provides those papers as source material.

## Detection

Scan the paper for sections and terms such as:

- `Experiments`
- `Numerical Experiments`
- `Simulations`
- `Experimental Results`
- `Empirical Evaluation`
- `Ablation Study`
- `Robustness`
- `Sensitivity Analysis`
- `Datasets`
- `Implementation Details`

For each experimental item, capture:

- Figure or table number.
- Page number.
- Caption.
- Referencing paragraph.
- Dataset or synthetic model.
- Metrics and units.
- Baselines or compared methods.
- Parameter regime.
- Main conclusion.

## Figure And Table Inventory

Create an internal inventory before drafting experiment slides. The table below is illustrative; include as many rows as needed to cover the source-paper figures and tables that may support the talk.

Example inventory:

```markdown
| Item | Page | Type | Role | Deck use | Asset |
|---|---:|---|---|---|---|
| Fig. 3 | 8 | convergence plot | main result | include | figures/paper1-fig3-convergence.pdf |
| Fig. 4(a-d) | 9 | ablation panels | ablation | split | figures/paper1-fig4a.pdf; figures/paper1-fig4b.pdf |
| Table 2 | 10 | quantitative comparison | main table | crop | figures/paper1-table2-results.pdf |
```

Use only figures and tables that support the talk's mathematical or experimental story. Do not include every experimental artifact mechanically.

## Asset Extraction

Preferred asset order:

```text
cropped vector PDF -> cropped mixed PDF -> high-resolution PNG -> TikZ schematic for conceptual diagrams
```

Rules:

- Prefer cropping the figure region from the source PDF into a standalone `.pdf`. If the source figure is vector, the cropped PDF preserves vector quality.
- Do not use full-page PDF screenshots as Beamer figures.
- Use raster images only when the original figure is raster or vector extraction is impractical.
- Keep extracted assets under a local `figures/` directory with stable names, such as `figures/paper1-fig3-convergence.pdf`.
- For multi-panel figures, split panels when the full figure would make axes, legends, or labels unreadable.
- For conceptual diagrams, redraw with TikZ when that is clearer than a cropped paper figure.
- For experimental plots, do not redraw curves unless the source data is available.

## Slide Structure

Experiment sections should establish context before results.

Full experiment sequence:

```text
Experimental Setup
Datasets and Metrics
Main Quantitative Results
Ablation Study
Robustness or Sensitivity
Qualitative Examples
Experimental Takeaways
```

Compact sequence:

```text
Experimental Setup
Main Results
Takeaways
```

Skip an experiment section when the paper has no experiments. Do not invent experiments for a theoretical paper.

## Layout Rules

Rules:

- Default to one main experimental figure per slide.
- Use two figures on one slide only when they share the same question and both remain readable.
- Split four-panel or dense multi-panel figures across multiple slides.
- Do not include a full dense multi-panel figure on a main slide unless all axes, legends, labels, and panel captions remain readable.
- Split by columns when each column is a metric and the slide compares that metric across regimes.
- Split by rows when each row is an experimental setting and the slide explains the full behavior within that setting.
- Select representative panels for the main deck when only a subset is needed for the main claim.
- Place the full multi-panel figure in backup only when it is useful as a reference.
- Crop panels or panel groups into local assets with stable filenames.
- Preserve axis labels, legends, colorbars, marker meanings, dataset names, and metric units.
- Add a concise takeaway to every experimental figure slide.
- Do not paste a long paper caption verbatim. Summarize the caption for the talk.
- Do not use `\tiny` to force unreadable figures or captions onto one slide.

For reusable single-figure, two-panel, and multi-panel split frame patterns, see `assets/experimental-figure-layout-patterns.tex`.

## Tables

Prefer inserting a cropped source-paper table image instead of redrawing the table. Use a cropped vector or mixed PDF when possible; use a high-resolution PNG only when PDF extraction is impractical.

Rules:

- Preserve the source table's numeric values, units, metric names, method names, and notes exactly.
- Keep each experimental table on a single slide, regardless of size.
- For large tables, crop tightly, rotate or resize within the slide if necessary, but do not split the table across slides.
- Add slide-level emphasis or a short takeaway outside the table rather than editing the table image.

For a reusable cropped-table frame pattern, see `assets/experimental-figure-layout-patterns.tex`.

## Quality Checks

Before finalizing:

- Confirm every included experimental figure or table is from the source paper or is clearly a faithful redraw when redraw was explicitly required.
- Confirm no experimental curve, metric, dataset, or data point was invented.
- Confirm cropped figures do not include excessive page margins.
- Confirm axes, legends, tick labels, colorbars, and markers are readable in the compiled PDF.
- Confirm no important figure content is clipped.
- Confirm multi-panel figures are split when the full figure is unreadable.
- Confirm table crops are tight, readable, and kept on a single slide.
- Confirm all `\includegraphics` paths exist and compile.
- Confirm each experimental slide has setup context or a clear takeaway.
