# Mathematical Statement Standards

Use this reference for theorem, lemma, proposition, corollary, definition, assumption, guarantee, and bound slides.

## Table Of Contents

- Statement checklist
- Environment choice
- Slide patterns
- Quantifiers and assumptions
- Probability, complexity, and asymptotic guarantees
- Common fixes

## Statement Checklist

Every formal statement must make these explicit:

1. Objects: spaces, functions, algorithms, graphs, distributions, fields, matrices, or random variables.
2. Parameters: dimensions, sample size, security parameter, smoothness constants, error tolerance, field size, time horizon, or graph size.
3. Assumptions: regularity, independence, boundedness, distributional assumptions, model assumptions, cryptographic assumptions, or algebraic assumptions.
4. Quantifiers: `for all`, `there exists`, `with probability at least`, `for sufficiently large`, `conditioned on`.
5. Conclusion: equality, inequality, convergence, construction, complexity, soundness, completeness, equivalence, or impossibility.
6. Scope: finite-sample, asymptotic, worst-case, average-case, high-probability, or expected guarantee.
7. Source: original theorem number and citation when imported from a paper.

No formal statement should contain an undefined symbol unless the symbol is defined immediately above it on the same slide.

## Environment Choice

- `definition`: introduces a named object or property.
- `assumption`: use a custom block or `\textbf{Assumption}` if the template has no assumption environment.
- `lemma`: supporting result used in a proof.
- `proposition`: useful standalone result of moderate importance.
- `theorem`: central result.
- `corollary`: direct consequence of a theorem.
- `example`: concrete instance or sanity check.
- `proof`: proof sketch or full proof in backup.

Do not use plain bold text such as `\textbf{Theorem}` for central results unless the template forces it.

## Slide Patterns

Reusable LaTeX frame patterns for definitions, assumptions, and theorem statements are embedded as commented templates near the end of:

- `assets/reference-beamer-template.tex`
- `assets/chinese-beamer-template.tex`

Use those templates as starting points, then replace placeholders with the source paper's objects, assumptions, quantifiers, conclusions, and theorem numbering.

Pattern intent:

- Definition: motivation before notation, formal definition, and one immediate consequence.
- Assumption: model ingredients, regularity conditions, parameters, and scope of the guarantee.
- Theorem: one informal sentence, a formal theorem environment, and a short interpretation.

## Quantifiers And Assumptions

Make quantifier order visible when it matters.

Bad:

```latex
There is an estimator with small error for all distributions.
```

Better:

```latex
For every distribution $P \in \mathcal{P}$, there exists an estimator $\hat\theta_n$ such that ...
```

Different statement:

```latex
There exists a single estimator $\hat\theta_n$ such that, for every $P \in \mathcal{P}$, ...
```

For randomized algorithms, state where probability is taken:

```latex
\Pr_{A,\,S \sim P^n}\!\left[ R(A(S)) - R^\star \le \eps \right] \ge 1-\delta.
```

## Probability, Complexity, And Asymptotic Guarantees

Probability statements must identify:

- Event.
- Randomness source.
- Failure probability.
- Parameter dependence.
- Whether the guarantee is pointwise or uniform.

Complexity statements must identify:

- Input size variable.
- Computational model when relevant.
- Preprocessing assumptions.
- Hidden dependence on accuracy/security/domain parameters.
- Whether the bound is prover time, verifier time, memory, communication, sample complexity, or proof size.

Asymptotic statements must identify:

- Limit variable, e.g. `n \to \infty`, `\lambda \to \infty`, `\eps \to 0`.
- Fixed parameters versus scaling parameters.
- Constants hidden by `O`, `\tilde O`, or `\Omega`.

## Common Fixes

- Split a long theorem into an informal result slide and a formal statement slide.
- Move technical assumptions to an "Assumptions" slide immediately before the theorem.
- Preserve source theorem numbering when presenting a paper result, e.g. `Theorem 3.2 in Smith--Zhang`.
- Separate theorem statement and proof sketch unless both are short.
- Convert overloaded notation into a symbol table.
- Replace prose claims with exact inequalities or named guarantees.
- Put the proof of noncentral lemmas in backup slides.
