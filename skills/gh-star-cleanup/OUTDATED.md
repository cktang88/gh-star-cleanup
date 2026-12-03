# How to tell if a starred repo is outdated

A repo can have commits this week and still be outdated. "Outdated" here means
**the user would no longer reach for it today**, because something replaced it.
Last push date is a hint, not the test.

Judge each repo by asking these questions in order. The first "yes" decides it.

## 1. Is it dead?

- **Archived, or the project announced its end.** Example: omnivore (the app shut down).
- **Officially deprecated by its owner.** Example: terraform-cdk (HashiCorp stopped it).
- **Merged into another project.** Example: remix → React Router 7.
- **Its own authors point to a successor.** Example: SWE-agent → mini-swe-agent.

Check the README's first lines and the repo's archived flag. Owners usually say so.

## 2. Did a newer tool replace it outright?

The same job, done by a tool that most people now use instead. Name the
replacement in your report. If you can't name one, this rule doesn't apply.

| Old | Replaced by |
|---|---|
| pipx, prospector, pip-tools | uv, ruff |
| lefthook, husky | prek / hk |
| uvu, jest-only runners | vitest |
| tsx, ts-node | Node runs TypeScript directly |
| react-window | TanStack Virtual, react-virtuoso |
| react-draggable, react-rnd | pragmatic-drag-and-drop |
| headlessui, downshift | Base UI |
| react-hotkeys-hook, tinykeys | TanStack Hotkeys |
| plasmo, crxjs | wxt |
| broken-link-checker, markdown-link-check | lychee |
| reshape (Postgres migrations) | pgroll |
| browser-tools-mcp | playwright-mcp |
| one of five near-identical MCP servers for the same app | keep the 2–3 most active |

Duplicates count: if the user stars several tools for one job, keep the best one or two.

## 3. Does the platform now do it?

The feature moved into the language, the browser, or the model API, so a library
for it is no longer needed.

- **Model APIs** now have structured outputs, tool calling and long context built in.
  That retires: outlines, TypeChat, BAML, Promptify, prompt-template libraries.
- **Browsers** now have speculation rules, native dialogs, CSS nesting.
  That retires: instant.page and similar.
- **Node and TypeScript** now run TS directly and type the standard library well.
  That retires: tsx, ts-reset, typesync.
- **Coding agents** now load skills and plugins natively.
  That retires: big prompt "frameworks" and slash-command packs
  (SuperClaude, CCPlugins, claude-code-templates, BMAD, spec-kit, task-master).

## 4. Is it built on an old paradigm?

The hardest test. The tool still works, but the way people solve the problem
changed. Name the old paradigm and the new one.

**Retrieval and agent memory.**
- Old: chunk documents, embed them in a vector database, retrieve top-k (classic RAG);
  knowledge-graph RAG; hosted "memory layer" platforms on a database.
  Examples: LightRAG, graphrag, HippoRAG, mem0, letta, zep, cognee, supermemory.
- New: the agent searches plain files itself. Markdown wikis, fast grep,
  code navigation over a symbol index, reading a document's table of contents.
  Keep: EverOS (Markdown memory), llm_wiki, openwiki, fff, ripgrep-all, tgrep,
  serena, codedb, PageIndex.
- "Semantic grep" tools (mgrep, osgrep, grepai) look new but are still vector search
  underneath, so they fall on the old side.

**Agents.**
- Old: autonomous loops and role-play crews (AutoGPT, swarm, CAMEL-style teams,
  "AI agency" prompt packs), visual workflow builders (dify, activepieces),
  orchestration frameworks wrapping chains (haystack, agno, chidori),
  coding agents as IDE extensions (cline, Roo-Code).
- New: a strong model in a small harness with tools, run from the terminal or
  in a sandbox (codex, opencode, pi, gemini-cli, mini-swe-agent, deepagents),
  plus fleet runners and sandboxes around them.

**Prompting.**
- Old: prompt-engineering guides and "context engineering" templates from 2023–25.
- New: skills, plugins, and short project instruction files.

**Front-end.**
- Old: full component kits tied to one company's design (baseweb, FAST),
  hand-rolled helpers for drag, hotkeys, virtual lists, and icon sets
  starred one by one.
- New: unstyled primitives (Base UI) and a few maintained, focused libraries.

**Back-end.**
- Old: 2021-era low-code internal-tool builders (ToolJet, Appsmith, Budibase),
  because coding agents now write those tools directly.

## 5. Is it a one-off demo, a dated list, or an old curiosity?

- Demos and starter kits whose moment passed (make-real, openai-realtime-agents,
  vibe-coding starter packs, logocreator).
- Awesome-lists and guides about a fast-moving field, frozen in an old year
  (Prompt-Engineering-Guide, awesome-generative-ai, awesome-llm-apps).
  Timeless reading stays: system-design-primer, build-your-own-x, hacker-laws,
  post-mortems.
- Old ML demos (voice cloning, faceswap from 2019), older model architectures
  (RWKV) the user no longer follows.
- Abuse tools and jailbreak dumps (DDoS scripts, liberation prompts). Drop these.

## Keep, even if old

- **The user's own work or their projects use it.** A fork with their commits;
  a library their app depends on (check the README of their recent repos).
- **Foundational and still the default:** transformers, duckdb, excalidraw, ghostty, uv.
- **Benchmarks and datasets** the user's work runs against (SWE-bench, ARC-AGI).
- **Timeless references** (see above).
- **Recent research** (papers from the last year), even with few commits.

## Close calls

Always name the 3–5 closest calls in your report, on both sides. Good tie-breakers:

- Still the most used tool for the job? Keep (OpenHands, goose, Docusaurus).
- Pushed recently but by one person with a dropping star count? Lean unstar.
- Is there a clear, named replacement? If not, keep.
- When in doubt, unstar. A star is cheap to restore.
