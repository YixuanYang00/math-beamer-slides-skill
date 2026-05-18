# Notation And Dependency Standards

Use this reference for notation-heavy decks, theory papers, mathematical lectures, and any slide set with many definitions or symbols.

## Table Of Contents

- Symbol ledger
- Dependency graph
- Definition ordering
- Notation slide patterns
- Consistency checks

## Symbol Ledger

Maintain a symbol ledger while drafting or reviewing. It can be a scratch table:

| Symbol | Meaning | Domain/type | First defined | Notes |
|---|---|---|---|---|
| $X$ | input space | measurable space | Slide 3 | fixed throughout |
| $P$ | data distribution | distribution on $X$ | Slide 4 | unknown |
| $\hat R_n$ | empirical risk | function $\Theta \to \R$ | Slide 6 | depends on sample |

Rules:

- One symbol should not have two unrelated meanings.
- One object should not receive multiple names unless a slide explicitly explains the alias.
- Domains should be explicit near first use, e.g. `x \in X`, `A \in \R^{m \times n}`, or `G=(V,E)`.
- Random variables, deterministic variables, estimators, and observations should be visually or contextually distinguishable.
- Parameters and constants should not be reused for unrelated roles.
- Use different typography for different categories when helpful:
  - Sets/classes: `\mathcal{F}`, `\mathcal{X}`.
  - Random variables: uppercase or declared convention.
  - Vectors: bold or context-consistent notation.
  - Operators: `\DeclareMathOperator`.
- Expand abbreviations on first use.

## Dependency Graph

Before drafting formal slides, identify dependencies:

```text
mathematical object -> model assumptions -> estimator or algorithm -> technical lemma -> theorem guarantee
measurement/data model -> structural condition -> optimization program -> recovery/error bound
```

Then order slides so that:

- A symbol is defined before first use.
- A theorem appears after its assumptions.
- A proof sketch appears after all lemmas it names, or includes a brief lemma statement.
- Examples appear within two slides after abstract definitions.

If a paper introduces notation in a poor order, reorder for teaching while preserving the original meaning.

## Definition Ordering

Prefer:

1. Motivation or problem.
2. Minimal prerequisite notation.
3. Definition.
4. Example or sanity check.
5. Consequence or use in theorem.

Avoid:

- Multiple dense definitions in a row without examples.
- Defining symbols only in prose.
- Introducing five or more new symbols on one slide.
- Reusing paper notation when it conflicts with audience conventions, unless source fidelity matters.

## Notation Slide Patterns

### Minimal Symbol Table

```latex
\begin{frame}{Notation}
\begin{center}
\begin{tabular}{ll}
\toprule
Symbol & Meaning \\
\midrule
$S=(Z_1,\dots,Z_n)$ & training sample \\
$R(f)$ & population risk \\
$\hat R_n(f)$ & empirical risk \\
$f^\star$ & risk minimizer in $\mathcal{F}$ \\
\bottomrule
\end{tabular}
\end{center}
\end{frame}
```

### Type Annotation Near Equations

```latex
\[
  A \in \R^{m \times n}, \quad x \in \R^n, \quad b \in \R^m,
  \qquad \min_x \|Ax-b\|_2^2.
\]
```

### Randomness Convention

```latex
\begin{block}{Randomness convention}
All probabilities are over $S \sim P^n$ unless algorithmic randomness is explicitly shown as $\Pr_{S,A}$.
\end{block}
```

## Consistency Checks

Static review:

- Search for repeated symbols with different nearby definitions.
- Search for placeholders: `[TODO]`, `[name]`, `XXX`.
- Search for manually bold theorem labels instead of theorem environments.
- Search for `\tiny`, overlays, and excessive `\vspace`.

Mathematical review:

- Compare theorem statement variables to proof variables.
- Verify every displayed formula has all variables in scope.
- Check whether symbols change type across slides.
- Check that `O`, `\tilde O`, and `\Omega` refer to the same scaling variable.
- Check that probability notation has a source of randomness.

Visual review:

- Tables are centered and separated from frame title.
- Long equations use `align*` line breaks.
- Dense notation slides are split rather than shrunk.
