# Reference Template And Outline Rules

Use this reference when creating a new deck, revising the title page, choosing the outline structure, or matching the local reference Beamer style.

## Table Of Contents

- Visual template
- New deck LaTeX defaults
- Top navigation box
- Title page
- Presenter and collaboration rules
- Clickable outline links
- Outline rules by paper count
- Paper organization and publications
- Language mode rules
- Template assets

## Visual Template

Use the bundled reference Beamer style by default when the user does not provide or request another template.

Default bundled reference style:

- Format: default Beamer 16:9 page ratio, `10pt`.
- Theme: Warsaw-like structure.
- Canvas: white.
- Header: reference top navigation box, with a black left half and a blue right half.
- Accent: restrained deep blue for title block, section structure, bullets, and frame title bars.
- Typography: Beamer default sans-serif; keep math readable.
- Footer: page number in the bottom-right as `current / total`.

Do not switch to a 4:3 layout or a materially different theme unless the user supplies or explicitly requests that template.

When the user supplies or requests a different template:

- Treat the supplied or requested template as the selected visual authority.
- Preserve its aspect ratio, theme, colors, header/footer, title-page style, navigation conventions, and typography unless the user asks to change them.
- Apply this reference's mathematical structure, outline organization, citation, language-mode, compile, and review rules without forcing bundled-reference visual details.
- Do not add the bundled black/blue top navigation, deep-blue accent system, bottom-right page-number style, or bundled title-page layout to a custom template unless requested.

Use bundled assets as the single source of truth for complete LaTeX templates when the bundled reference template is selected:

- English decks: `assets/reference-beamer-template.tex`.
- Chinese decks: `assets/chinese-beamer-template.tex`.

The English and Chinese bundled templates already include a compact `Publications` frame for source-paper publication entries.

Do not duplicate complete preambles, headline implementations, or full deck skeletons in this reference file.

## New Deck LaTeX Defaults

- Use XeLaTeX for compilation.
- Use the reference 16:9 format and `10pt` unless a supplied template or explicit user request requires otherwise.
- Prefer Beamer's `definition`, `theorem`, `lemma`, `corollary`, `example`, and `proof` environments for formal mathematical statements.
- Keep the `.tex` file as the source of truth for statements, diagrams, notation, and references.
- Add domain macros only when they reduce repetition or prevent notation drift.
- Keep detailed LaTeX boilerplate in `assets/`; keep this reference focused on selection rules and non-negotiable deck rules.

## Top Navigation Box

When using the bundled reference template, preserve the reference top navigation box and do not replace it with a plain title-only header.

Required behavior:

- The top navigation box appears at the top of every normal frame, including title and outline frames when sections are defined.
- The box spans the full page width.
- The left half is black or near-black.
- The right half is solid deep blue.
- The left half displays all first-level section titles stacked vertically, right-aligned or visually close to right-aligned.
- Noncurrent section labels should be muted gray; the active/current label may be white or brighter.
- The right half should stay visually clean. On title and outline frames it may be blank; on content frames it may show short subsection or local topic navigation.
- Use `\subsection{...}` for local topics when the right half should display topic navigation. Keep subsection titles short enough for the header.
- The height is dynamic: decks with more sections have a taller box, matching the reference PDFs.
- Keep the frame title bar below this top navigation box, not inside it.

Navigation completeness:

- The left half must show every unstarred first-level `\section` in the current part, not just the current section or the sections already visited.
- The blue right half may show only the current section's local subsections; it does not need to show every subsection in the deck.
- Beamer's navigation bar is populated from the `.nav` file. After adding, deleting, renaming, or reordering sections/subsections, run XeLaTeX twice before judging the navigation. If a preview shows only part of the section list, first suspect a stale or first-pass `.nav` file.
- If the `.tex` section list and compiled navigation disagree after two runs, clean stale auxiliary files such as `.aux`, `.nav`, `.snm`, `.toc`, and `.out`, then compile twice again.
- Do not accept a final PDF where the left top navigation omits an unstarred first-level section from the deck.

Navigation fit constraints:

- Treat the top navigation box as a compact status indicator, not a full table of contents.
- Prefer 3-5 first-level sections for a normal seminar deck. Use more than 7 only when every section label is very short.
- Section labels shown in the top navigation should fit on one line in the black half. As a working budget, keep navigation labels at or under about 24 ASCII characters or 12 CJK characters.
- If a precise section title needs to be longer, use Beamer's optional short title: `\section[Short Label]{Longer Precise Mathematical Title}`. The outline and frame titles may carry the longer wording; the header should carry the short label.
- Subsection labels shown in the blue half should be even shorter, about 18 ASCII characters or 8 CJK characters, with at most 2-4 local topics per section. Use `\subsection[Short]{Longer Local Topic}` when needed.
- Do not place full paper titles, citation strings, frame titles, paper-count wording, or every local subtopic in the top navigation.
- If the compiled PDF shows crowded, overlapping, clipped, or vertically dominant navigation, fix it by shortening optional section/subsection titles, merging adjacent sections, reducing top-level sections, or leaving the right half blank on crowded sections. Do not solve navigation crowding with `\tiny`, negative spacing, or a materially different header unless the user requests a template change.

