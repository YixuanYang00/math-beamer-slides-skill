# Background Introduction

Use this reference when drafting the background or motivation opening of a mathematical Beamer deck. It governs narrative structure, visual sourcing, mandatory visual search, download, and generation, background bitmap-image quotas, image quality checks, attribution, historical/founder visuals, mechanism diagrams, application visuals, and conceptual generated images.

## Table Of Contents

- Purpose
- Default opening structure
- Empty background guard
- Visual sourcing priority
- Mandatory visual search, download, and generation
- Background image quota
- Image quality gate
- Historical and founder visuals
- Generated conceptual visuals
- Mechanism visuals
- Attribution and slide integration
- Red flags

## Purpose

The background section should prepare the audience to understand the paper's main question before notation becomes dense. It should answer:

- Why is this problem mathematically or scientifically important?
- What classical object, mechanism, or limitation motivates the paper?
- Which earlier work or community context makes the new result meaningful?
- What visual anchor helps the audience remember the problem?

Do not turn background into a generic literature survey. Use it to establish the narrative path from field motivation to this paper's entry point.

## Default Opening Structure

For a full seminar deck, use 4-8 background and motivation slides unless the user requests a shorter talk. Several of these slides must be image-forward; see `Background Image Quota`.

Recommended sequence:

```text
Big Picture
Historical Origin or Foundational Work
Core Mechanism or Model
Classical Formulation
Limitation or Open Problem
This Paper's Entry Point
```

Concrete slide roles:

- `Why This Problem Matters`: application, scientific motivation, or conceptual phenomenon.
- `Historical Roots`: founder, foundational paper, milestone timeline, or key classical theorem.
- `Classical Formulation`: equations, pipeline, or problem diagram.
- `Core Mechanism`: mechanism diagram or geometric interpretation.
- `What Existing Theory Cannot Explain`: limitation, counterexample, gap, or comparison.
- `This Paper's Question`: the new mathematical question or model, stated before the main theorem.

When the source paper's introduction already has a strong problem chain, preserve that chain. Use external visuals only to clarify or anchor the chain, not to replace it.

## Empty Background Guard

Do not emit an empty `Background`, `Motivation`, or `Background and Motivation` frame, and do not leave template text such as `Replace this`, `TODO`, `<...>`, or Chinese placeholder text in a generated deck.

Every background or motivation frame should contain at least one of the following:

- a concrete claim, question, limitation, historical fact, application context, or mechanism statement tied to the source material;
- a local visual, generated conceptual visual, or TikZ/mechanism diagram with a short mathematical caption;
- a minimal equation, model sketch, or comparison that prepares a later definition or theorem.

If the available paper, notes, or topic are not enough to fill the background section, reread the abstract, introduction, conclusion, and bibliography context first. If the background still cannot be drafted responsibly, stop and ask for the missing source material or permission to create a topic-level background. Do not finalize a skeleton with a blank background page.

## Visual Sourcing Priority

Use this priority order for background visuals:

1. Application images, historical/context images, or intuitive concept images.
2. Portraits of foundational people when they are relevant.
3. Educational or technical mechanism diagrams from reputable pages, such as university pages, project pages, documentation, or Wikimedia-style repositories.
4. Generated conceptual bitmap images for background or motivation visuals, especially when an abstract mathematical idea needs a stronger visual anchor.
5. TikZ, LaTeX, or vector reconstruction of the mathematical mechanism, especially when precision, labels, variables, or model faithfulness matter.

If downloading or using external images, record the source URL, paper citation or page, license if visible, and intended slide.

Do not use source-paper figures as background or motivation images. In mathematical papers, those figures are usually evidence, results, model details, or visual examples, not broad-context visuals. Background and motivation visuals should prioritize real-world application or context images, historical/context images, open-license educational mechanism diagrams, and generated conceptual bitmap visuals. TikZ/vector reconstructions may supplement the narrative, but they do not count toward the required downloaded/generated background bitmap-image quota.

