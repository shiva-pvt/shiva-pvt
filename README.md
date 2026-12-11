<div align="center">
  <img src="./assets/banner.svg" alt="Gnanashiva K P (@shiva-pvt) Engineering Banner" width="100%"/>
</div>

<p align="center">
  <a href="https://github.com/shiva-pvt?tab=repositories"><img src="https://img.shields.io/badge/Systems_Portfolio-Applied_AI_%C2%B7_FinTech_%C2%B7_Civic-0EA5E9?style=for-the-badge&logo=github" alt="Portfolio"/></a>
  <a href="#flagship-community-projects"><img src="https://img.shields.io/badge/Open_Source-WCAG_2.2_%C2%B7_SARIF_%C2%B7_OpenAPI_3.1-10B981?style=for-the-badge&logo=opensourceinitiative&logoColor=white" alt="Open Source"/></a>
  <a href="mailto:gnanashiva07@gmail.com"><img src="https://img.shields.io/badge/Contact-gnanashiva07%40gmail.com-8B5CF6?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>
</p>

<div align="center">
  <img src="./assets/systems-matrix.svg" alt="Architectural Guarantees and Verified Invariants" width="100%"/>
</div>

---

## Flagship Community Projects

| Project | Problem & Real-World Impact | Architecture & Standards | Latest Release |
| :--- | :--- | :--- | :--- |
| [**Aegis Community Dispatch**](https://github.com/shiva-pvt/aegis-community-dispatch) | Zero-dependency emergency & mutual-aid coordination engine with SLA triage, Haversine geospatial responder routing, shelter capacity solver, and live tactical radar UI | Node.js ESM, REST + RFC-4180 CSV Export, OpenAPI 3.1, Dockerfile, ADR-0001, CI | [`v1.2.0`](https://github.com/shiva-pvt/aegis-community-dispatch/releases/tag/v1.2.0) |
| [**CivicAccess WCAG Auditor**](https://github.com/shiva-pvt/civicaccess-wcag-auditor) | Automated **WCAG 2.2 AA** accessibility & sRGB contrast verification CLI + reusable GitHub Action for NGOs, universities, and municipal web portals | Python 3.11, SARIF 2.1.0, HTML/JSON/Table Reporters, Reusable Action, Dockerfile, ADR-0001 | [`v1.2.0`](https://github.com/shiva-pvt/civicaccess-wcag-auditor/releases/tag/v1.2.0) |

---

## Production Systems & Security Suite

```mermaid
flowchart LR
  A["Civic & Accessibility"] --> B["aegis-community-dispatch"]
  A --> C["civicaccess-wcag-auditor"]
  D["AI, Crypto & Supply Chain"] --> E["sentinel-llm-firewall"]
  D --> F["aether-sbom-guard"]
  D --> G["merkleproof-audit-log"]
  D --> H["vectorlite-semantic-index"]
  I["Distributed Systems, FinTech & SRE"] --> J["ledgercore-idempotency"]
  I --> K["veriflow-dag-orchestrator"]
  I --> L["strata-zero-downtime-migrator"]
  I --> M["chronos-slo-telemetry"]
  I --> N["kestrel-circuit-breaker"]
  I --> O["fluxgate-feature-flags"]
  I --> P["nexus-protocol-bench"]
  I --> Q["quorum-raft-consensus"]
```

| Domain | System | Core Engineering Guarantee | Repository |
| :--- | :--- | :--- | :--- |
| **AI Security** | **Sentinel LLM Firewall** | Prompt-injection risk scoring, Luhn-checked PII redaction & token-bucket budgets | [`sentinel-llm-firewall`](https://github.com/shiva-pvt/sentinel-llm-firewall) |
| **Supply Chain** | **Aether SBOM Guard** | CycloneDX 1.5 SBOM emission, SPDX license gates & Damerau-Levenshtein typosquatting | [`aether-sbom-guard`](https://github.com/shiva-pvt/aether-sbom-guard) |
| **Cryptography** | **MerkleProof Audit Log** | Domain-separated SHA-256 Merkle tree with $O(\log n)$ inclusion proofs & tamper detection | [`merkleproof-audit-log`](https://github.com/shiva-pvt/merkleproof-audit-log) |
| **Applied AI** | **VectorLite Semantic Index** | L2-normalized cosine similarity search with pre-search metadata filtering | [`vectorlite-semantic-index`](https://github.com/shiva-pvt/vectorlite-semantic-index) |
| **FinTech Core** | **LedgerCore Idempotency** | BigInt double-entry ledger (`debits == credits`) & SHA-256 idempotency conflict guards | [`ledgercore-idempotency`](https://github.com/shiva-pvt/ledgercore-idempotency) |
| **Workflows** | **VeriFlow DAG Orchestrator** | Kahn's cycle detection, parallel topological layers & exponential-backoff retries | [`veriflow-dag-orchestrator`](https://github.com/shiva-pvt/veriflow-dag-orchestrator) |
| **Databases** | **Strata Zero-Downtime Migrator** | SQL DDL safety linter blocking table locks, unsafe `NOT NULL` & destructive drops | [`strata-zero-downtime-migrator`](https://github.com/shiva-pvt/strata-zero-downtime-migrator) |
| **SRE** | **Chronos SLO Telemetry** | Multi-window burn-rate alerting (`14.4x` / `6x` / `1x`), percentiles & W3C `traceparent` | [`chronos-slo-telemetry`](https://github.com/shiva-pvt/chronos-slo-telemetry) |
| **Resilience** | **Kestrel Circuit Breaker** | `CLOSED / OPEN / HALF_OPEN` state machine with cooldown recovery & fallbacks | [`kestrel-circuit-breaker`](https://github.com/shiva-pvt/kestrel-circuit-breaker) |
| **Delivery** | **FluxGate Feature Flags** | SHA-256 sticky rollout bucketing (`0.01%` granularity), rule engine & kill switches | [`fluxgate-feature-flags`](https://github.com/shiva-pvt/fluxgate-feature-flags) |
| **Performance** | **Nexus Protocol Bench** | Java JIT-warmed nanosecond microbenchmarks + Python CI `p99` regression gate | [`nexus-protocol-bench`](https://github.com/shiva-pvt/nexus-protocol-bench) |
| **Consensus** | **Quorum Raft Consensus** | Java Raft leader election safety, up-to-date log voting & quorum commit verification | [`quorum-raft-consensus`](https://github.com/shiva-pvt/quorum-raft-consensus) |

---

## Core Engineering Stack & Standards

- **Languages & Runtimes:** Python 3.11+, TypeScript / JavaScript (Node.js ESM), Java 21+, SQL, HTML5 / CSS3
- **Production Standards:** OpenAPI 3.1, SARIF 2.1.0, CycloneDX 1.5, WCAG 2.2 AA, W3C Trace Context, RFC-4180, ADRs, Docker, GitHub Actions CI/CD
- **Open-Source Governance:** Every flagship ships with `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `CODEOWNERS`, and automated PR/Issue templates.
- **Contact:** [`gnanashiva07@gmail.com`](mailto:gnanashiva07@gmail.com) · [`@shiva-pvt`](https://github.com/shiva-pvt)