Use the implementation already bundled in `assets/reference-beamer-template.tex` or `assets/chinese-beamer-template.tex`. When using a custom template, preserve that template's header and navigation system instead of importing this top navigation box unless requested.

## Title Page

When using the bundled reference template, the title page should follow this reference structure:

1. Large centered title block.
2. Presenter line.
3. Second line beginning with `Joint works with`.
4. Affiliation block.
5. Venue and date.

Use this field pattern in English mode:

```latex
\title[<Short Running Title>]{<Full Talk Title>}
\author{<Presenter>\\{\small Joint works with <Collaborators>}}
\institute{%
  <Department or School>\\
  <Institution>\\
  <email@example.edu>}
\date{<Venue>\\<Month Day, Year>}
```

Use this field pattern in Chinese mode:

```latex
\title[<短标题>]{<中文报告题目>}
\author{<报告人>\\{\small 合作工作：<合作者>}}
\institute{<学院或系>\\<学校>\\<email@example.edu>}
\date{<报告地点>\\<日期>}
```

Keep the visible title page text in the selected language mode. Default is English; Chinese is allowed only when triggered by Chinese source material or an explicit user request.

## Presenter And Collaboration Rules

- If the user specifies a presenter/author, use the specified name and do not override it.
- Otherwise infer the corresponding author only for author-presented research talks.
- For reading groups, course talks, defenses by a different speaker, or unclear contexts, ask before finalizing the title page.
- Collaborators: all other paper authors, ideally formatted as `Prof. A, Dr. B, and C` only when titles are known from the source or user.
- If there are multiple corresponding authors, choose the first corresponding author unless the user specifies otherwise.
- If the corresponding author cannot be identified, ask before finalizing. If the task must proceed immediately, use the first author and report the assumption.
- When using the bundled English reference template, the second title-page line must begin with `Joint works with`.
- When using a custom template, preserve its title-page layout while still including presenter, collaborators when applicable, affiliation, and date/venue if the template supports those fields.
- For a single-author paper, omit the collaboration line. Do not invent collaborators.

## Clickable Outline Links

Outline entries must be clickable whenever they correspond to a section, subsection, or frame.

When using the bundled reference template, use these bundled macros:

```latex
\outlineitemlink{target}{Title}
\outlinesubitemlink{target}{Title}
\outlineanchor{target}
```

Bundled-reference rules:

- Use `\outlineitemlink{target}{Title}` for first-level outline entries with an indexed marker and blue text.
- Use `\outlinesubitemlink{target}{Title}` for nested outline items that jump to a specific frame.
- Place `\outlineanchor{target}` near the beginning of the destination frame.
- Use plain `\outlineitem{Title}` only for non-clickable placeholder entries that intentionally have no destination.

General rules:

- Use stable ASCII target names: `sec-...` for section-level jumps and `frame-...` for frame-level jumps.
- Keep target names unique. Do not use spaces, raw paper titles, punctuation-heavy strings, or non-ASCII characters.
- When using a custom template, keep outline entries clickable using the template's hyperlink conventions or define small compatible link/anchor macros only if they do not conflict with the supplied template.

Destination pattern:

```latex
\section{<Short Mathematical Theme>}

\begin{frame}{<Background or Setup Title>}
\outlineanchor{sec-main-theme}
\outlineanchor{frame-main-theme-background}
...
\end{frame}
```

## Outline Rules By Paper Count

Determine the number of source papers before drafting the outline. For multiple source papers, infer internal section groupings and use theme names for the outline whenever possible.

Do not expose paper count or source-material mechanics in visible titles. Section, subsection, frame, and outline titles should name the mathematics, model, theorem, mechanism, limitation, or narrative role. Avoid titles such as `Two Source Papers, One Measurement Form`, `Two Papers, One Model`, `Three Source Papers`, `The Source Papers`, `Paper Overview`, `Source Paper Comparison`, or similar wording.

### One Paper

Use the one-paper outline structure: remove the paper-level number `1` and directly list the paper's internal subtopics as first-level entries, not a numbered wrapper around the paper title. When using the bundled reference template, these first-level entries should use the indexed blue reference style.

Pattern:

```latex
\begin{frame}{Outline}
\begin{enumerate}
  \outlineitemlink{frame-background-motivation}{Background and Motivation}
  \outlineitemlink{frame-problem-setting}{Problem Setting}
  \outlineitemlink{frame-main-results}{Main Results}
  \outlineitemlink{frame-proof-ideas}{Proof Ideas}
  \outlineitemlink{frame-discussion}{Discussion}
\end{enumerate}
\end{frame}
```

