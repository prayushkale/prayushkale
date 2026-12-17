<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img alt="Prayush Kale — Senior Full Stack Engineer &amp; Independent Builder" src="assets/header-light.svg" width="100%">
</picture>

**Senior Full Stack Engineer** (6+ years shipping production SaaS) · **Independent Builder**  
Python/FastAPI on the backend, Vue 3/TypeScript on the front, PostgreSQL + AWS underneath — and shipping Rust, Cloudflare Edge, and AI coding-agent tooling on my own since June 2026.

Open to Senior Full Stack, Backend, or IoT/Edge roles (remote or India):  
[prayush.dev](https://prayush.dev) · [what I'm building now](https://prayush.dev/#now) · [LinkedIn](https://www.linkedin.com/in/prayushkale/) · [X](https://x.com/prayushkale) · [Substack](https://prayushkale.substack.com) · [contact@prayush.dev](mailto:contact@prayush.dev)

[![Sponsor](https://img.shields.io/badge/Sponsor-%E2%9D%A4-ea4aaa?style=flat-square&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/prayushkale)

---

### Production Track Record (AIMonks, 2021 – 2026)

- **SpotGenius** *(real-time smart-parking SaaS — 19-service event-driven platform in team context)*: #1 contributor to the Vue 3 (~137k-line TS SPA) & Vue 2 admin dashboards and core contributor to the central FastAPI backend (500+ endpoints).
  - Rebuilt **DigiMap** live lot monitoring in Vue 3 with runtime-switchable Google Maps / Konva canvas renderers and multi-level views.
  - Designed the **5-report analytics suite** end-to-end (Occupancy, Sankey Session Flows, Violations, Permits, LPR Accuracy) with drill-downs and scheduled email exports.
  - Shipped **ANPR entry↔exit matching** & crop IoU alignment fixes, **unified multi-plate CSV permits** (5k-row guardrails + migrations), and **Huey job-backlog / idempotency** fixes.
  - Created and owned the **Smart Sign edge server** (FastAPI + Docker on NVIDIA Jetson kiosks) with ETag/304 caching and flicker-free DOM updates.
- **NeuralMarker** *(multi-tenant AI data-annotation SaaS)*: Built the **Paper.js video annotation engine** (Flask/MongoDB), command-pattern undo/redo + ~30 shortcuts, DEXTR/SuperPixel AI-assisted selection, Razorpay billing, and Celery/Socket.IO/S3 presigned upload pipelines.

---

### Open Source

| Project | What it does | Stack | Link |
|---|---|---|---|
| [**Chillax**](https://github.com/prayushkale/chillax-app) | Event-sourced terminal & web manager for a team of AI coding agents (PM, dev, QA, release) over ACP & MCP. Prebuilt binaries + Homebrew tap. | Rust (`ratatui`, `axum`, `sqlx`), ACP, MCP | [Site](https://chillax.prayush.dev) |
| [**Agentic Workflow Kit**](https://github.com/prayushkale/agentic-workflow) | Staged, hook-enforced SDLC for Claude Code (`research → spec → parallel worktrees → review → confirmed release`) with merge locks & CI self-tests. | Bash, Python, Claude Code hooks | [Repo](https://github.com/prayushkale/agentic-workflow) |
| [**LoadCraft 3D**](https://github.com/prayushkale/loadcraft-3d) | Free, MIT 3D container, truck & tyre load planner with live 3D tire/axle load vectors, tyre lacing & printable warehouse PDFs. | TypeScript, React, Three.js, Cloudflare | [Live App](https://load.prayush.dev) |
| [**agentic-setup**](https://github.com/prayushkale/agentic-setup) | Guided, fully reversible CLI installer for coding-agent setups (Claude Code, Codex, Gemini CLI, Command Code). | TypeScript, Node CLI | [npm](https://www.npmjs.com/package/agentic-setup) |
| [**be-creative**](https://github.com/prayushkale/be-creative) | Open-source creativity-science thinking engine skill (`Originality × Effectiveness × Surprise`) for coding agents. | Markdown (`SKILL.md`) | [Repo](https://github.com/prayushkale/be-creative) |
| [**skills**](https://github.com/prayushkale/skills) | Daily agent skills with rubric evals & tests (`tiered-subagents`, `safe-disk-cleanup`, `fast-browser`, `impossible-site`). | Markdown, JS/TS, evals | [Repo](https://github.com/prayushkale/skills) |
| [**Zerodha Quick Trade**](https://github.com/prayushkale/zerodha-quick-option-buy-sell) | Fast single-user NIFTY options trading UI on Kite Connect v3 with dual CE/PE charts, auto SL/exit & inverse triggers. | React 18, Express, WebSockets | [Repo](https://github.com/prayushkale/zerodha-quick-option-buy-sell) |
| [**NiftyCasino**](https://github.com/prayushkale/nifty-casino) | Play-money NIFTY closing-auction forecasting game with live SSE streaming & a 200k-run Monte Carlo CI gate. | SvelteKit, Supabase, SSE | [Repo](https://github.com/prayushkale/nifty-casino) |

---

### Shipped Products & Active Builds

- [**Specatro**](https://play.google.com/store/apps/details?id=com.specatro.game) *(Live on Google Play · Nov 2026)* — Roguelike market-history game built in Godot 4 with synthetic charts from 328 researched events · [specatro.prayush.dev](https://specatro.prayush.dev)
- [**Nifty Chronicles**](https://niftychronicles.com) *(Publishing daily)* — Static Indian-market analysis site: daily pre-market reports, data studies, automated Remotion/Three.js video shorts, and the free book [*The Discipline of Markets*](https://niftychronicles.com/book/)
- [**YouTube Book Maker**](https://youtubebookmaker.com) *(Live)* — AWS CDK + Step Functions + Fargate pipeline turning a YouTube channel into a typeset Typst PDF/EPUB book
- [**SIH AI-Buildable Explorer**](https://sih-explorer.prayush.dev) *(Live)* — 2,758 Smart India Hackathon problems (2017–2026) scored for AI buildability, backed by a remote MCP server & hybrid semantic/BM25 search
- **In progress:** [**Localooru**](https://localooru.com) *(Rust/axum + cell-based Postgres + Tauri 2 hyper-local marketplace)* · **OI Analyzer v2** *(Cloudflare Workers/DO/D1/R2 + SvelteKit 5)* · **Deskimp** *(native macOS Swift coding-agent watcher)* · **Babu Knows Best** *(Typst book, 131 sources audited)*

---

### Technical Stack

| Layer | Technologies |
|---|---|
| **Production Core (6+ yrs)** | `Python` · `FastAPI` · `Flask` · `SQLAlchemy` · `TypeScript` · `Vue 3 / 2` · `PostgreSQL (PostGIS)` · `Redis` · `MongoDB` · `AWS (ECS, Step Functions, CDK, Lambda, S3, SQS)` · `Docker` · `NVIDIA Jetson` · `OpenTelemetry` |
| **Systems, Edge & AI Tooling** | `Rust (axum, tokio, ratatui, sqlx)` · `Cloudflare (Workers, Durable Objects, D1, R2)` · `MCP` · `ACP` · `Claude Code hooks/evals` · `SvelteKit` · `Astro` · `React` · `Three.js / WebGL` · `Godot 4` · `Tauri 2` |

---

### Recently Active Public Repos

<!-- RECENT_REPOS:START -->
- [**deskimp**](https://github.com/prayushkale/deskimp) *(Swift · Dec 2026)* — An animated imp that watches Claude Code and Codex and lets you approve them from a speech bubble, plus developer utilities and a… · [live](https://prayushkale.github.io/deskimp/)
- [**skills**](https://github.com/prayushkale/skills) *(Shell · Dec 2026)* — My personal agent skills
- [**be-creative**](https://github.com/prayushkale/be-creative) *(Docs · Dec 2026)* — Open-source creativity-science thinking engine skill (Originality × Effectiveness × Surprise) for AI coding agents.
- [**loadcraft-3d**](https://github.com/prayushkale/loadcraft-3d) *(TypeScript · Dec 2026)* — 100% free, MIT open-source 3D container, truck & tyre load planner — realistic 3D trucks, live 3D tire & axle load vectors… · [live](https://load.prayush.dev)
- [**agentic-workflow**](https://github.com/prayushkale/agentic-workflow) *(Shell · Dec 2026)* — A staged, hook-enforced SDLC kit for Claude Code: research → spec → design → parallel stories → review → confirmed release. One-line…
<!-- RECENT_REPOS:END -->

<details>
<summary><strong>More live builds, 3D experiments &amp; writing</strong></summary>

- [**Web Evolution**](https://web-evolution.prayush.dev) — One site rebuilt across 12 web eras (1990–2026) with animated transitions & view-source drawer
- [**Dangle**](https://opengame.io/g/asuhsfsr73) — 3D shadow-theatre browser game built for OpenGame Game Jam #1
- [**Aparichit**](https://aparichit.prayush.dev) — Three.js + GLSL tribute site with Claude Haiku classification & 5 languages
- [**Shakuni**](https://shakuni.prayush.dev) — 3D Mahabharata dice game with painted-folio art direction & voiced cast
- [**Ink & Film**](https://github.com/prayushkale/ink-paper-visualizer) — Three.js ink-blots streamed into continuous AI video via fal.ai WebRTC realtime
- [**BAGH**](https://bagh.prayush.dev) — 5-chapter WebGL night story of a Bengal tiger on a bioluminescent Sundarbans tideflat
- [**Warren Buffett — The Long Hill**](https://buffett.prayush.dev) — Berkshire tribute ledger with 62-ribbon WebGL compounding strata
- [**DHVANI**](https://tts.prayush.dev) — Commercial-safe Indic TTS benchmark and acoustic listening hall
- [**People of Nagpur**](https://peopleofnagpur.com) — Walkable 3D Nagpur centered on Jhansi Rani Square
- [**Full dated shipping timeline → prayush.dev/#now**](https://prayush.dev/#now)

</details>