Figures from the provided source paper(s) may still be inspected and extracted for experiment, result, model-detail, visual-example, or evidence slides. Route them through `experimental-figures.md` or the paper-evidence workflow, not the background-image workflow.

Do not download or screenshot publisher-hosted paper figures for background slides unless reuse rights are explicit for the intended presentation setting and recorded in the visual manifest. When such a figure contains a useful mechanism idea, redraw the idea as a new TikZ schematic or generate a new conceptual bitmap illustration, for example with GPT image when configured.

## Mandatory Visual Search, Download, And Generation

For new full decks from papers, notes, or a topic, perform a web image search and prepare relevant visuals for the background and motivation section by downloading or generating local bitmap image assets unless the user explicitly forbids external/generated visuals or network/search access is unavailable. Do not treat a written visual plan, a TikZ-only reconstruction, or a statement that no files are needed as completion for a full deck.

For short decks, quick edits, compile fixes, or text-only requests, do not let visual-asset preparation expand the task unnecessarily. Report skipped visual work as a scope decision when relevant.

Search broadly enough to find polished visuals. Use at least 5 targeted search queries across at least 3 categories below when they are relevant:

- application domain;
- canonical mechanism;
- historical context;
- foundational person;
- educational visualization;
- conceptual metaphor for the mathematical structure.

Search for at least these categories when relevant:

- Foundational people or historical context named in the paper introduction or bibliography.
- Canonical mechanism diagrams for the method, model, or scientific process.
- Application-domain images that make the problem concrete.
- Educational visuals or project-page diagrams.
- Public-domain or open-license images from repositories such as Wikimedia Commons.

Download only selected assets that are likely to be used. Do not bulk-download unrelated images. Store assets in a deck-local folder such as:

```text
figures/background/
assets/images/
```

Use stable ASCII filenames:

```text
foundational-person-portrait.jpg
canonical-mechanism-diagram.png
abstract-structure-concept.jpg
```

For each downloaded or generated visual, keep manifest notes with:

- original URL;
- author or institution if visible;
- license or permission context if visible;
- date accessed when useful;
- generation model or tool when generated;
- prompt summary when generated;
- conceptual-use label when generated;
- intended slide title or role.

Keep those notes in a small deck-local manifest such as:

```text
figures/background/sources.md
assets/images/sources.md
```

The manifest should include only visuals that were actually downloaded, generated, cropped from source papers, or reconstructed for the deck. It should not list candidate images that were merely considered and rejected. For the background quota, record the downloaded or generated bitmap file paths explicitly; a single manifest row saying that visuals are embedded as TikZ is not sufficient.

When the deck is compiled, all prepared image paths must resolve locally. If a searched image is useful but not legally safe to reuse, do not download it for slide use; generate a conceptual bitmap replacement or use a different reusable source. Redrawing with TikZ is still useful for mathematical precision, but it does not satisfy the required bitmap-image quota for a full seminar deck.

Completion criteria for this gate:

- For a full seminar deck, at least 3 suitable background or motivation bitmap visuals (`.png`, `.jpg`, `.jpeg`, or `.webp`) have been downloaded or generated as local assets and are used or queued for image-forward background frames through `\includegraphics`; or
- The user explicitly changed the task scope to text-only, no visuals, or an extremely short deck where background frames do not fit.

Network/search failure does not waive the quota by itself; generate conceptual bitmap visuals when external images are unavailable or not reusable. Image-generation failure must be reported as a blocker if it prevents meeting the quota. TikZ, vector mechanism diagrams, or other local reconstructions may supplement the opening but cannot satisfy the background bitmap-image quota unless the user explicitly asks for TikZ-only, text-only, no visuals, or a short skeleton.

If neither condition is met, the deck is not ready to finalize. Search again, generate compliant conceptual bitmap visuals, or ask the user to change the visual scope.

## Background Image Quota

Every new full seminar deck must include at least 3 image-forward background or motivation frames with local downloaded or generated bitmap images unless the user explicitly changes the task scope to text-only, TikZ-only, no visuals, or an extremely short deck where background frames do not fit.

