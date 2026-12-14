# Humraah — Phase 1 Proposed Tech Stack (Open to Phase 2 Architectural Audit)

## 1. Initial Stack Proposed in Phase 1 SRS
- **Mobile Frontend:** Flutter (iOS & Android)
- **Backend API:** FastAPI (Python) hosted on Railway
- **Relational Database:** PostgreSQL via Supabase (with Row-Level Security)
- **Vector Database:** Pinecone (for RAG ingredient substitution & habits)
- **Caching:** Redis / Upstash
- **Authentication:** Firebase Authentication
- **Payments:** JazzCash / EasyPaisa
- **Wearable SDKs:** Android Health Connect & Apple HealthKit
- **AI/ML Pipeline:** TF-IDF + SVD (Surprise) + XGBoost Ranker + SentenceTransformers (`all-MiniLM-L6-v2`) + Pinecone RAG
- **Testing:** PyTest & Flutter Test

## 2. Constraints & Evaluation Criteria for Phase 2
Any stack decision or revision must satisfy:
1. **Strict Latency SLA:** Free-tier full-day plan generation in **≤ 5 seconds** (95th percentile).
2. **Team Feasibility:** Buildable by 3 BSCS students (Minal, Javaria, Syeda Aroha) within **7 two-week sprints** alongside university coursework.
3. **Budget & Free Tiers:** Must run reliably on free/student cloud tiers for FYP demo and evaluation.
4. **Academic Defensibility:** Every component choice (or change from Phase 1) must have a clear technical justification ready for the UCP FYP evaluation panel.
