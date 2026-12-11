<div align="center">
  <img src="./assets/banner.svg" alt="Gnanashiva K P (@shiva-pvt) Engineering Banner" width="100%"/>
</div>

<p align="center">
  <a href="https://github.com/shiva-pvt?tab=repositories"><img src="https://img.shields.io/badge/Engineering-Systems_%26_Applied_AI-0EA5E9?style=for-the-badge&logo=github" alt="Public Repositories"/></a>
  <a href="#flagship-community-projects"><img src="https://img.shields.io/badge/Community_Impact-2_Flagship_OSS-10B981?style=for-the-badge&logo=opensourceinitiative&logoColor=white" alt="Community Impact"/></a>
  <a href="#production-engineering-suite"><img src="https://img.shields.io/badge/Standards-CI%2FCD_%C2%B7_SARIF_%C2%B7_CycloneDX-8B5CF6?style=for-the-badge" alt="Engineering Standards"/></a>
</p>

## Engineering Philosophy

I design and ship **deterministic, verifiable, and community-first software systems** across **AI Security**, **Civic Resilience**, **Financial Integrity**, and **Site Reliability Engineering**. Every flagship repository is engineered with strict invariants, automated CI verification, open-source governance (`CONTRIBUTING`, `CODE_OF_CONDUCT`, `SECURITY`), and zero-ambiguity architecture documentation.

```mermaid
flowchart LR
  A["Civic & Community Tech"] --> B["aegis-community-dispatch"]
  A --> C["civicaccess-wcag-auditor"]
  D["AI, Crypto & Supply-Chain"] --> E["sentinel-llm-firewall"]
  D --> F["aether-sbom-guard"]
  D --> M["vectorlite-semantic-index"]
  D --> N["merkleproof-audit-log"]
  G["Distributed Systems, FinTech & SRE"] --> H["ledgercore-idempotency"]
  G --> I["veriflow-dag-orchestrator"]
  G --> J["strata-zero-downtime-migrator"]
  G --> K["chronos-slo-telemetry"]
  G --> L["nexus-protocol-bench"]
  G --> O["kestrel-circuit-breaker"]
  G --> P["fluxgate-feature-flags"]
  G --> Q["quorum-raft-consensus"]
```

---

## Flagship Community Projects

