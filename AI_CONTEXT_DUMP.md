# HUSTLERSHIELD — PROJECT MEMORY & CONTEXT DUMP
*Use this file to instantly restore AI memory in future chat sessions.*

## 1. Project Context
- **Team Name:** Team Codengers
- **Event:** Bank of India (BOI) PSB Cybersecurity, Fraud & AI Hackathon 2026
- **Problem Statement:** PS-2 (Mule Account Detection & Prevention)
- **Team Members:** 4 (First-year CSE students)
- **Development Strategy:** 100% AI-generated code (Claude/Cursor/Copilot), Open-Source First, No Fixed Roles (Feature-Track based).
- **Core Principle:** Simple monorepo, independent vertical slices, fast iteration.

---

## 2. Master Architecture (11 Layers)
The system is designed to detect and interdict mule accounts with a hybrid AI approach.
- **Layer 0 (Account Lifecycle Intelligence):** Behavioral biometrics at onboarding, DPDP compliance, baseline profiling.
- **Layer 1 (Multi-Source Ingestion Gateway):** C++ pipeline processing 11 data streams (ISO 20022, ISO 8583, CERT-In, I4C, etc.).
- **Layer 2 (Kafka + Faust + Redis):** Stream processing, Shadow Balance Matrix (Redlock) to prevent double-spends due to CBS lag. 
- **Layer 3 (Hybrid ML Engine):** 
  - Model A (LightGBM - 40%): Historical Mule Pattern Engine.
  - Model B (River ML - 25%): Zero-Day & Concept Drift Engine.
  - Model C (Behavioral - 20%): Account anomaly detection.
  - Model D (APP Fraud & Senior - 15%): Detects Authorized Push Payment fraud (invisible to other models).
- **Layer 4 (Neo4j Graph Engine):** Detects 6 mule ring topologies (Star, Chain Layering, Fan-Out, Device Sharing, Phone Reuse, APK Clusters).
- **Layer 5 (Customer Trust Ledger):** Dynamic thresholding to prevent false-positive alert fatigue.
- **Layer 6 (Vulnerable Customer Protection):** Senior citizen cooling windows, Trusted Person framework, Kill Switch.
- **Layer 7 (Progressive Interdiction):** 5-tier response (Auto-Clear → Watch → Soft Throttle → V-KYC Step-Up → Partial Lien).
- **Layer 8 (Investigator Dashboard):** React/Tremor UI with SHAP waterfall charts for explainability.
- **Layer 9 (Regulatory Output Engine):** Deterministic (No LLM) generation of FIU-IND STRs and CERT-In reports.
- **Layer 10 (Immutable Audit):** PostgreSQL logging, insider threat detection.

---

## 3. Task Division Strategy (The 4 Tracks)
Any team member can pick any track. They use specific AI prompts to fork and customize open-source boilerplates.
- **Track A (ML Model + SHAP):** Train LightGBM model from Kaggle notebooks, handle extreme imbalance with SMOTE, serve via FastAPI.
- **Track B (Backend API + Rules Engine):** FastAPI + PostgreSQL. Receives ML scores, applies the 5-tier interdiction, manages the Trust Ledger.
- **Track C (Frontend Dashboard):** React + Tremor UI. Displays alerts, SHAP risk breakdowns, graph visualizations, and action buttons.
- **Track D (Graph Detection + Simulator):** Neo4j + Python Faker. Generates realistic banking transaction data with injected mule patterns, and runs Cypher queries to detect them.

---

## 4. API Schema Standard (Pydantic V2)
All services communicate via strict Pydantic V2 schemas. Any payload not matching the schema is rejected with HTTP 422.
*Key Models:*
- `TransactionInput`: 18 PS-2 specified features + engineered features (velocity, amounts, behavioral, network).
- `InferenceResponse`: Contains `ensemble_risk_score`, `model_scores`, `graph_analysis`, `top_shap_features`, and `external_signals`.

---

## 5. Generated Deliverables
The following core documents have been generated and saved:
1. **Solution Approach PDF** (`HustlerShield_BOI_Submission_FINAL-2.pdf`)
2. **Master Architecture HTML/PDF** (`architecture.html`, `HustlerShield_MasterArchitecture.pdf`)
3. **Task Board HTML/PDF** (`task-board.html`, `HustlerShield_TaskBoard_TeamCodengers.pdf`)
4. **Shared Schemas** (`hustlershield/shared/schemas/intelligence.py`)

## 6. How to Use This Memory File Next Time
Simply upload this file (`AI_CONTEXT_DUMP.md`) into your next AI chat session and say: 
*"Read this context file. I am working on Track [A/B/C/D] for HustlerShield. Help me write the code for [Specific Task]."*
