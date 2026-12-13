---
type: note
summary: Summary of Interpretable Context Methodology (ICM, arXiv:2603.16021), using folder structure as agentic architecture.
tags: [ai-agents, context-engineering, icm, paper]
updated: 2026-12-10
---

# Interpretable Context Methodology (ICM)

Paper: **Interpretable Context Methodology: Folder Structure as Agentic Architecture** (arXiv:2603.16021) by Jake Van Clief and David McDermott.

ICM replaces code-heavy multi-agent orchestration frameworks (such as CrewAI, LangChain, or AutoGen) with a structured filesystem hierarchy (underpinned by the Model Workspace Protocol, or MWP) so a single AI agent can execute sequential, human-reviewed workflows by reading scoped context at each step.

## Key Points

- **Filesystem as architecture**: Numbered folders represent sequential workflow stages (for example, `01_research/`, `02_draft/`, `03_review/`).
- **Markdown for prompts and context**: Plain Markdown files carry the role, prompt, and contextual instructions needed for a given stage.
- **Local scripts for mechanical work**: Deterministic, non-AI tasks (fetching data, formatting files, moving outputs) run in local scripts rather than LLM steps.
- **Single-agent sequential execution**: Instead of programmatic multi-agent handoffs, a single agent reads the relevant files at the appropriate stage, typically scoping context to roughly 2,000–8,000 tokens per stage to limit context clutter and degradation.
- **Human-in-the-loop inspectability**: Designed for workflows where a human reviews output and can inspect or edit prompts and stage artifacts directly without changing orchestration code.
- **Design influences**: Unix pipeline design (programs doing one thing well, text as a universal interface), modular decomposition, multi-pass compilation, and literate programming.

## Related in This Repo

- [Workspace Context](../CONTEXT.md) — Uses ICM Topic shelves as a knowledge-bundle layout.
- [The Home Repo Pattern](home-repo-pattern.md) — Applies the same "small routing file points down" idea across repos instead of folders.
- [Matt Pocock Skills](../ai-hero-skills/overview.md) — An agent-skills repo read through ICM: per-skill contracts, catalog READMEs, factory reference, and a router in place of numbered stages.

## References

- [arXiv:2603.16021 — Interpretable Context Methodology: Folder Structure as Agentic Architecture](https://arxiv.org/abs/2603.16021)
- [RinDig/Interpretable-Context-Methodology (GitHub)](https://github.com/RinDig/Interpretable-Context-Methodology) — Reference implementation and documentation repository (MIT license).