| Project | Mission & Community Impact | Stack & Standards | Repository |
| :--- | :--- | :--- | :--- |
| **Aegis Community Dispatch** | Resilient emergency & mutual-aid dispatch platform with priority triage, Haversine responder routing, shelter capacity solver, and live dark-mode Command Center UI | Node.js ESM, REST API, OpenAPI 3.1, Interactive UI, `node:test`, CI | [`aegis-community-dispatch`](https://github.com/shiva-pvt/aegis-community-dispatch) |
| **CivicAccess WCAG Auditor** | Automated **WCAG 2.2 AA** accessibility, relative luminance contrast, semantic landmark, and form-label auditor for NGOs, universities, and public portals | Python 3.11, Reusable GitHub Action, SARIF 2.1.0, HTML/JSON Reports | [`civicaccess-wcag-auditor`](https://github.com/shiva-pvt/civicaccess-wcag-auditor) |

---

## Production Engineering Suite

| System | Domain | Core Capabilities | Repository |
| :--- | :--- | :--- | :--- |
| **Sentinel LLM Firewall** | AI Security | Prompt-injection scoring, Luhn/JWT/SSN PII redaction, token-bucket budget gateway & HTTP proxy | [`sentinel-llm-firewall`](https://github.com/shiva-pvt/sentinel-llm-firewall) |
| **LedgerCore Idempotency** | FinTech Core | Double-entry invariant ledger (`debits == credits`), integer minor-unit math, Stripe-style idempotency state machine | [`ledgercore-idempotency`](https://github.com/shiva-pvt/ledgercore-idempotency) |
| **VeriFlow DAG Orchestrator** | Distributed Workflows | Kahn's cycle detection, parallel topological layers, exponential backoff + jitter retries, JSON trace export | [`veriflow-dag-orchestrator`](https://github.com/shiva-pvt/veriflow-dag-orchestrator) |
| **Strata Zero-Downtime Migrator** | Database Reliability | SQL DDL safety linter blocking destructive locks, missing `CONCURRENTLY` index guards & SARIF gate | [`strata-zero-downtime-migrator`](https://github.com/shiva-pvt/strata-zero-downtime-migrator) |
| **Chronos SLO Telemetry** | SRE & Observability | Multi-window error-budget burn-rate alerting (`14.4x` / `6x` / `1x`), p50/p95/p99 latency, W3C `traceparent` | [`chronos-slo-telemetry`](https://github.com/shiva-pvt/chronos-slo-telemetry) |
| **Aether SBOM Guard** | Supply-Chain Security | CycloneDX 1.5 SBOM emission, SPDX license policy gates, Damerau-Levenshtein typosquatting detection | [`aether-sbom-guard`](https://github.com/shiva-pvt/aether-sbom-guard) |
| **Nexus Protocol Bench** | Performance Engineering | Java nanosecond JVM warmup microbenchmark harness + Python CI p99 regression gate | [`nexus-protocol-bench`](https://github.com/shiva-pvt/nexus-protocol-bench) |
| **Kestrel Circuit Breaker** | Distributed Resilience | `CLOSED / OPEN / HALF_OPEN` fault isolation with cooldown recovery and fallback hooks | [`kestrel-circuit-breaker`](https://github.com/shiva-pvt/kestrel-circuit-breaker) |
| **MerkleProof Audit Log** | Cryptography & Compliance | Domain-separated SHA-256 Merkle tree with $O(\log n)$ inclusion proofs & tamper detection | [`merkleproof-audit-log`](https://github.com/shiva-pvt/merkleproof-audit-log) |
| **VectorLite Semantic Index** | Applied AI Retrieval | L2-normalized cosine vector search with pre-search metadata filters and JSON snapshots | [`vectorlite-semantic-index`](https://github.com/shiva-pvt/vectorlite-semantic-index) |
| **FluxGate Feature Flags** | Progressive Delivery | SHA-256 consistent sticky bucketing, targeting rules & instant kill switches | [`fluxgate-feature-flags`](https://github.com/shiva-pvt/fluxgate-feature-flags) |
| **Quorum Raft Consensus** | Distributed Consensus | Java Raft election safety, up-to-date log voting checks & majority quorum commit engine | [`quorum-raft-consensus`](https://github.com/shiva-pvt/quorum-raft-consensus) |

---

## Technical Capabilities

- **Languages:** Python, TypeScript / JavaScript (Node.js), Java, SQL, HTML5 / CSS3
- **Reliability & Security:** Idempotency state machines, double-entry invariants, WCAG 2.2 AA, CycloneDX SBOMs, SARIF 2.1.0, W3C Trace Context, Multi-Window SLO Burn Rates
- **Automation & Governance:** GitHub Actions CI/CD, Reusable Actions, OpenAPI 3.1, Architecture Decision Records (ADRs), `SECURITY.md`, `CONTRIBUTING.md`, `CODEOWNERS`

---

## Collaboration & Contact

All flagship and infrastructure repositories welcome external contributors via documented Pull Request templates, `good first issue` specs, and automated CI verification.

- **Contact & Collaboration Inquiries:** [`gnanashiva07@gmail.com`](mailto:gnanashiva07@gmail.com)
- **GitHub:** [`@shiva-pvt`](https://github.com/shiva-pvt)

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=shiva-pvt&show_icons=true&theme=tokyonight&hide_border=true" alt="shiva-pvt GitHub Stats" height="165"/>
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=shiva-pvt&layout=compact&theme=tokyonight&hide_border=true" alt="shiva-pvt Top Languages" height="165"/>
</p>