Use this quota:

- Full seminar decks: at least 3 image-forward background or motivation frames with `.png`, `.jpg`, `.jpeg`, or `.webp` assets inserted through `\includegraphics`.
- Short decks or quick edits: use visuals only when they directly serve the requested scope.

An image-forward frame means the visual is a major design element, not a thumbnail. The bitmap image should occupy at least about 40% of the content area, or be the main visual focus of a two-column layout. TikZ and vector diagrams can appear on these slides, but they do not replace the required bitmap image for quota purposes.

Source-paper experiment/result figures and TikZ-only diagrams do not count toward this background quota. They may enrich experiment, result, model-detail, visual-example, evidence, or mechanism slides, but they do not replace intuitive downloaded/generated background bitmap visuals.

Recommended image-forward background frames for full seminar decks:

```text
Why This Problem Matters
Application Context
Historical Roots
Core Mechanism
From Classical Model To New Question
```

Do not add image-only decoration. Each image-forward background slide must connect to a claim, model, equation, historical origin, or application context.

## Image Quality Gate

Before selecting a background image, reject low-quality candidates:

- low resolution, blurry, pixelated, or heavily compressed;
- visible watermark, advertising mark, UI chrome, or stock-photo overlay;
- generic stock imagery that could fit any talk;
- cluttered infographic or screenshot with unreadable labels;
- irrelevant decorative image that does not clarify the mathematical story;
- inconsistent visual style across the opening section;
- image too small to be legible in a 16:9 Beamer frame.

Prefer images with:

- long side at least 1200 px when raster, preferably 1600 px or higher;
- clean composition and strong contrast;
- enough open space for a short caption or equation when needed;
- direct relevance to the problem, mechanism, application, or historical origin;
- permissive license or clearly appropriate source context.

If search results are not visually strong enough, generate a polished conceptual bitmap image instead of using mediocre images. Use a TikZ mechanism diagram only as a supplement when precise labels or formulas are needed. Generated visuals should have a coherent style across the background section and should be labeled as conceptual.

When using generated conceptual bitmap visuals to meet the quota, write prompts that specify a clean academic presentation style, restrained color palette, high resolution, and no text embedded in the image unless the text is intentionally part of a simple diagram.

## Historical And Founder Visuals

Use historical figures or founder portraits only when they materially clarify the background. Prefer:

- Wikimedia Commons public-domain or open-license portraits.
- Official institutional pages.
- Author homepages or memorial pages.
- Citation or timeline snippets when portraits are not appropriate.

Do not generate fake portraits of real people. If a real person's image is needed and no suitable licensed image is available, use a citation, timeline, or abstract mechanism diagram instead.

Historical slides should connect the person or foundational work to the mathematical object used later. Avoid decorative biographies.

## Generated Conceptual Visuals

Generated images are allowed only for conceptual background or atmosphere, such as:

- A stylized compressed sensing pipeline.
- A high-level neural network mechanism concept.
- A non-data illustration of sparse structure, low-rank structure, sampling, masking, or noise.

When generating background or motivation visuals, use a high-quality image-generation model available in the environment, such as GPT image, when configured. Keep the generated asset local to the deck and record it in the visual manifest.

Generated images must not be used as:

- Experimental evidence.
- Replacements for paper plots, tables, datasets, or quantitative results.
- Real-person portraits.
- Images implying a real lab result, or real benchmark.

If a generated image is used, keep the slide mathematically grounded with equations, labels, or a short model statement. The generated image should support orientation, not carry the claim.

## Mechanism Visuals

Mechanism visuals should explain the central process, structure, or geometry behind the paper's question. Choose the visual form by slide role:

