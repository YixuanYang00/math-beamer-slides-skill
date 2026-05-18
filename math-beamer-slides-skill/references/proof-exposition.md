# Proof Exposition Standards

Use this reference when creating or reviewing proof sketches, proof roadmaps, reductions, invariants, derivations, and backup proof slides.

## Table Of Contents

- Proof depth selection
- Proof roadmap
- Proof sketch slide
- Derivation slide
- Backup proof slides
- Proof correctness checklist
- Common proof presentation failures

## Proof Depth Selection

Choose proof depth based on talk duration and audience:

- 5-10 minutes: statement + intuition + one key idea.
- 15-20 minutes: statement + proof roadmap + one central lemma or derivation.
- 30-45 minutes: selected proof sketch with dependencies and one worked technical step.
- 60-90 minutes: full proof of central theorem, but still split across digestible slides.

Do not attempt a full proof if it forces unreadable slides. Put details in backup.

## Proof Roadmap

Use a roadmap before dense proofs:

```latex
\begin{frame}{Proof Roadmap}
\begin{enumerate}
  \item Reduce the theorem to a central estimate.
  \item Prove the estimate using the key structural lemma.
  \item Combine the estimate with the assumptions to obtain the stated guarantee.
\end{enumerate}

\begin{center}
\begin{tikzpicture}[node distance=1.8cm, every node/.style={draw, rounded corners, align=center}]
  \node (target) {Theorem};
  \node[right=of target] (estimate) {Central\\estimate};
  \node[right=of estimate] (lemma) {Key lemma\\or structure};
  \draw[-{Stealth}, thick] (lemma) -- (estimate);
  \draw[-{Stealth}, thick] (estimate) -- (target);
\end{tikzpicture}
\end{center}
\end{frame}
```

## Proof Sketch Slide

A proof sketch must show logical movement, not just a list of keywords.

Separate theorem statements and proof sketches unless both are short. Put long proofs, omitted cases, edge cases, and technical lemmas in backup slides once the main deck has explained their role.

```latex
\begin{frame}{Proof Sketch}
\begin{proof}[Proof sketch]
\begin{enumerate}
  \item \textbf{Reduction}: reformulate the target claim as a simpler intermediate statement.
  \item \textbf{Key estimate}: apply the central lemma or structural property.
  \item \textbf{Assembly}: substitute the estimate into the reduced statement and check the required assumptions.
\end{enumerate}
\end{proof}

\textbf{Where assumptions enter}: identify which hypothesis is used in the reduction, in the estimate, and in the final assembly.
\end{frame}
```

Required elements:

- The target claim.
- The main invariant, reduction, or decomposition.
- The key lemma or inequality.
- Where assumptions are used.
- The final step that converts intermediate bounds to the theorem.

## Derivation Slide

For algebraic derivations:

- Show at most 3-4 aligned lines per slide.
- Annotate non-obvious steps.
- Put the reason for each inequality in text, not in a crowded subscript.
- Avoid "magic transitions" where a term disappears without explanation.

Pattern:

```latex
\begin{align*}
Q(\hat x) - Q(x^\star)
&\le A(\hat x) + B(\hat x) \\
&\le C_1\,\varepsilon + C_2\,\eta.
\end{align*}

\textbf{Step 1}: decomposition from the optimality or comparison argument. \quad
\textbf{Step 2}: apply the central estimate to each term.
```

## Backup Proof Slides

Use backup slides for:

- Full proof of central theorem.
- Proofs of technical lemmas.
- Edge cases omitted from main presentation.
- Parameter calculations.
- Alternative derivations requested during Q&A.

Each backup proof slide should include a return link when practical:

```latex
\hyperlink{slide:main-theorem}{\beamerbutton{Back to theorem}}
```

## Proof Correctness Checklist

Check:

- Does each line follow from the previous line?
- Is every theorem/lemma invoked with its assumptions satisfied?
- Is the proof proving the theorem as stated, not a weaker or different claim?
- Are constants and asymptotic dependencies consistent with the theorem statement?
- Does probability unioning preserve the claimed failure probability?
- Are conditioning and independence assumptions valid?
- Are boundary cases handled or explicitly excluded?
- If a reduction is used, is it directionally correct?

## Common Proof Presentation Failures

- Statement and proof use different assumptions.
- A variable is fixed in the theorem but random in the proof.
- The proof claims uniformity but only proves a fixed-object bound.
- Failure probabilities are added without updating `\delta`.
- A long proof is compressed into unreadable font.
- A key lemma is cited but never stated.
- A diagram suggests an implication that the proof does not establish.
