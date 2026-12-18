<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img alt="Prayush Kale — Full Stack Engineer" src="assets/header-light.svg" width="100%">
</picture>

**Full Stack Engineer** with 6+ years shipping production SaaS and event-driven distributed systems end to end. Built a ~137k-line TypeScript front-end SPA from commit one and served as #2 contributor to a 500+ endpoint Python/FastAPI and PostgreSQL backend on AWS, strong in system design, REST APIs, React/Vue, testing and monitoring. Based in Nagpur, India (open to relocation).

[prayush.dev](https://prayush.dev) · [Résumé (PDF)](https://prayush.dev/resume/Prayush_Kale_Resume.pdf) · [LinkedIn](https://www.linkedin.com/in/prayushkale/) · [contact@prayush.dev](mailto:contact@prayush.dev)

---

### Experience

**Full Stack Engineer · Self-employed** · Jun 2026 – Present · Nagpur, India
- Architected [YouTubeBookMaker.com](https://youtubebookmaker.com) on AWS CDK (5 stacks): Step Functions, 15 Python Lambdas, Fargate/ECS, DynamoDB, S3, SQS, CloudWatch alarms (148 tests); also shipped [NiftyChronicles.com](https://niftychronicles.com) and [Specatro](https://play.google.com/store/apps/details?id=com.specatro.game).
- Direct AI agents against self-written specs, system design docs and automated testing gates to ship full stack apps.

**Full Stack Engineer · AIMonks (SpotGenius)** · Mar 2022 – Jun 2026 · Remote
Smart-parking SaaS: 19-service event-driven microservices platform (FastAPI, Kafka, PostgreSQL, Redis, AWS ECS).
- Built the Vue 3 front-end admin (~137k-line TypeScript SPA, HTML5/CSS3) from commit one and drove the Vue 2 to Vue 3 migration; top contributor to both admins (45% of commits each) and author of front-end conventions.
- Designed and built the 5-report Parking Reporting Suite (Vue 3, FastAPI, PostgreSQL): Occupancy, Sessions (Sankey), Violations, Permit Usage and LPR Accuracy, with drill-downs, CSV exports and scheduled emails.
- Owned alerts, LPR, permits, reporting and device-management REST APIs in the central Python/FastAPI service (500+ endpoints, 100+ SQLAlchemy models); #2 of 10+ contributors, authoring 260+ Alembic migrations.
- Rebuilt DigiMap real-time lot monitoring in Vue 3 with switchable Google Maps and Konva renderers, multi-level views, timeline, search, Vite chunking and Mixpanel retry-based analytics.
- Diagnosed a production Huey queue backlog where hung PostgreSQL queries starved workers; led root-cause analysis and fixed it with statement timeouts, task expiry/locking, idempotent deletes with alerts and dedup.
- Shipped a unified multi-plate permit model (CSV bulk upload, duplicate-merge, concurrent-vehicle limits, 5,000-row / 6 MB guardrails), the alert workflow UI and an end-to-end LPR/alert Testing Tool.
- Delivered ~650 Agile tickets across backend and front-end repos; required for code reviews across all three, served on migration-failure escalation, shipped CI/CD hotfixes for operational excellence and led mentoring.

**Full Stack Engineer · AIMonks (NeuralMarker)** · Jan 2021 – Feb 2022 · Remote
Multi-tenant AI data-annotation SaaS: image/video labeling, AI pre-labeling, quality review and billing.
- Built the Video Annotation Engine end to end: frame-indexed Flask/MongoDB REST APIs, Vue 2 / PaperJS canvas player with per-frame timeline, copy-across-frames, command undo/redo and keyboard shortcuts.
- Moved report generation to Celery async workers, added Socket.IO live updates and shipped direct-to-S3 uploads via AWS Lambda presigned URLs.

**Co-founder & Engineer · Bootstrapped fintech startup** · Feb 2020 – Nov 2020 · Nagpur, India
- Built a market-analysis web app (React, Redux, Material UI, JavaScript, HTML5, CSS3) scraping NSE data into sortable NIFTY stock heat-maps, index-weight views and a market-sentiment indicator used by early testers ([tools-for-market-analysis](https://github.com/prayushkale/tools-for-market-analysis)).

**Assistant Systems Engineer · Tata Consultancy Services** · Jun 2018 – Dec 2019 · Hyderabad, India
- Triaged production incidents for a major U.S. banking client, driving root-cause analysis and operational excellence.

### Skills

| | |
|---|---|
| **Languages** | TypeScript · JavaScript (ES6+) · Python · SQL · HTML5 · CSS3 |
| **Front-End & UI** | React · Vue 3 · Redux · Pinia · Vuetify · Vite · Konva · PaperJS · Highcharts · ChartJS · Google Maps |
| **Backend & Data** | FastAPI · Flask · Node.js · SQLAlchemy · Alembic · Celery · Huey · REST APIs · WebSockets · SSE · Microservices · PostgreSQL (PostGIS) · DynamoDB · Redis · MongoDB · Kafka |
| **Cloud** | AWS (ECS, Fargate, Lambda, Step Functions, CDK, S3, SQS, CloudWatch) · Docker · CI/CD · New Relic |
| **Testing & AI** | pytest · Vitest · Playwright · CI gates · AI Agents (Claude Code, Claude API) · System Design · Agile SDLC |

---

### Products I run

| | |
|---|---|
| [**Specatro**](https://play.google.com/store/apps/details?id=com.specatro.game) | A roguelike built from real market events: call UP or DOWN, then learn why it moved. Live on Google Play. |
| [**NiftyChronicles**](https://niftychronicles.com) | Daily pre-market NIFTY analysis, long-form data studies and automated market videos. |
| [**YouTubeBookMaker**](https://youtubebookmaker.com) | Turns a YouTube channel into a book: every video read, distilled and typeset as PDF and EPUB. |

YouTube: [@niftychronicles](https://www.youtube.com/@niftychronicles) · [@prayushkale](https://www.youtube.com/@prayushkale) · [@truescamshorts](https://www.youtube.com/@truescamshorts)
Free books: [The Discipline of Markets](https://niftychronicles.com/book/) · [Babu Knows Best?](https://niftychronicles.com/babu-knows-best)

### My projects

1. [**Zerodha Quick Trade**](https://github.com/prayushkale/zerodha-quick-option-buy-sell): a fast personal options-trading terminal on the Kite Connect API.
2. **Market OI Analyzer** (private code, [demo on prayush.dev](https://prayush.dev/#my-projects)): live NIFTY / BANKNIFTY / SENSEX open interest, market depth and trade signals.
3. [**Tools for Market Analysis**](https://github.com/prayushkale/tools-for-market-analysis): my 2020 startup's product. NSE heat-maps, index weights and a sentiment signal.
4. [**My first portfolio**](https://github.com/prayushkale/portfolio): the portfolio I had before this one ([live](https://portfolio.prayush.dev)).

### Vibe coded

Built by directing AI coding agents: I set the idea and the spec, then review and ship. Ranked by how useful they are.

1. [**Aparichit**](https://aparichit.prayush.dev): the website of the Unknown from the film Anniyan / Aparichit, rebuilt as a 3D site you can confess to.
2. [**Chillax**](https://github.com/prayushkale/chillax-app): you are the stakeholder; a team of AI coding agents runs the company. ([site](https://chillax.prayush.dev))
3. [**Deskimp**](https://github.com/prayushkale/deskimp): a Mac menu-bar imp that brings Claude Code and Codex permission prompts to your pointer, plus 66 offline tools.
4. [**LoadCraft 3D**](https://github.com/prayushkale/loadcraft-3d): a free 3D planner for loading containers, trucks and tyres, with printable PDFs. ([live](https://load.prayush.dev))
5. [**Free Alternatives**](https://github.com/prayushkale/free-alternatives): a reviewed index of free and open-source tools that replace paid software. ([live](https://free-alternatives.pages.dev))
6. [**agentic-setup**](https://github.com/prayushkale/agentic-setup): one command sets up your coding agents, and every step can be undone. ([npm](https://www.npmjs.com/package/agentic-setup))
7. [**Agentic Workflow Kit**](https://github.com/prayushkale/agentic-workflow): a staged, hook-enforced workflow for Claude Code, from research to release.
8. [**SIH AI-Buildable Explorer**](https://sih-explorer.prayush.dev): 2,758 Smart India Hackathon problem statements, scored for how buildable they are with AI.
9. [**Easy Recommendations**](https://github.com/prayushkale/easy-recommendations): a LinkedIn recommendation without the blank text box.
10. [**Trading Strategy Research**](https://strategies.prayush.dev): 1,043 strategies Indian retail traders trade, analysed and searchable.
11. [**DHVANI**](https://tts.prayush.dev): a listening hall for Indic text-to-speech voices.
12. [**Web Evolution**](https://web-evolution.prayush.dev): one website rebuilt in every era of the web, 1990 to 2026.

<details>
<summary><strong>23 more, ranked</strong></summary>

13. [KidNames](https://kid-names.prayush.dev): baby names with meaning from across the world.
14. [Tatkal Trainer](https://github.com/prayushkale/tatkal-trainer): race 50,000 simulated bots at 10:00:00. ([live](https://tatkal.prayush.dev))
15. [MCP X-ray](https://mcp-xray.prayush.dev): a baggage-scanner game for spotting malicious MCP tool descriptions.
16. [NiftyCasino](https://github.com/prayushkale/nifty-casino): a play-money game on how NIFTY settles in the closing auction.
17. [Anonymous Chat](https://anonymous-chat.prayush.dev): talk to a random stranger. No accounts, no history.
18. [Shakuni: The Game of Dice](https://shakuni.prayush.dev): play dice against Shakuni. You will lose.
19. [LAGORI ’94](https://patch.gg/games/prayush/lagori-94): 3D multiplayer Lagori (seven stones) for up to 32 players.
20. [Dangle](https://opengame.io/g/asuhsfsr73): balance heirloom curios on a hanging mobile while a cat prowls.
21. [Shoo](https://opengame.io/g/8bcuypypjf): stringing the village line on Diwali night.
22. [Ink & Film](https://github.com/prayushkale/ink-paper-visualizer): ink blots become one continuous AI film.
23. [Magic Pencil](https://github.com/prayushkale/magic-pencil-app): draw a sketch and it becomes a short film.
24. [Viral Song skill](https://github.com/prayushkale/skills/tree/main/viral-song): an agent skill for writing songs meant to spread.
25. [be-creative](https://github.com/prayushkale/be-creative): a creativity-science thinking skill for AI coding agents.
26. [BAGH](https://bagh.prayush.dev): a night story of a Bengal tiger on a glowing Sundarbans tideflat.
27. [Warren Buffett: The Long Hill](https://buffett.prayush.dev): Berkshire's compounding as 62 ribbons of rising strata.
28. [Premium Melt](https://melt.prayush.dev): how option premium evaporates in one NIFTY week, as a 3D terrain.
29. [STD Booth for AI Agents](https://std-booth.prayush.dev): bills an AI agent's growing context like an STD/PCO booth.
30. [Review Queue](https://review-queue.prayush.dev): five coding agents open PRs; you are the only reviewer.
31. [Antenna on the Roof](https://antenna.prayush.dev): turn the antenna until someone downstairs yells AAYA.
32. [Take Me To Random IP](https://random-ip.prayush.dev): a 3D slot machine that spins out a random IPv4 address.
33. [Wink: The Complete Discography](https://wink-discography.prayush.dev)
34. [Takako Okamura Discography](https://takako-okamura.prayush.dev)
35. [Anri Discography](https://anri-discography.prayush.dev)

</details>
