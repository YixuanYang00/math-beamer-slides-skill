# Paper Organization And Publications

Use this reference when organizing decks from multiple source papers, deciding internal thematic groupings, adding section transition frames, or creating `Publications` and optional `References` frames.

## Table Of Contents

- Multi-paper thematic framework
- Internal section grouping
- Section transition frames
- Publications

## Multi-Paper Thematic Framework

For multiple source papers, build the deck around a mathematical narrative rather than a file list.

Workflow:

1. Extract each paper's core objects, assumptions, main theorem, proof technique, and application.
2. Cluster papers by shared mathematical object, model class, assumption regime, theorem type, proof technique, algorithmic idea, application setting, empirical benchmark, strengthening/generalization relationship, or mathematically meaningful chronology.
3. Name outline sections by themes.
4. Inside each theme, mention the relevant papers and explain their roles.
5. Add comparison slides when multiple papers address the same question.
6. End with a `Discussion` layer: what the papers collectively establish, how their assumptions or guarantees differ, and which limitations or open questions are supported by the sources.

## Internal Section Grouping

Before writing the outline or Beamer sections for multiple papers, decide an internal grouping of papers by mathematical theme or section. This grouping guides section titles and frame order, but it should not appear as a visible mapping slide, table, or default planning artifact unless the user explicitly asks for it.

Use this only as an internal working structure:

```markdown
| Theme | Source papers | Shared object or question | Distinguishing contribution | Frames |
|---|---|---|---|---|
| <Theme 1> | Paper A; Paper B | same object, regime, task, or comparison axis | stronger guarantee, weaker assumptions, different proof tool, or complementary evidence | setup, theorem, proof idea, comparison |
| <Theme 2> | Paper C | related construction, algorithm, application, or limiting case | extension, counterpoint, empirical evidence, or boundary case | motivation, result, evidence, discussion |
```

Rules:

- Prefer 3-5 themes for a normal seminar talk.
- Merge papers into the same theme when they share a mathematical object, model class, assumption regime, proof technique, theorem type, algorithmic idea, application, or empirical benchmark.
- Split papers into different themes when their mathematical objects or guarantees would confuse the audience if presented together.
- Use short theme titles in `\section{...}` so the top navigation box stays readable. If a longer visible title is mathematically useful, use a short optional navigation title such as `\section[Short Theme]{Longer Precise Theme Title}`.
- Use full paper titles only inside content frames, comparison frames, and the Publications frame.
- Include at least one comparison or synthesis slide when two or more papers appear under the same theme.

Section-title guidance:

- Choose titles from the source material itself: the actual object, model, assumption regime, theorem type, proof tool, construction, application setting, empirical benchmark, or discussion role.
- Prefer specific mathematical nouns over generic placeholders such as `Common Model`, `Shared Principle`, `Paper Comparison`, or `Main Method`.
- Use `Discussion` as the default closing section title; inside it, use frame titles that name the actual synthesis, limitation, comparison axis, or supported open question.

Avoid section and frame titles:

- `Paper 1`
- `Paper 2`
- `Two Source Papers, One Measurement Form`
- `Two Papers, One Model`
- `Three Source Papers`
- `The Source Papers`
- `Paper Overview`
- raw filenames
- paper-count or source-count wording
- full paper titles when they are too long for the top navigation box

Suggested multi-paper frame sequence:

```text
Title
Outline
Common motivation or background
Theme 1: setup, result, and proof idea
Theme 2: setup, result, and proof idea
Theme 3: complementary result, method, evidence, or application
Discussion: comparison, synthesis, limitations, or supported open questions
Publications
Thank You
```

## Section Transition Frames

After the main outline, insert section transition frames where useful:

- For full seminar decks, use `Outline I`, `Outline II`, etc. before major sections.
- For one or two papers, use `Outline I`, `Outline II`, etc., mirroring the reference style.
- Repeat the outline and let the current section context be clear from the header/navigation.
- Keep `Outline I`, `Outline II`, etc. clickable; reuse the same hyperlink targets as the main outline.
- Do not overuse transition frames in short talks under 15 minutes.

Example:

```latex
\begin{frame}{Outline I}
\begin{enumerate}
  \outlineitemlink{sec-current-major-topic}{<Current Major Topic>}
    \begin{itemize}
      \outlinesubitemlink{frame-current-subtopic-one}{<Subtopic 1>}
      \outlinesubitemlink{frame-current-subtopic-two}{<Subtopic 2>}
      \outlinesubitemlink{frame-current-subtopic-three}{<Subtopic 3>}
    \end{itemize}
\end{enumerate}
\end{frame}
```

## Publications

Include a `Publications` frame by default when source papers are provided.

Place `Publications` near the end of the main deck, before `Thank You`, appendices, or backup slides. If the deck ends with a `Discussion` section, put `Publications` after that content unless the user asks otherwise.

Definition:

- `Publications` means the source papers used to generate the talk.
- Do not include external background papers, related works, or broad literature in `Publications` unless they were also source papers used for generation.
- Do not add a `References` frame by default.
- Add a separate `References` frame only if the user explicitly asks for external/background references, a bibliography beyond the source papers, or external scholarly sources are used for mathematical claims beyond the source papers.

Required content:

- Source papers used to build the talk.
- DOI, arXiv identifier, journal/conference, and year when available.
- If bibliographic metadata is incomplete, use the best available citation and report the missing fields to the user.
- For multi-paper decks, order source papers by the final section order unless chronological order is mathematically clearer.
- Preserve full titles in Publications even when the navigation and outline use shortened theme names.

For the default compact Publications frame, use the frame already embedded near the end of the English or Chinese template.

For many papers, group by theme using a compact item list. Match the group names to the final section order:

```latex
\begin{frame}{Publications}
\small
\textbf{<Theme 1>}
\begin{itemize}
  \item A. Author, B. Author. \emph{Paper Title}. Journal, year.
  \item C. Author, D. Author. \emph{Second Paper Title}. arXiv:xxxx.xxxxx, year.
\end{itemize}

\vspace{0.3em}
\textbf{<Theme 2>}
\begin{itemize}
  \item E. Author, F. Author. \emph{Third Paper Title}. Conference, year.
\end{itemize}
\end{frame}
```

Do not let the publications frame overflow. Split into `Publications I` and `Publications II` when needed.
