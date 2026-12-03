<div align="center">

<img src="assets/banner.svg" width="100%" alt="Ruchit Das, agentic systems engineer"/>

[![Portfolio](https://img.shields.io/badge/Portfolio-0d1117?style=flat-square&logo=vercel&logoColor=a960ff)](https://portfolio-2026-bice-three.vercel.app/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0d1117?style=flat-square&logo=linkedin&logoColor=a960ff)](https://www.linkedin.com/in/ruchit-das-ai)
[![Dev.to](https://img.shields.io/badge/Dev.to-0d1117?style=flat-square&logo=devdotto&logoColor=a960ff)](https://dev.to/rcids)

<img src="assets/project-map.svg" width="100%" alt="Map of my public repositories"/>

</div>

## About

AI engineer focused on **agentic systems** — multi-agent orchestration, local-first RAG, and the infrastructure that makes LLM agents actually reliable. I build across the stack: Python backends, LangGraph pipelines, React/Next.js frontends, and the occasional Rust tool.

- 🔭 Now: LLM evaluation, Claude Code tooling, MCP security, reinforcement learning
- 🌱 Practicing: **Harness Engineering** — treating the agent's environment as the product
- 💬 Ask me about: RAG, LangGraph, MCP servers, multi-agent design

<br/>

## Latest work

<div align="center">

<a href="https://github.com/Rcidshacker/rocket-kun"><img src="assets/card-rocket-kun.svg" width="400" alt="rocket-kun: Teaching a lunar lander to land with PPO: reward hacking, reward shaping, and copying a teacher first."/></a>
<a href="https://github.com/Rcidshacker/auditbench"><img src="assets/card-auditbench.svg" width="400" alt="auditbench: EU AI Act pre-screener that checks long technical files section by section, built on a pre-registered study."/></a>
<a href="https://github.com/Rcidshacker/Symphony"><img src="assets/card-Symphony.svg" width="400" alt="Symphony: A terminal music player that understands what you want to hear. Local files, YouTube and synced lyrics."/></a>
<a href="https://github.com/Rcidshacker/mcp-signature-firewall"><img src="assets/card-mcp-signature-firewall.svg" width="400" alt="mcp-signature-firewall: Cost and latency optimizer for an LLM attack classifier on MCP traffic. Work in progress."/></a>
<a href="https://github.com/Rcidshacker/jev-tools"><img src="assets/card-jev-tools.svg" width="400" alt="jev-tools: Claude Code plugin where a tiny decision model makes the cheap, frequent judgments. Shadow mode by default."/></a>
<a href="https://github.com/Rcidshacker/primitive-gpu"><img src="assets/card-primitive-gpu.svg" width="400" alt="primitive-gpu: Turns images into geometric shapes, with the shape search running on the GPU. CUDA port of fogleman/primitive."/></a>

</div>

- 🔗 Try it: [AuditBench Screener](https://auditbench-screener.vercel.app) · [Rocket-kun interactive chart](https://rcidshacker.github.io/rocket-kun/)
- ✍️ Write-up: [I built a Claude Code plugin around a model that only answers yes/no](https://dev.to/rcids/i-built-a-claude-code-plugin-around-a-model-that-only-answers-yesno-what-worked-what-failed-1ecj)
- 🛠️ Also recently: [architecture-planner](https://github.com/Rcidshacker/architecture-planner) · [portfolio-2026](https://github.com/Rcidshacker/portfolio-2026)
- 🤝 Contributing to: [Mitihar_dietician](https://github.com/niharika797/Mitihar_dietician), an AI-powered dietetics platform

<br/>

## How I build — Harness Engineering

> *"When things fail, don't swap the model — fix the harness."*

A harness is everything outside the model weights. Same model, different harness, fundamentally different results — so I engineer five subsystems around every agent I run:

| Subsystem | What I ship |
|---|---|
| **Instructions** | Short, routing-oriented `AGENTS.md` — a map, not a manual |
| **Environment** | `init.sh`, lockfiles, ≤3-min rebuild from scratch |
| **State** | `progress.md` + git checkpoints — the repo is the spec |
| **Execution** | WIP=1: one feature active, next unlocks only after E2E passes |
| **Feedback** | Executable definition of done — verification decides, not agent confidence |

```
objective (AGENTS.md) → init → run task ⟲ runtime feedback
        → verify: lint → tests → full E2E   (fail → loop back)
        → clean handoff (progress recorded, junk deleted, git green)
```

**Mantras I work by:** done = verification passed, not "code written" · someone in the crew must not believe you · do less but finish · give the agent a methodology, not a task.

<br/>

## Up close

<div align="center">

<a href="https://github.com/Rcidshacker/local-clara-agent"><img src="assets/card-local-clara-agent.svg" width="400" alt="local-clara-agent: Neuro-symbolic RAG agent, fully local. Hybrid memory, HyDE retrieval, self-correcting web fallback."/></a>
<a href="https://github.com/Rcidshacker/Multi-AI-Agent"><img src="assets/card-Multi-AI-Agent.svg" width="400" alt="Multi-AI-Agent: Four agents that research, write, review and publish tech articles to Dev.to on their own."/></a>
<a href="https://github.com/Rcidshacker/parkinson-speech-detection"><img src="assets/card-parkinson-speech-detection.svg" width="400" alt="parkinson-speech-detection: Cross-lingual Parkinson's detection from voice, with an 88-feature eGeMAPS pipeline."/></a>
<a href="https://github.com/Rcidshacker/autotrade-ai"><img src="assets/card-autotrade-ai.svg" width="400" alt="autotrade-ai: Multi-agent trading platform where 8 investor personas debate every trade before execution."/></a>
<a href="https://github.com/Rcidshacker/airmouse"><img src="assets/card-airmouse.svg" width="400" alt="airmouse: Gesture-controlled virtual mouse for Windows, using MediaPipe to track both hands through a webcam."/></a>
<a href="https://github.com/Rcidshacker/Obsidian-MCP-server"><img src="assets/card-Obsidian-MCP-server.svg" width="400" alt="Obsidian-MCP-server: MCP server giving Claude read and write access to an Obsidian vault: notes as agent memory."/></a>

<sub>More projects — agents, trading, CV, full-stack — on <a href="https://github.com/Rcidshacker?tab=repositories">the repos tab</a>.</sub>

</div>

<br/>

## Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,typescript,react,nextjs,fastapi,rust,flutter,pytorch,tensorflow,postgres,docker,git&theme=dark" alt="Tech stack"/>

<sub><code>+ LangGraph · DSPy · Ollama · MCP · Neo4j · pgvector</code></sub>

</div>

<br/>

## Activity

<div align="center">

<img src="assets/activity.svg" width="100%" alt="Contribution activity for the last 26 weeks"/>

<br/><br/>

<!-- Contribution snake (generated by .github/workflows/snake.yml) -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Rcidshacker/Rcidshacker/output/github-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Rcidshacker/Rcidshacker/output/github-snake.svg">
  <img alt="Contribution snake" src="https://raw.githubusercontent.com/Rcidshacker/Rcidshacker/output/github-snake-dark.svg">
</picture>

</div>
