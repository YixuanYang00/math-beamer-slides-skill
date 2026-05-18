# Math Beamer Slides Skill

An AI coding assistant skill for creating, editing, compiling, reviewing, and polishing rigorous mathematical **Beamer LaTeX** presentations.

Supports Codex-style skill loaders, Claude-style skill loaders, Google Antigravity, OpenAI Codex CLI, and VS Code AI extensions including GitHub Copilot, Cline, and Cursor.

Full lifecycle: **create -> compile -> review -> polish -> verify.**

## Features

| Action | Description |
|---|---|
| `create [paper/topic/notes]` | Build a full seminar-style Beamer deck from papers, notes, topics, or outlines. For paper-based decks, the default is full mathematical reconstruction rather than a short summary. |
| `edit [file.tex]` | Revise an existing Beamer deck while preserving local template, macros, style, section structure, and notation unless broader changes are requested. |
| `compile [file.tex]` | Compile with XeLaTeX, inspect diagnostics, and fix in-scope LaTeX issues. |
| `review [file.tex]` | Read-only mathematical and presentation review with severity-ordered findings. |
| `visual-check [file.pdf]` | Inspect compiled PDF pages for readability, layout, overflow, and visual quality when rendering tools are available. |
| `validate [file.tex]` | Run deterministic Beamer source checks with `scripts/validate_deck.py`. |
| `log-summary [file.log]` | Summarize LaTeX diagnostics with `scripts/summarize_latex_log.py`. |
| `figures/results` | Plan and use source-paper figures, cropped tables, plots, multi-panel layouts, TikZ diagrams, or generated conceptual visuals when they support the talk. |

### Highlights

- **Seminar reconstruction** - for mathematical papers, the default output is a complete talk arc: background, setup, definitions, assumptions, main results, proof strategy, technical ingredients, evidence or examples, and discussion.
- **Mathematical rigor** - theorem, lemma, definition, assumption, proposition, corollary, and proof slides must state objects, domains, parameters, quantifiers, hypotheses, and conclusions explicitly.
- **Notation discipline** - symbols are introduced before use, reused consistently, and organized so dense mathematical decks remain readable.
- **Proof-aware pacing** - proof sections use roadmaps, reductions, key lemmas, main estimates, and backup slides rather than compressing the argument into a single dense frame.
- **No overlays** - avoid `\pause`, `\onslide`, `\only`, and `\uncover`; use separate slides and clear emphasis instead.
- **No `\tiny` density fixes** - split content across frames rather than hiding unreadable material.
- **English by default** - visible slide text is English unless the source is primarily Chinese or the user explicitly asks for Chinese slides.
- **Template preservation** - use the bundled 16:9 reference template for new decks unless the user supplies a custom Beamer template; preserve custom templates when provided.
- **Background bitmap images** - full seminar decks should include at least three local downloaded or generated bitmap images in background or motivation frames.
- **Manifest tracking** - nontrivial new decks should include a deck-local manifest recording outputs, validation, and visual assets.
- **Compile-first quality loop** - substantial edits are compiled when a LaTeX toolchain is available, then checked by scripts and math-specific review.

## Prerequisites

### TeX Distribution

A TeX distribution with XeLaTeX is required for compilation:

```bash
# macOS
brew install --cask mactex

# Ubuntu/Debian
sudo apt install texlive-full

# Arch
sudo pacman -S texlive
```

On Windows, install a full TeX distribution such as TeX Live or MiKTeX and make sure `xelatex` is available on `PATH`.

### Python

Python 3 is required for the bundled validation helpers:

```bash
python math-beamer-slides-skill/scripts/validate_deck.py --help
python math-beamer-slides-skill/scripts/summarize_latex_log.py --help
```

### Optional PDF And Visual Tools

For PDF layout checks, figure extraction, page rendering, or visual QA, a local PDF toolchain such as Poppler can be useful. If those tools are unavailable, the skill should report the blocker and continue with source-level checks.

## Installation

Clone the repository first:

```bash
git clone https://github.com/YixuanYang00/math-beamer-slides-skill.git
cd math-beamer-slides-skill
```

### Codex-Style Or Claude-Style Skill Loaders

Copy the installable skill directory into the target assistant's skill folder:

```bash
mkdir -p ~/.codex/skills
cp -r math-beamer-slides-skill ~/.codex/skills/

mkdir -p ~/.claude/skills
cp -r math-beamer-slides-skill ~/.claude/skills/

mkdir -p ~/.agents/skills
cp -r math-beamer-slides-skill ~/.agents/skills/

mkdir -p ~/.cline/skills
cp -r math-beamer-slides-skill ~/.cline/skills/
```

On Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.codex\skills" | Out-Null
Copy-Item -Recurse .\math-beamer-slides-skill "$env:USERPROFILE\.codex\skills\"
```

After installing or renaming the skill folder, restart or refresh the target assistant so it reloads skills and rules.

### OpenAI Codex CLI Or Project-Root Agents

Copy `AGENTS.md` and bundled resources into the target project root:

```bash
cp math-beamer-slides-skill/AGENTS.md your-project/AGENTS.md
cp -r math-beamer-slides-skill/references your-project/references
cp -r math-beamer-slides-skill/assets your-project/assets
cp -r math-beamer-slides-skill/scripts your-project/scripts
```

Codex CLI and similar agents read `AGENTS.md` from the working directory and use the referenced files when present.

### GitHub Copilot

For repo-wide instructions:

```bash
mkdir -p your-project/.github
cp .github/copilot-instructions.md your-project/.github/
```

For path-specific instructions in mixed repositories:

```bash
mkdir -p your-project/.github/instructions
cp .github/instructions/math-beamer.instructions.md your-project/.github/instructions/
```

### Cline Rules

```bash
mkdir -p your-project/.clinerules
cp .clinerules/math-beamer.md your-project/.clinerules/
```

### Cursor Rules

```bash
mkdir -p your-project/.cursor/rules
cp .cursor/rules/math-beamer.mdc your-project/.cursor/rules/
```

## Platform Comparison

| Platform | Instruction file | Content level | Auto-trigger |
|---|---|---|---|
| Codex-style skill loaders | `math-beamer-slides-skill/SKILL.md` | Full skill package | Yes, through skill metadata |
| Claude-style skill loaders | `math-beamer-slides-skill/SKILL.md` | Full skill package | Yes, through skill metadata |
| Google Antigravity | `math-beamer-slides-skill/SKILL.md` | Full skill package | Yes, through skill metadata |
| OpenAI Codex CLI | `math-beamer-slides-skill/AGENTS.md` plus bundled resources | Root-agent workflow | Yes, when copied to project root |
| GitHub Copilot repo instructions | `.github/copilot-instructions.md` | Compact repo-wide rules | Yes, when opened in VS Code |
| GitHub Copilot path instructions | `.github/instructions/math-beamer.instructions.md` | Path-scoped rules | Yes, for `.tex`, `.bib`, and `.sty` files |
| Cline rules | `.clinerules/math-beamer.md` | Compact path-scoped rules | Yes, when Cline loads workspace rules |
| Cursor rules | `.cursor/rules/math-beamer.mdc` | Compact path-scoped rules | Yes, for `.tex`, `.bib`, and `.sty` files |

## Usage

Once installed, the skill should trigger when the user asks for Beamer, LaTeX slides, mathematical slides, theorem/proof slides, seminar decks, reading group slides, TikZ review, compilation, or mathematical slide review.

**Create slides from a paper:**

```text
Use $math-beamer-slides-skill to create a Beamer draft from paper.pdf.
This is a 45-minute reading group talk for mathematically trained graduate students.
Use English slides, formal theorem statements, proof roadmap, selected key lemmas, and compile with XeLaTeX.
```

**Edit an existing draft:**

```text
Use $math-beamer-slides-skill to revise talk.tex. Preserve the current template, but split the dense theorem slide and clarify the proof roadmap.
```

**Compile and fix:**

```text
Use $math-beamer-slides-skill to compile talk.tex with XeLaTeX and fix in-scope errors.
```

**Review without editing:**

```text
Use $math-beamer-slides-skill to review talk.tex for mathematical correctness, notation consistency, proof clarity, and slide readability. Do not edit files.
```

**Run a PDF layout check:**

```text
Use $math-beamer-slides-skill to inspect talk.pdf for layout issues, overflow, unreadable formulas, crowded frames, and figure readability.
```

## Customization

### Presenter And Title Page

Provide the presenter, affiliation, venue, and date when creating a new deck:

```text
Presenter: Alice Zhang
Affiliation: Department of Mathematics, Example University
Venue/date: Reading Group, May 2026
```

If the presenter is not specified, the skill follows the title-page rules in [`math-beamer-slides-skill/references/reference-template-and-outline.md`](./math-beamer-slides-skill/references/reference-template-and-outline.md).

### Custom Templates

If you have a custom Beamer preamble, theme, or existing deck, provide it:

```text
Use my_template.tex as the visual authority. Preserve its aspect ratio, colors, header/footer, title-page style, and typography.
```

The skill applies its mathematical structure, notation, proof, compile, and review rules without forcing the bundled template's visual system onto a custom template.

### Language Mode

English is the default visible slide language, even if the conversation is in Chinese.

To request Chinese slides, say so explicitly:

```text
Generate Chinese Beamer slides. Use Chinese for titles, outline, and body text; keep mathematical notation unchanged.
```

## Reference Routing

Start with [`math-beamer-slides-skill/references/index.md`](./math-beamer-slides-skill/references/index.md) when deciding which reference to load.

| Need | Reference |
|---|---|
| Choose which reference to read | [`references/index.md`](./math-beamer-slides-skill/references/index.md) |
| Iterative quality loop and issue severity | [`quality-standards.md`](./math-beamer-slides-skill/references/quality-standards.md) |
| Title page, outline, navigation, template, language mode | [`reference-template-and-outline.md`](./math-beamer-slides-skill/references/reference-template-and-outline.md) |
| Paper-to-seminar reconstruction | [`paper-to-seminar-reconstruction.md`](./math-beamer-slides-skill/references/paper-to-seminar-reconstruction.md) |
| Multi-paper organization and Publications frames | [`paper-organization-and-publications.md`](./math-beamer-slides-skill/references/paper-organization-and-publications.md) |
| Background, motivation, and visual introductions | [`background-introduction.md`](./math-beamer-slides-skill/references/background-introduction.md) |
| Theorem, lemma, definition, and assumption slides | [`mathematical-statements.md`](./math-beamer-slides-skill/references/mathematical-statements.md) |
| Proof roadmaps and proof sketches | [`proof-exposition.md`](./math-beamer-slides-skill/references/proof-exposition.md) |
| Notation consistency and dependencies | [`notation-and-dependencies.md`](./math-beamer-slides-skill/references/notation-and-dependencies.md) |
| Experiments, figures, tables, and result slides | [`experimental-figures.md`](./math-beamer-slides-skill/references/experimental-figures.md) |
| Review, compile diagnostics, and visual QA | [`math-review-checklist.md`](./math-beamer-slides-skill/references/math-review-checklist.md) |

## Smoke Test

From the repository root:

```bash
python math-beamer-slides-skill/scripts/validate_deck.py --help
python math-beamer-slides-skill/scripts/summarize_latex_log.py --help
```

From inside the skill folder:

```bash
cd math-beamer-slides-skill
python scripts/validate_deck.py --help
python scripts/summarize_latex_log.py --help
```

## File Structure

```text
math-beamer-slides-skill-repo/
|-- math-beamer-slides-skill/
|   |-- SKILL.md                         # Full skill entrypoint
|   |-- AGENTS.md                        # Codex CLI / root-agent instructions
|   |-- agents/
|   |   `-- openai.yaml                  # UI metadata
|   |-- assets/
|   |   |-- reference-beamer-template.tex
|   |   |-- chinese-beamer-template.tex
|   |   |-- deck-manifest-template.md
|   |   `-- experimental-figure-layout-patterns.tex
|   |-- references/
|   |   |-- index.md
|   |   |-- background-introduction.md
|   |   |-- experimental-figures.md
|   |   |-- math-review-checklist.md
|   |   |-- mathematical-statements.md
|   |   |-- notation-and-dependencies.md
|   |   |-- paper-organization-and-publications.md
|   |   |-- paper-to-seminar-reconstruction.md
|   |   |-- proof-exposition.md
|   |   |-- quality-standards.md
|   |   `-- reference-template-and-outline.md
|   `-- scripts/
|       |-- summarize_latex_log.py
|       `-- validate_deck.py
|-- .github/
|   |-- copilot-instructions.md
|   `-- instructions/
|       `-- math-beamer.instructions.md
|-- .clinerules/
|   `-- math-beamer.md
|-- .cursor/
|   `-- rules/
|       `-- math-beamer.mdc
|-- .gitattributes
|-- .gitignore
|-- LICENSE
`-- README.md
```

## Maintenance

- Keep [`math-beamer-slides-skill/SKILL.md`](./math-beamer-slides-skill/SKILL.md) and [`math-beamer-slides-skill/references/`](./math-beamer-slides-skill/references/) as the source of truth.
- Keep platform files compact and synchronized when core behavior changes.
- Keep Cline, Cursor, and GitHub path-specific rules scoped to `.tex`, `.bib`, and `.sty`.
- Update validation scripts and README smoke tests together.
- Keep repository-level metadata, such as `.gitignore`, `.gitattributes`, `LICENSE`, and this README, at the repository root.

## Acknowledgements

Thanks to OpenAI Codex for assistance in developing and refining this skill.

## License

MIT. See [`LICENSE`](./LICENSE).
