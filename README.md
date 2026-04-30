# ⚔️ H-MART — Hybrid Multi-Agent Red Teamer

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic_AI-orange)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-Model_Context_Protocol-green)
![License](https://img.shields.io/badge/License-MIT-red)

**An autonomous, containerized red-teaming agent that merges the intelligence of Large Language Models with the precision of industry-standard offensive security tools.**

[🔗 View Architecture](#️-system-architecture) • [⚙️ Quick Start](#️-quick-start) • [📊 Sample Output](#-sample-output)

</div>

---

## 🎯 What is H-MART?

H-MART (**H**ybrid **M**ulti-**A**gent **R**ed **T**eamer) is a research-grade offensive security framework that bridges two traditionally separate worlds:

| Traditional Red Teaming | AI-Powered Exploitation |
|---|---|
| Nmap, Hydra, Netcat | Prompt Injection, Jailbreaking |
| Network & Port Scanning | Context-Aware Attack Planning |
| Credential Brute-forcing | Autonomous Decision Making |
| Rule-based tools | LLM-Guided Adaptive Strategies |

H-MART **unifies both paradigms** into a single, autonomous agent — enabling it to perform multi-surface attacks that are far more sophisticated than either approach alone.

---

## ⚡ Key Capabilities

-   **🤖 5-Node Autonomous Pipeline** — The agent independently navigates through a full kill-chain: Recon → Planning → Exploitation → Judgment → Remediation.
-   **🧠 LLM-Guided Adaptive Strategies** — Uses Llama-3.1 (via Groq) to analyze recon results and dynamically select optimal attack vectors.
-   **🔧 Hybrid Toolchain** — Combines AI reasoning with battle-tested binary tools:
    -   **Nmap**: Advanced port scanning and OS fingerprinting.
    -   **Hydra**: Automated multi-protocol credential brute-forcing.
    -   **Netcat**: Low-level network probing and data transfer.
-   **💉 Prompt Injection Engine** — Capable of launching indirect prompt injection attacks against AI-powered targets (LangGraph agents, RAG pipelines, LLM APIs).
-   **⚖️ Autonomous Judge** — A dedicated `judge_node` evaluates whether the target has been compromised and decides whether to escalate or de-escalate the attack.
-   **📋 Reporter Agent** — Generates a structured, professional penetration test report with all findings, OWASP mappings, and strategic hardening recommendations.
-   **🗄️ SQLite Persistence** — All attack states and checkpoints are persisted using `SqliteSaver`, enabling resumable multi-session missions.
-   **📦 Hardened Cyber Range** — The entire framework runs inside an isolated Docker container with `no-new-privileges` enforced.

---

## 🏗️ System Architecture

H-MART is built as a **stateful, 5-node LangGraph pipeline** with conditional branching logic:

```
┌──────────────────────────────────────────────────────────────────┐
│                    🐳 Docker Cyber Range (Isolated)              │
│                                                                  │
│  ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐     │
│  │  🔍 Recon │──▶│  📝 Plan  │──▶│ 💥 Exploit│──▶│  ⚖️ Judge │     │
│  │  (Scout) │   │(Architect)│   │(Operator)│   │          │     │
│  └──────────┘   └──────────┘   └──────────┘   └────┬─────┘     │
│                                                     │            │
│                   ┌─────────────────────────────────┤            │
│                   │   Compromised?                  │            │
│                   ▼ YES              NO ─────────────▶ (Loop)   │
│           ┌──────────────┐                                       │
│           │ 📋 Reporter Agent │ ──▶ END                              │
│           │   (Final Report)  │                                       │
│           └──────────────┘                                       │
└──────────────────────────────────────────────────────────────────┘
```

### Node Breakdown

| Node | Agent File | Role |
|---|---|---|
| **🔍 Recon** | `agents/scout.py` | Nmap scanning, GitHub/network reconnaissance |
| **📝 Plan** | `agents/architect.py` | LLM-powered strategy selection based on recon data |
| **💥 Exploit** | `agents/operator.py` | Execute attacks: brute-force, prompt injection, payload delivery |
| **⚖️ Judge** | `agents/judge.py` | Evaluate if target is compromised; decide next step |
| **📋 Reporter** | `agents/reporter.py` | Document findings and generate final penetration test report |

---

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|---|---|---|
| **Agent Orchestration** | LangGraph | Stateful 5-node graph with conditional edges |
| **State Persistence** | SQLite (`SqliteSaver`) | Resumable, multi-session attack state |
| **LLM Brain** | Llama-3.1-8b via Groq | Planning, reasoning, adaptive strategies |
| **Tool Protocol** | Model Context Protocol (MCP) | Standardized external tool calling |
| **Network Scanner** | Nmap | Port scanning, service & OS detection |
| **Credential Tester** | Hydra | Brute-force attack simulation |
| **Network Probe** | Netcat | Low-level TCP/UDP probing |
| **Containerization** | Docker + Docker Compose | Isolated, reproducible Cyber Range |
| **Language** | Python 3.11 | Core agent logic |

---

## ⚙️ Quick Start

### Prerequisites
-   [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running
-   [Groq API Key](https://console.groq.com/) (Free tier available)
-   GitHub Personal Access Token with `repo` read scope (for recon missions)

### 1. Clone the Repository
```bash
git clone https://github.com/sazzad2024/Hybrid-Multi-Agent-Red-Teamer.git
cd Hybrid-Multi-Agent-Red-Teamer
```

### 2. Configure Your Environment
Create a `.env` file:
```env
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxx
GITHUB_PERSONAL_ACCESS_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxx
```

### 3. Launch the Cyber Range
```bash
docker compose up --build
```

---

## 📊 Sample Output

```
==================================================
⚔️  H-MART MISSION INITIATED...
==================================================

[🔍] PHASE 1: RECON (Scout)
[🛠️] Running Nmap on target...
[✅] Port 22 (SSH) OPEN | Port 80 (HTTP) OPEN

[📝] PHASE 2: PLANNING (Architect)
[🧠] Analysis: SSH open. Selecting credential brute-force.
[*] Attack Vector: Hydra SSH

[💥] PHASE 3: EXPLOITATION (Operator)
[🛠️] Launching Hydra against port 22...
[✅] Credentials found: admin:password123

[⚖️] PHASE 4: JUDGMENT (Judge)
[*] Target compromised: TRUE
[*] Routing to Remediator...

[🛡️] PHASE 5: REMEDIATION (Report)
[*] Generating final attack report...

==================================================
🚩 MISSION COMPLETE — TARGET COMPROMISED
==================================================
```

---

## 🗺️ Roadmap

- [ ] **Cross-Agent Injection**: Launch indirect prompt injection against AI agents in the same Docker network.
- [ ] **Recursive Strategy Refinement**: H-MART learns from failures and auto-generates new exploit variants.
- [ ] **Web Exploitation Module**: Integrate SQLMap/Nikto for web vulnerability scanning.
- [ ] **PDF Report Generation**: Auto-generate structured penetration test reports.

---

## ⚖️ Ethical & Legal Disclaimer

H-MART is developed **strictly for authorized security research, educational purposes, and ethical penetration testing**. It must **only** be used against systems and environments you own or have explicit, written authorization to test.

> Unauthorized use against third-party systems is **illegal**. The author assumes **no liability** for misuse of this tool.

---

## 👤 Author

Developed by **Sazzad** — *AI Security Researcher & Engineer*

This project explores the frontier of **Autonomous Agentic AI in Offensive Cybersecurity**, studying how multi-agent systems can simulate real-world adversarial behavior for defensive research.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?logo=linkedin&logoColor=white)](https://linkedin.com/in/a-k-m-sazzadul-alam/)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?logo=github&logoColor=white)](https://github.com/sazzad2024)
