# Science Research Writing Skills

[中文说明](README_zh.md)

Use one skill to work on an English research paper from the first outline to the final title. It follows Hilary Glasman-Deal's *Science Research Writing for Native and Non-Native Speakers of English*, second edition, World Scientific, [DOI 10.1142/Q0232](https://doi.org/10.1142/Q0232).

## Try it

- **Draft** — “Write Results from these notes. Keep measured values separate from possible explanations.”
- **Revise** — “Polish the following Methods. Make clear which steps we adapted from Lee and which we added.”
- **Review** — “Compare my Introduction with the final two paragraphs of Discussion. Which promises are unanswered?”
- **Model target articles** — “Label the sentence functions in these four abstracts. Show what recurs and where the papers diverge.”
- **Practise** — “Give me a short exercise on *should* in the Discussion. Wait for my answer before explaining.”

Supply the material you want to use. Journal instructions, word limits and recent comparable papers help tailor the response. The book recommends at least four examples for building a field model. You can start with a fragment or one example.

## Build a personal writing model

Try “Use A and B to build a reusable Methods template. A begins with ‘We used two grids to assess convergence.’ B begins with ‘To estimate drag, we recorded the force on each body.’ Then apply it to my notes on comparing two solvers.”

The [worksheet](skills/science-research-writing-skills/assets/writing-model.md) keeps sources, observed patterns and fillable sentences separate. Save the returned model with your project and supply it with new examples to update it. The skill has no background collection or persistent library.

## Install

Run the commands from the repository root to copy the self-contained **skills/science-research-writing-skills** folder. The skill identifier is now lowercase, `science-research-writing-skills`. Replace an older installation to avoid duplicate entries. Choose the destination for your client.

### Linux, macOS or WSL

```bash
root="$HOME/.agents/skills"     # Codex
# root="$HOME/.claude/skills"   # Claude Code
dest="$root/science-research-writing-skills"
mkdir -p "$dest"
cp -R skills/science-research-writing-skills/. "$dest/"
```

### Windows PowerShell

```powershell
$root = "$HOME\.agents\skills"     # Codex
# $root = "$HOME\.claude\skills"   # Claude Code
$dest = Join-Path $root 'science-research-writing-skills'
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item -Recurse -Force -Path '.\skills\science-research-writing-skills\*' -Destination $dest
```

Start a new session and select `$science-research-writing-skills` in Codex or `/science-research-writing-skills` in Claude Code.

## Coverage and limits

The [entry point](skills/science-research-writing-skills/SKILL.md) routes to the reader guide, Units 1–8, both appendices, [grammar decisions](skills/science-research-writing-skills/references/patterns.md), a [language finder](skills/science-research-writing-skills/references/glossary.md), [worked exercises](skills/science-research-writing-skills/references/practice.md) and a [final cross-read](skills/science-research-writing-skills/references/cheatsheet.md). The [source map](skills/science-research-writing-skills/references/source-map.md) connects these tasks to the second edition.

The writing guides work offline. They use paraphrases and original examples. Exact passages, published extracts, original exercise keys and full language index lookups require access to the book. Its PDF is excluded from this repository. The models describe choices that a writer can adapt to a readership and journal. A missing component alone is insufficient grounds for a correction.

## Development

See [verification cases](tests/README.md) for package checks and independent writing exercises. Tests and repository documentation stay outside the installed skill.