Customize the subtopics from the actual paper. Prefer 4-6 subtopics.

### Two Papers

Use a two-section outline structure. If the two papers naturally correspond to two distinct topics, one top-level entry may correspond to each paper. If they share a research story, name the entries by theme instead of by paper title. When using the bundled reference template, use its two-section outline styling.

Pattern:

```latex
\begin{frame}{Outline}
\begin{enumerate}
  \outlineitemlink{sec-theme-one}{<Theme 1>}
    \begin{itemize}
      \outlinesubitemlink{frame-theme-one-background}{Background}
      \outlinesubitemlink{frame-theme-one-problem}{Problem Setting}
      \outlinesubitemlink{frame-theme-one-results}{Main Results}
      \outlinesubitemlink{frame-theme-one-proof}{Proof Ideas}
    \end{itemize}

  \outlineitemlink{sec-theme-two}{<Theme 2>}
    \begin{itemize}
      \outlinesubitemlink{frame-theme-two-motivation}{Motivation}
      \outlinesubitemlink{frame-theme-two-technique}{Main Technique}
      \outlinesubitemlink{frame-theme-two-results}{Main Results}
      \outlinesubitemlink{frame-theme-two-discussion}{Discussion}
    \end{itemize}
\end{enumerate}
\end{frame}
```

Use the papers' actual contributions to name the subtopics. Keep both papers balanced unless the user says one is primary.

### More Than Two Papers

Use a multi-section outline structure: a clean top-level list only, no nested subtopics on the main outline slide. The top-level items should be themes, not a mechanical list of papers. When using the bundled reference template, use its indexed blue top-level outline styling.

Pattern:

```latex
\begin{frame}{Outline}
\begin{enumerate}
  \outlineitemlink{sec-theme-one}{<Theme 1>}
  \outlineitemlink{sec-theme-two}{<Theme 2>}
  \outlineitemlink{sec-theme-three}{<Theme 3>}
  \outlineitemlink{sec-theme-four}{<Theme 4>}
\end{enumerate}
\end{frame}
```

Use 4-7 top-level items. Group related papers by mathematical object, model class, assumption regime, theorem type, method family, proof technique, application area, empirical benchmark, or a mathematically meaningful chronology.

## Paper Organization And Publications

For multi-paper thematic grouping, internal section grouping, section transition frames, Publications frames, and References-frame rules, load `references/paper-organization-and-publications.md`.

Keep this file focused on the Beamer template, title page, clickable outline mechanics, outline shape, and language mode. Use the paper organization reference for content grouping and publication-list rules.

## Language Mode Rules

Default visible slide language is English, regardless of the user's conversation language:

- For English papers or unspecified language requests, all visible deck content should be English.
- Translate non-English paper titles, venues, affiliations, section names, and captions into English when generating an English deck.
- Do not emit Chinese characters in slide titles, body text, outline frames, notes, or bibliography labels in English mode.
- A Chinese user prompt does not by itself request Chinese slide text. If the user asks in Chinese but does not specify slide language, respond to the user in Chinese when useful, but keep visible slide text in English.

Switch to Chinese mode when:

- the provided paper/source material is Chinese or primarily Chinese;
- the user explicitly requests a Chinese Beamer deck;
- the user explicitly requests Chinese visible slide text, Chinese slides, or Chinese title/outline wording.

In Chinese mode:

- Use Chinese for visible slide text unless the source term is conventionally English.
- Keep mathematical notation unchanged.
- Use XeLaTeX with a Chinese-capable setup such as `ctex` or `ctexbeamer`.
- Start from `assets/chinese-beamer-template.tex`.
- Translate the title-page collaboration line naturally; prefer `合作工作：<合作者>` unless the user asks to keep the English phrase `Joint works with`.
- Use Chinese outline labels such as `报告提纲` or `目录` when appropriate.
- Preserve the same reference visual style, outline structure, paper-count rules, and mathematical rigor standards.

Local file paths may contain non-English characters, but file paths should not appear in visible slides unless the user explicitly asks.

## Template Assets

Use bundled assets as the source of truth for default templates and reusable support files:

- Bundled English decks: `assets/reference-beamer-template.tex`.
- Bundled Chinese decks: `assets/chinese-beamer-template.tex`.
- Deck manifest and visual-source notes: `assets/deck-manifest-template.md`.

When the user supplies a custom template, keep that supplied template as the LaTeX source of truth and use bundled assets only for compatible auxiliary patterns, manifest notes, or examples.

This reference file may include small local snippets for title-page fields, outline structure, section transitions, and publications grouping. Do not paste or maintain complete preambles, headline implementations, or full deck skeletons here.