- For background or motivation frames, use real-world context images, open-license educational diagrams, or generated conceptual bitmap visuals when they provide a strong visual anchor for the mechanism.
- Use GPT image, when configured, to generate new conceptual mechanism visuals such as sampling, masking, noise, propagation, geometric constraints, or abstract structure. Keep them clearly conceptual and record them in the visual manifest.
- Use TikZ, LaTeX, or vector reconstruction when the slide needs precise labels, variables, arrows, operators, feasible sets, cones, graphs, signal models, or proof-dependency structure. These reconstructions do not satisfy the full-seminar background bitmap-image quota by themselves.
- Use external educational or technical mechanism diagrams only when they are visually clean, reusable, and not extracted from papers.
- If the source paper has a useful mechanism figure, use it only on a model-detail, visual-example, or evidence slide; do not count it toward the background-image quota.
- Use a table or two-column comparison when the mechanism is best explained as prior limitation versus new capability.

Mechanism visuals must be faithful to the paper's model. Do not add arrows, causal claims, variables, regimes, or visual implications that the paper does not support. Generated visuals may simplify the idea for orientation, but they must not imply experimental evidence, real data, or a benchmark result.

## Attribution And Slide Integration

Every externally sourced background visual should have a small attribution line on the slide or in a final image credits note:

```latex
{\scriptsize Source: Author, venue/year, URL or license}
```

For source-paper supplemental figures used outside the background quota, use a concise caption:

```latex
{\scriptsize Adapted from Smith--Zhang (2024), Fig. 2}
```

For generated conceptual images, label them as conceptual:

```latex
{\scriptsize Conceptual illustration generated for this talk}
```

Place visuals next to a specific mathematical claim, question, or model. Do not use full-slide decorative images for background or motivation slides.

## Beamer Background Frame Integration

Image-forward background and motivation frames should remain normal Beamer frames. Do not make the background image occupy the whole slide.

Default rules for the bundled reference template:

- Do not use `\begin{frame}[plain]` for ordinary background or motivation slides. `plain` suppresses the headline and footline, so the top navigation box and page number disappear.
- Do not use `noframenumbering` on background or motivation slides unless the frame is intentionally outside the talk count.
- Keep normal slide chrome visible: headline, frame title, and bottom-right page number.
- Do not place an image at `width=\paperwidth`, `height=\paperheight`, or both. That fills the whole physical page and leaves no room for the template navigation, frame title, or footer.
- Do not use `\usebackgroundtemplate` for background or motivation image quota frames.
- Prefer content-area image layouts: two columns, a large image panel, or a bounded visual area using `width=\linewidth` and `height=.45\textheight` to `.62\textheight` with `keepaspectratio`.
- Leave visible margins around the image. The image should feel large enough to anchor the slide but should not become the slide canvas.

Good normal image-forward pattern:

```latex
\begin{frame}{Why This Problem Matters}
\begin{columns}[T,onlytextwidth]
\column{0.48\textwidth}
\begin{itemize}
  \item <claim tied to the visual>.
  \item <mathematical question introduced by the claim>.
\end{itemize}

\column{0.48\textwidth}
\centering
\includegraphics[width=\linewidth,height=.55\textheight,keepaspectratio]{figures/background/<image>.png}

{\scriptsize Source: <source or conceptual label>.}
\end{columns}
\end{frame}
```

Use `plain` only for intentional title, divider, or closing frames that are not counted as background/motivation image quota frames, and report that the frame intentionally suppresses navigation and page numbering if that choice could surprise the user.

## Red Flags

Treat these as major issues in review:

- Background jumps directly to the theorem with no motivation or problem context.
- Background or motivation frames are empty, contain only an anchor, or still contain template placeholder text.
- A full seminar deck has no downloaded or generated background bitmap images and relies only on TikZ or text for the opening visuals.
- A background or motivation image fills the whole slide, uses `\paperwidth` or `\paperheight`, uses `\usebackgroundtemplate`, or suppresses the normal Beamer navigation chrome.
- Background uses generic stock-like visuals unrelated to the paper's mathematical object.
- A founder/person image is decorative and not tied to the mathematical narrative.
- A generated visual is presented as evidence, data, or a real experimental result.
- A mechanism diagram changes the model, assumptions, or causal interpretation.
- External visuals lack source or attribution records.
