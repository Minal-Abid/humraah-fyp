# Humraah (Group F26CS018) — SDS Phase 2 Walkthrough, Viva Mastery & Scope Reality Check

This guide helps all three team members (**Minal Abid**, **Javaria Amir**, **Syeda Aroha Zainab**) understand every section of `docs/Humraah_F26CS018_SDS_Phase2.docx`, review the Phase 1 -> Phase 2 architectural decisions, defend any technical or database question in front of the UCP FYP panel, and focus Sprint 3–7 effort on what secures an **A grade**.

---

## Part 1: Heading-by-Heading Breakdown of SDS Phase 2

| UCP Template Section | What It Means & Why It Matters | Traceability to Phase 1 SRS (`Humraah_Phase1_SRS.pdf`) | Exact Humraah Design Choices (Review & Approve) |
| :--- | :--- | :--- | :--- |
| **Cover & Title Page + Team Table** | Official UCP identity metadata, supervisor sign-off block, and Scrum member roles. | Matches SRS pp. 1–2 (`F26CS018`, Dr. Rabia Tehseen, Minal as Scrum Master). | Version `2.0`; explicit per-member module ownership aligned with Sprint 1–7 US assignments. |
| **Revision History & Sprint Log** | Audit trail showing how the system specification matured across Phase 1 and Phase 2 sprints. | Continues SRS v1.0 (18/11/2026) and v1.1 (14/12/2026). | Added Version `2.0` (`Sprint 2 — Dec 2026–Jan 2027`) summarizing the four Phase 2 architectural audit refinements. |
| **Previous Phases Feedback** | Proves the team resolved every Idea Defence critique (23/07/2026, Sr. # CS-24) with concrete design artifacts. | Directly answers the 3 Idea Defence critiques from SRS p. 4. | Embedded original Outlook feedback emails (`Figure 0.1`) + 4-row traceability matrix showing SRS resolution -> SDS implementation (Expert Portal + `pg_cron`, Wearable Adapter, 3-Pillar Orchestrator, Auth/Vector consolidation). |
| **Abstract** | Concise 3-paragraph executive summary of problem, architecture, and deliverables (not an introduction). | Grounded in SRS N=39 survey (89.7% dissatisfied, 94.9% generic advice, 47.4% multi-app). | Summarizes Layered Modular Monolith, offline ML + ONNX + `asyncio.gather` (<= 5s SLA), freemium 24h Expert Portal, 14 tables, and 20 API endpoints. |
| **1. System Architecture** *(1.1 High-Level, 1.2 Diagram, 1.3 Components)* | Defines the system style (Monolith vs Microservices), visual map (`Figure 1.1`), and one-sentence component roles. | Replaces SRS p. 19 (`Firebase Auth + Pinecone + Railway`) with audited free-tier architecture. | **Key Team Review Item:** Chose **Layered Modular Monolith** (FastAPI Docker) + **Supabase Auth (GoTrue) + RLS** (replacing Firebase Auth) + **Supabase `pgvector`** (replacing Pinecone) + **Flutter Web** for Expert/Admin Portal + **`pg_cron`** for 24h SLA. |
| **2. Mapping Design to User Stories** | Traceability matrix linking every functional user story to concrete UI, backend, and DB components. | Covers all 13 stories (`US-01`..`US-13`) and `EP-01`..`EP-08` from SRS Section 2.3. | Maps each `US-xx` to its exact Flutter view, FastAPI service/router, and PostgreSQL table(s). |
| **3. Detailed System Design** *(3.1 Modules, 3.2 Data Flows)* | Breaks big blocks into 6 internal code modules and traces step-by-step runtime data paths. | Implements `FR-01`..`FR-20` and `NFR-P1`, `NFR-R3`, `NFR-R5`. | Six modules (Auth/RBAC/Admin, 8-Constraint Profiler, Hybrid AI Orchestrator, Expert 24h SLA, Meal Discovery, Wearables) + 3 explicit runtime flows (Free <= 5s, Premium 24h SLA, ONNX Substitution + 8 PM Check-In loop). |
| **4. UML Diagrams** *(4.1–4.4)* | Standard behavioral and structural blueprints: Use Case (`4.1`), Class (`4.2`), Sequence (`4.3`), Activity (`4.4`). | Expands SRS Section 3.1 Use Case Diagram (`UC-01`..`UC-13`) with `UC-13` Admin approval + behavioral models. | Rendered via PlantUML (`Figures 4.1–4.5`): stick-figure actors + boundary box, 17-class model including `RecipeIngredient` & `PaymentGatewayInterface`, two sequence diagrams (Free <= 5s & Premium 24h SLA), and Activity loop. |
| **5. Database Design (ERD)** *(5.1 Chen ERD, 5.2 Schema Tables)* | Conceptual Chen ERD (`5.1`) and normalized relational schema (`5.2`) with exact SQL types, PKs, FKs, and checks. | Persists all SRS entities (`constraint_profiles`, `daily_plans`, `evening_checkins`, `wearable_logs`, `expert_reviews`, etc.). | **Key Team Review Item:** Added **`recipe_ingredients`** (Table 5.2.5) to resolve `Recipe <-> Ingredient` (`M:N`) into strict 3NF; kept `diet_payload`/`fitness_payload`/`wellness_payload` as `JSONB` in `daily_plans` for single-query morning reads. |
| **6. API Design** | Formal frontend-backend HTTP contracts (Endpoint, Method, Input, Output). | Exposes every `FR-01`..`FR-20` workflow cleanly. | 20 versioned `/api/v1/...` FastAPI routes with Supabase Bearer JWTs and standardized JSON payloads. |
| **7. UI/UX Design** *(7.1–7.3)* | Low-fidelity wireframes, screen navigation flow (`Figure 7.1`), and high-fidelity mockups. | Connects to Sprint 1 Figma prototypes (`DOC-FIGMA-01`, validated with UI/UX instructor). | Added PlantUML Screen Navigation Flow (`Figure 7.1`) covering both Flutter Mobile and Flutter Web Expert/Admin portals; 7.1 and 7.3 reference the Sprint 1 Figma frames. |
| **8. Sprint-wise Design Evolution** | Shows how design choices improved across Sprints 1–7 in response to testing and audits. | Tracks Sprint 1–7 roadmap from SRS Section 2.5. | Explains why Sprint 2 consolidated Firebase/Pinecone -> Supabase and PyTorch -> ONNX, and how Sprint 6 was de-risked using Flutter Web + `pg_cron`. |
| **9. Unit & Integration Testing + 9.1 Version Control** | Proves automated module verification (PyTest + Flutter Test), integration sequence, and Git PR discipline. | Directly traces SRS Sections 5.2 (Unit Tests), 5.3 (Acceptance Criteria), and 5.7 (Git workflow). | Includes UCP-required summary bullets (*Unit Level*, *Integration Sequence*, *Integration Result*) + 9 unit test rows, 6 integration scenarios, and active Sprint 2 `feature/US-03-diet-plan` Git workflow table. |
| **10. Design Quality Attributes** | Explains how the architecture satisfies Scalability, Security, Performance, Reliability, and Maintainability. | Maps directly to SRS Section 4 (`NFR-R1..R5`, `NFR-P1..P5`, `NFR-U1..U5`, `NFR-S1/S2`, `NFR-M1/M2`, `NFR-L1`). | Gives concrete mechanisms: offline precompute + Redis (performance), PgBouncer + stateless workers (scalability), TLS 1.3 + RLS + PECA 2016 disclaimer (security), `asyncio.gather(return_exceptions=True)` (fault isolation). |
| **11. Deployment Considerations** | Hosting topology, DB engine, caching, secrets, and CI/CD pipeline. | Evolves SRS Railway/Firebase/Pinecone notes into zero-cost student-tier cloud deployment. | Render/Railway Docker (~350 MB image, < 250 MB RAM, active-hours keep-alive ping), Vercel/Cloudflare Pages for Flutter Web, Supabase Free/Pro Tier, Upstash Redis, GitHub Actions CI. |
| **12. Future Enhancements** | Honest scope boundary listing post-FYP features deferred beyond the 7 sprints. | Protects core FYP delivery against Risk R-08 (scope creep). | Defers live SECP/NTN JazzCash merchant settlement, vendor self-service dashboards, Urdu voice coaching, lab report OCR, and multi-week periodization. |
| **13. Revised Project Plan** | Updated 7-sprint / 78-point schedule and Gantt/Burndown chart (`Figure 13.1`). | Matches SRS Sections 2.4–2.5 (78 total points across 7 sprints). | Shows Sprints 1–2 complete (25 pts done, 53 remaining) and fixes the Sprint 1 burndown arithmetic cleanly (`78 -> 71 -> 53 -> ... -> 0`). |
| **References & Appendix A (Glossary)** | IEEE citations + clear definitions of all technical/domain terms. | Builds on SRS Section 7 & Appendix A. | 22 IEEE references + 28 glossary entries (cross-referencing `pgvector` superseding Pinecone). |
| **Appendix B: Retrospective & SDP Meeting Report** | Honest Sprint 2 team reflection + official UCP advisor meeting log sheet. | Continues Sprint 1 Retrospective (SRS Appendix B) and Meeting Report. | Sprint 2 retro (Javaria facilitating, `TEST-02-LOAD` carried forward cleanly), RoboCart example completely removed, F26CS018 team metadata pre-filled in Meeting Report. |

---

## Part 2: Technical Concepts & Viva Defense Cheat Sheet

### 1. TF-IDF (Term Frequency – Inverse Document Frequency)
- **Plain-English Explanation:** Scores how relevant a recipe's ingredients/tags are to the user's pantry and preferences by rewarding rare, distinctive ingredients (e.g., *palak*, *besan*, *oats*) and down-weighting ubiquitous ones (*salt*, *water*).
- **Role in Humraah:** Stage 2 of `DietEngine` (after SQL hard-filtering removes non-Halal, allergenic, and over-budget recipes). Converts user pantry + health profile + recipe ingredient text into sparse vectors and ranks candidates by cosine similarity in **< 5 ms**.
- **Viva Q&A:**
  - *Q: Why use TF-IDF instead of sending everything to an LLM?*
  - *A:* LLMs add 2–5 seconds of network latency, cost money per token, and hallucinate Pakistani prices/calories. Precomputed TF-IDF over curated recipes runs in-memory in milliseconds with deterministic PKR costs.

### 2. Collaborative Filtering via SVD (Singular Value Decomposition / Surprise)
- **Plain-English Explanation:** Discovers hidden taste patterns across users by factoring a `Users x Recipes` rating/adherence matrix into low-rank latent factors (e.g., "users who consistently finish high-protein desi breakfasts also tend to adhere to daal-based lunches").
- **Role in Humraah:** Re-ranks candidate meals using `evening_checkins` adherence history—**activated only after a user logs >= 7 days of check-ins**, retrained nightly offline.
- **Viva Q&A:**
  - *Q: How do you solve the cold-start problem on Day 1 when a new user has zero ratings?*
  - *A:* Directly addressed in Risk R-02: Days 1–6 rely 100% on SQL hard-filtering + TF-IDF content similarity + XGBoost using the 8-constraint onboarding profile; SVD collaborative weights blend in smoothly only once 7+ days of check-ins exist.

### 3. XGBoost Ranker (Multi-Constraint Gradient-Boosted Trees)
- **Plain-English Explanation:** An ensemble of small decision trees trained sequentially where each tree corrects the ranking errors of previous trees, combining multiple numeric and categorical features simultaneously.
- **Role in Humraah:** Takes the shortlisted candidate meals and scores them across all **8 constraint dimensions** at once (PKR budget headroom, calorie/protein gap, prep time for routine type, mood/energy, cycle-phase iron boost, TF-IDF score, SVD score) to pick the final 5-meal daily slate in ~30 ms.
- **Viva Q&A:**
  - *Q: Why not just write `if/else` rules instead of XGBoost?*
  - *A:* `if/else` rules work for hard safety guards (Halal, allergies, strict budget cap—which we **do** enforce in SQL first!), but they fail when balancing soft trade-offs like prep time vs. protein density vs. mood vs. leftover budget. XGBoost learns optimal non-linear weights across all 8 dimensions without brittle nested conditionals.

### 4. `all-MiniLM-L6-v2` Embeddings + ONNX Runtime
- **Plain-English Explanation:** `all-MiniLM-L6-v2` is a compact 6-layer Transformer model that converts any text (like *"maida"* or *"greek yogurt"*) into a **384-dimensional vector** capturing semantic meaning. **ONNX Runtime** is a lightweight C++ inference engine that runs that model without loading heavy PyTorch libraries.
- **Role in Humraah:** Powers `US-04` (On-Demand Ingredient Substitution). Recipe and ingredient embeddings are precomputed offline in Colab; at runtime, only the user's unavailable ingredient / pantry text is embedded on the fly.
- **Viva Q&A:**
  - *Q: Why switch from PyTorch (Phase 1) to ONNX Runtime (Phase 2)?*
  - *A:* PyTorch + `sentence-transformers` consumes ~1.5–1.8 GB RAM and crashes 512 MB free-tier containers (Render/Railway). Quantized ONNX Runtime uses **~90 MB RAM**, starts in < 1 second, and embeds a query in ~15 ms.

### 5. Pinecone RAG vs. Supabase `pgvector` (HNSW Index)
- **Plain-English Explanation:** RAG (Retrieval-Augmented Generation / Retrieval-Grounded Matching) grounds recommendations in verified database facts rather than guessing. **HNSW (Hierarchical Navigable Small World)** is a multi-layer graph index that finds nearest neighbor vectors in milliseconds instead of scanning every row.
- **Role in Humraah:** When a user lacks an ingredient (`US-04`), `pgvector` runs a **single ACID SQL query**: `WHERE is_halal = TRUE AND NOT (allergen_tags ?| user_allergies) ORDER BY embedding <=> query_vec LIMIT 5` (resolving in 5–25 ms).
- **Viva Q&A:**
  - *Q: Your Phase 1 SRS mentioned Pinecone, but Phase 2 uses `pgvector`. Why did you change?*
  - *A:* During our Phase 2 architectural audit, splitting relational data (Supabase) and vectors (Pinecone) created two risks: dual-write sync bugs and unsafe post-filtering (where Pinecone returns top-K vectors that get discarded after checking Halal/allergies). Consolidating into PostgreSQL `pgvector` lets SQL enforce Halal/allergies **inside** the same 5–25 ms HNSW search, with zero extra network hop or extra vendor fee.

### 6. Supabase Auth (GoTrue) & PostgreSQL Row-Level Security (RLS)
- **Plain-English Explanation:** GoTrue issues cryptographically signed **JWTs (JSON Web Tokens)** containing the user's ID (`auth.uid()`) and custom `role` (`free`, `premium`, `expert`, `admin`). **RLS** attaches SQL `WHERE` rules directly onto database tables so even if an API bug occurred, PostgreSQL itself refuses to return another user's rows.
- **Role in Humraah:** Enforces email verification (`US-01`), isolates personal health/wearable records (`NFR-S1/S2`), and ensures licensed experts see only domain-matched, anonymised constraint profiles (`US-11`, `US-13`).
- **Viva Q&A:**
  - *Q: How do you guarantee an Expert cannot see a patient's name/email or another domain's plans?*
  - *A:* Two layers: (1) FastAPI strips PII and queries an anonymised projection; (2) PostgreSQL RLS checks the JWT's `role = 'expert'`, `approval_status = 'approved'`, and `domain_tag` directly at the database engine layer.

### 7. FastAPI Async Routes (`asyncio.gather`)
- **Plain-English Explanation:** Traditional synchronous APIs run tasks one after another (`Diet -> wait -> Fitness -> wait -> Wellness`), adding up all latencies. FastAPI's `async def` with `asyncio.gather(..., return_exceptions=True)` runs all three I/O-bound pillar pipelines **at the same time** on one event loop.
- **Role in Humraah:** Keeps full-day generation at **~1.8–2.5 seconds** (beating the <= 5s `NFR-P1` SLA) and fulfills **`NFR-R5`** (if FitnessDB times out, `return_exceptions=True` captures the exception and still delivers Diet and Mental Wellness plans).
- **Viva Q&A:**
  - *Q: If one engine crashes, does the whole `/plans/generate` endpoint return HTTP 500?*
  - *A:* No—because `return_exceptions=True` isolates each coroutine. The orchestrator logs the failed pillar, marks it degraded in the response, and returns the other two pillars cleanly (satisfying `NFR-R5`).

### 8. Flutter State Management (Riverpod / Provider) & Shared Flutter Web Portal
- **Plain-English Explanation:** State management controls how UI screens reactively rebuild when API data loads, caches, or updates (e.g., unlocking a premium plan or marking a habit complete) without spaghetti callbacks.
- **Role in Humraah:** A single Dart codebase builds both the **iOS/Android Mobile App** (Riverpod/Provider controllers for onboarding step-resume, 3-pillar tabs, and offline/cache state) and the **Flutter Web Expert/Admin Portal**, reusing all DTO models, validation rules, and Supabase Auth logic.
- **Viva Q&A:**
  - *Q: Why build the Expert Portal in Flutter Web instead of React?*
  - *A:* For a 3-student team with 21 story points in Sprint 6, maintaining a separate TypeScript/React codebase would double DTO, auth, and styling work. Flutter Web lets us share Dart models and Supabase auth directly and deploy as zero-cost static files on Vercel/Cloudflare Pages.

### 9. 3NF Normalization + Selective `JSONB` + `pg_cron` 24h SLA
- **Plain-English Explanation:** Normalizing `recipes <-> ingredients` via `recipe_ingredients` avoids duplicate ingredient prices/allergen tags (3NF). Conversely, storing the generated `daily_plans` payload in `JSONB` snapshots preserves historical accuracy even if a recipe price changes next month, while allowing single-query reads. `pg_cron` runs a SQL sweep every 15 minutes inside Supabase to auto-approve expired premium plans at 24 hours.
- **Viva Q&A:**
  - *Q: Why use `recipe_ingredients` if `daily_plans` uses `JSONB`?*
  - *A:* `recipes` and `ingredients` are master catalogs—updating the PKR price of *daal* or *chicken* once in `ingredients` must cleanly reflect across every recipe (3NF). Once a user's `daily_plan` is generated for today, freezing it as a `JSONB` snapshot ensures historical records never mutate and dashboard loads stay < 50 ms.

---

## Part 3: Scope & Scholarship A-Grade Reality Check (8 Epics | 7 Sprints | 3 Students)

With **3 BSCS developers across 7 sprints (53 points remaining in Sprints 3–7)** alongside coursework, trying to build every peripheral integration as live production infrastructure will cause demo failures or half-finished features. Here is the exact **A-Grade Execution Strategy** for the UCP Jury:

### Tier 1 — MUST Be 100% Live & Bulletproof for the UCP Jury
1. **`EP-01` (Auth, RBAC & 8-Constraint Onboarding):** Live Supabase registration/login, email verification, and 8-step wizard saving to `constraint_profiles` (with step-resume).
2. **`EP-02` (AI Diet Engine & `pgvector` Substitution):** Live <= 5s plan generation (`US-03`) on real curated Pakistani dishes (**seed >= 150–250 clean local dishes**—quality & accurate PKR prices beat 5,000 noisy scraped rows!) plus live `US-04` ONNX + `pgvector` ingredient substitution showing Halal/allergen exclusion.
3. **`EP-03` (AI Fitness Engine + GIFs):** Live `US-05` filtering by fitness level/equipment/energy with real looping FitnessDB GIFs and bodyweight fallback.
4. **`EP-04` & `EP-08` (Mental Wellness + Evening Check-In):** Live 2–3 habits (`<= 100 words`, 48h anti-repeat) + Evening Check-In (`US-07`) visibly changing tomorrow's generated plan (e.g., submit Mood=1, Energy=1 -> regenerate next day -> lighter workout & comfort/energy meals!).
5. **`EP-06` (Expert Portal + Admin Verification + 24h SLA):** **This was the #1 Idea Defence critique!** Show all three live: (a) Expert submits license PDF & Admin approves (`US-13`), (b) Premium user sees *"Pending Expert Review"* (locked), (c) Expert edits/annotates/approves on Flutter Web -> Mobile immediately unlocks with **Verified Professional Badge**, plus a demo button/SQL trigger showing `pg_cron` 24h SLA fallback (`ai_fallback`).

### Tier 2 — Working Live with Smart Scoping
- **`EP-05` (Meal Discovery, `US-08`):** Build real SQL filtering (`city`, `meal_type`, `is_halal`, `avg_cost_pkr <= budget`) and real `wa.me` / `tel:` deep-link launching over a **manually curated seed of 25–35 real Lahore/Karachi/Islamabad tiffin services & healthy eateries**. **Do NOT build automated web scrapers** for Foodpanda or restaurant sites—they break constantly and violate the zero-logistics boundary anyway.
- **`EP-07` (Wearables `US-10` & Cycle Mode `US-12`):**
  - Implement **Android Health Connect** via Flutter `health` on a real Android phone (with graceful permission prompt + 10s timeout fallback). Add a clean **"Simulate Wearable Sync (Demo Mode)"** toggle in developer/test settings for emulator/jury backup if the lab Wi-Fi or test device lacks smartwatch data.
  - Keep **Cycle-Phase Awareness (`US-12`)** cleanly opt-in with rule-based iron/magnesium diet boosts and luteal/menstrual intensity scaling—very fast to build (3 pts) and high impact for diversity/personalisation.

### Tier 3 — Cleanly Mocked / Sandboxed (Never Over-Build!)
- **JazzCash / EasyPaisa Billing:** Live Pakistani payment gateway onboarding requires **SECP company registration + NTN + merchant KYC**—impossible for a student FYP. Implement `PaymentGatewayInterface` with a clean **`SandboxPaymentAdapter`** (simulated checkout sheet + instant webhook callback updating `subscriptions` and upgrading user role `free -> premium`). Explicitly state this in viva as deliberate decoupling!
- **Apple HealthKit & iOS Push (APNs):** Unless a teammate owns a Mac + paid Apple Developer account (\$99/year), target **Android APK** for live physical-device demo + **Flutter Web** for Expert/Admin Portal, and use in-app polling / Supabase Realtime for notifications instead of paid APNs.

### Critical Schedule Fix: Rebalance Sprint 5 & Sprint 6
- Notice **Sprint 6 currently carries 21 story points** (`US-09`, `US-11`, `US-13`) while **Sprint 5 carries only 5 points** (`US-08`).
- **Actionable Recommendation:** Pull **`US-13` (Admin Expert Verification, 5 pts)** forward into **Sprint 5** alongside `US-08`. That balances the workload to **Sprint 5 = 10 pts** and **Sprint 6 = 16 pts**, giving you time in Sprint 6 to polish the Expert split-pane UI and `pg_cron` SLA demo without crunch!

### 5-Minute A-Grade Live Jury Demo Flow
1. **Minute 1:** Register/login as a Pakistani university student (`PKR 450/day`, Halal, no gym equipment, Lactose intolerant) -> hit Generate -> show **3-pillar plan under 2.5s** with Pakistani dishes, PKR breakdown, and looping workout GIFs.
2. **Minute 2:** Tap an ingredient -> trigger **ONNX + `pgvector` substitution** -> show dairy-free, Halal substitute in milliseconds; tap **Find Nearby** -> show budget-filtered Lahore tiffin card launching WhatsApp deep-link.
3. **Minute 3:** Submit **Evening Check-In** (Energy = 1/5, Mood = 2/5) -> generate next day -> prove adaptive recalibration (lower-intensity recovery workout + rest-focused habit).
4. **Minute 4–5:** Switch to a **Premium user** -> show *"Pending Expert Review"* locked state -> open **Flutter Web Expert Portal** -> show anonymised profile (no PII!) -> nutritionist swaps a meal, adds clinical note, clicks Approve -> switch back to Mobile -> **Verified Professional Badge** unlocks live!
