# Humraah (Group F26CS018) — Phase 2 UML & Architecture Mermaid Diagrams

This document contains the clean, syntax-verified Mermaid.js definitions for all Phase 2 diagrams referenced in `docs/Humraah_F26CS018_SDS_Phase2.docx` (Sections 1.2, 4, and 5.1). Render each fenced block to PNG (e.g., via Mermaid Live Editor or `mmdc`) and insert it at the corresponding `[INSERT DIAGRAM PNG HERE]` placeholder in the Word document.

---

## Diagram 1: High-Level System Architecture (`Section 1.2`)

```mermaid
flowchart TB
    subgraph Presentation["Presentation Layer"]
        MobileApp["Flutter Mobile App (iOS & Android)<br/>Onboarding, 3-Pillar Plan, Meal Discovery, Health Sync"]
        WebPortal["Flutter Web Portal (RBAC-Gated)<br/>Expert Review Queue & Admin Credential Approval"]
    end

    subgraph API["API & Orchestration Layer (Dockerized FastAPI)"]
        Gateway["FastAPI REST Gateway + Pydantic Validation"]
        AuthMW["Supabase JWT & RBAC Middleware (Free / Premium / Expert / Admin)"]
        Orchestrator["Async 3-Pillar PlanOrchestrator (asyncio.gather)"]
        DietEngine["Diet Engine (SQL Hard-Filter + TF-IDF + SVD + XGBoost)"]
        FitnessEngine["Fitness Engine (Level/Equipment/Energy Filter + GIF Mapper)"]
        WellnessEngine["Mental Wellness Engine (Mood/Energy Rotation + Cycle Adjuster)"]
        SubService["On-Demand Substitution Service (ONNX MiniLM-L6-v2 + pgvector)"]
        MealService["Meal Discovery & Vendor Redirection Service"]
        ExpertService["Expert Workflow & Admin Verification Service"]
    end

    subgraph Data["Unified Data & Cache Tier"]
        SupabaseDB["Supabase PostgreSQL + pgvector (HNSW) + RLS Policies"]
        SupabaseAuth["Supabase Auth (GoTrue JWT & Email Verification)"]
        SupabaseStorage["Supabase Storage (Expert Licenses & Precomputed Artifacts)"]
        PgCron["Supabase pg_cron (24h Expert SLA Auto-Approval Job)"]
        UpstashRedis["Upstash Redis (Daily Plan Cache 24h TTL & Rate Limiter)"]
    end

    subgraph External["External Integrations & Adapters"]
        Wearables["Android Health Connect & Apple HealthKit (Flutter health plugin)"]
        Payments["JazzCash / EasyPaisa Adapter (PaymentGatewayInterface)"]
        VendorLinks["WhatsApp, Phone Dialer & Delivery App Deep-Links"]
        GifCDN["FitnessDB Animated GIF Assets"]
    end

    MobileApp -- "HTTPS / REST (JSON + JWT)" --> Gateway
    WebPortal -- "HTTPS / REST (JSON + JWT)" --> Gateway
    MobileApp -. "On-Device Sync" .-> Wearables
    MobileApp -. "External Redirect" .-> VendorLinks
    MobileApp -. "GIF Stream / Cache" .-> GifCDN

    Gateway --> AuthMW
    AuthMW --> Orchestrator
    AuthMW --> SubService
    AuthMW --> MealService
    AuthMW --> ExpertService

    Orchestrator --> DietEngine
    Orchestrator --> FitnessEngine
    Orchestrator --> WellnessEngine

    Gateway -. "Check/Set Plan Cache" .-> UpstashRedis
    AuthMW -- "Verify Token" --> SupabaseAuth
    DietEngine --> SupabaseDB
    FitnessEngine --> SupabaseDB
    WellnessEngine --> SupabaseDB
    SubService -- "384-dim Cosine + Halal/Allergy SQL Filter" --> SupabaseDB
    MealService --> SupabaseDB
    ExpertService --> SupabaseDB
    ExpertService -- "License Upload/Read" --> SupabaseStorage
    PgCron -- "15-min SLA Sweep" --> SupabaseDB
    Gateway --> Payments
```

---

## Diagram 2: UML Use Case Diagram (`Section 4.1`)

```mermaid
flowchart LR
    Guest["Actor: Guest"]
    FreeUser["Actor: Free User"]
    PremiumUser["Actor: Premium User"]
    Expert["Actor: Licensed Expert"]
    Admin["Actor: Admin"]

    PremiumUser -- "inherits" --> FreeUser

    subgraph HumraahSystem["Humraah Wellness Platform"]
        UC01(["UC-01: Register & Verify Account"])
        UC02(["UC-02: Complete 8-Constraint Onboarding"])
        UC03(["UC-03: Generate Full Diet Plan"])
        UC04(["UC-04: Substitute Unavailable Ingredient"])
        UC05(["UC-05: Generate Fitness Plan with GIFs"])
        UC06(["UC-06: Generate Wellness Habits"])
        UC07(["UC-07: Complete Evening Check-In"])
        UC08(["UC-08: Meal Discovery & Vendor Redirect"])
        UC09(["UC-09: Premium Plan Delivery & 24h SLA"])
        UC10(["UC-10: Sync Wearable Health Data"])
        UC11(["UC-11: Expert Review, Annotate & Approve"])
        UC12(["UC-12: Opt-In Cycle-Phase Awareness"])
        UC13(["UC-13: Verify & Approve Expert Accounts"])
    end

    Guest --> UC01
    FreeUser --> UC02
    FreeUser --> UC03
    FreeUser --> UC04
    FreeUser --> UC05
    FreeUser --> UC06
    FreeUser --> UC07
    FreeUser --> UC08
    FreeUser --> UC10
    FreeUser --> UC12

    PremiumUser --> UC09
    Expert --> UC11
    Expert -. "submits license" .-> UC13
    Admin --> UC13

    UC04 -. "<<extend>>" .-> UC03
    UC10 -. "<<extend>>" .-> UC03
    UC10 -. "<<extend>>" .-> UC05
    UC12 -. "<<extend>>" .-> UC03
    UC12 -. "<<extend>>" .-> UC05
    UC11 -. "<<extend>>" .-> UC09
```

---

## Diagram 3: UML Class Diagram (`Section 4.2`)

```mermaid
classDiagram
    class User {
        +UUID id
        +String email
        +String fullName
        +String role
        +Boolean emailVerified
        +String languagePref
        +DateTime createdAt
        +register(email, password) User
        +updateLanguage(lang) void
    }

    class ConstraintProfile {
        +UUID id
        +UUID userId
        +Int version
        +Int dailyBudgetPkr
        +List~String~ localIngredients
        +List~String~ healthConditions
        +List~String~ allergies
        +Boolean isHalal
        +String fitnessLevel
        +List~String~ equipment
        +String routineType
        +Int baselineEnergy
        +Int baselineMood
        +Boolean cycleModeEnabled
        +String cyclePhase
        +validateAll8Constraints() List~String~
    }

    class DailyPlan {
        +UUID id
        +UUID userId
        +Date planDate
        +String tier
        +String status
        +String badgeType
        +JSONB dietPayload
        +JSONB fitnessPayload
        +JSONB wellnessPayload
        +Int totalPkrCost
        +DateTime slaDeadline
        +Boolean isLocked()
        +markAutoApproved() void
    }

    class Recipe {
        +UUID id
        +String title
        +String mealSlot
        +Int estimatedPkr
        +Int prepTimeMins
        +Boolean isHalal
        +JSONB macros
        +Vector384 embedding
    }

    class Ingredient {
        +UUID id
        +String localName
        +String unitName
        +Float costPerUnitPkr
        +JSONB nutritionPer100g
        +List~String~ allergenTags
        +Boolean isHalal
        +Vector384 embedding
    }

    class Exercise {
        +UUID id
        +String name
        +String targetMuscle
        +String difficultyLevel
        +String requiredEquipment
        +String gifUrl
        +Int defaultSets
        +Int defaultReps
        +Int restSeconds
    }

    class WellnessHabit {
        +UUID id
        +String title
        +String category
        +String explanation
        +Int durationMins
        +Int minMood
        +Int maxMood
        +Vector384 embedding
    }

    class EveningCheckIn {
        +UUID id
        +UUID userId
        +Date checkinDate
        +Int moodScore
        +Int energyScore
        +JSONB adherenceMap
        +DateTime createdAt
    }

    class WearableLog {
        +UUID id
        +UUID userId
        +Date logDate
        +Int steps
        +Int avgHeartRate
        +Float sleepHours
        +Int activeCalories
        +String sourcePlatform
    }

    class ExpertProfile {
        +UUID id
        +UUID userId
        +String domainTag
        +String licenseDocUrl
        +String approvalStatus
        +String rejectionReason
        +UUID reviewedByAdminId
    }

    class ExpertReview {
        +UUID id
        +UUID planId
        +UUID expertId
        +String decision
        +JSONB modifiedPayload
        +String annotation
        +DateTime reviewedAt
    }

    class Vendor {
        +UUID id
        +String name
        +String city
        +String mealType
        +Int avgCostPkr
        +Boolean isHalal
        +String whatsappUrl
        +String phoneNumber
        +String deliveryDeepLink
    }

    class PlanOrchestrator {
        -DietEngine dietEngine
        -FitnessEngine fitnessEngine
        -WellnessEngine wellnessEngine
        +generateDailyPlan(userId, planDate) DailyPlan
        +substituteIngredient(ingredientId, pantry) List~Ingredient~
    }

    class PaymentGatewayInterface {
        <<interface>>
        +createCheckoutSession(userId, amountPkr) String
        +verifyWebhook(payload, signature) Boolean
    }

    class JazzCashAdapter {
        +String merchantId
        +createCheckoutSession(userId, amountPkr) String
        +verifyWebhook(payload, signature) Boolean
    }

    User "1" --> "1..*" ConstraintProfile : owns
    User "1" --> "0..*" DailyPlan : receives
    User "1" --> "0..*" EveningCheckIn : submits
    User "1" --> "0..*" WearableLog : syncs
    User "1" --> "0..1" ExpertProfile : applies_for
    DailyPlan "1" --> "0..*" ExpertReview : reviewed_by
    ExpertProfile "1" --> "0..*" ExpertReview : authors
    DailyPlan "1" ..> "5..*" Recipe : references
    DailyPlan "1" ..> "1..*" Exercise : references
    DailyPlan "1" ..> "2..3" WellnessHabit : references
    Recipe "1" --> "1..*" Ingredient : contains
    PlanOrchestrator ..> ConstraintProfile : reads
    PlanOrchestrator ..> DailyPlan : builds
    PlanOrchestrator ..> Vendor : discovers
    PaymentGatewayInterface <|.. JazzCashAdapter : implements
```

---

## Diagram 4A: Sequence Diagram — Free-Tier Daily Plan Generation (<= 5s SLA) (`Section 4.3.1`)

```mermaid
sequenceDiagram
    autonumber
    actor User as Free User (Flutter Mobile)
    participant API as FastAPI Gateway
    participant Redis as Upstash Redis Cache
    participant DB as Supabase PostgreSQL
    participant Orch as PlanOrchestrator (Async)
    participant Diet as DietEngine (TF-IDF+SVD+XGBoost)
    participant Fit as FitnessEngine (FitnessDB)
    participant Mind as WellnessEngine (Habit Lib)

    User->>API: POST /api/v1/plans/generate (Bearer Supabase JWT)
    API->>API: Verify JWT & RBAC role (free)
    API->>Redis: GET plan:{user_id}:{today}
    alt Cache Hit
        Redis-->>API: Cached DailyPlan JSON (< 50 ms)
        API-->>User: 200 OK (Plan ready < 0.2 s)
    else Cache Miss
        API->>DB: Fetch latest ConstraintProfile + last EveningCheckIn + WearableLog
        DB-->>API: User constraints (8 dims) + physiological context
        API->>Orch: generate_plan_parallel(context)
        par Concurrent 3-Pillar Execution (return_exceptions=True)
            Orch->>Diet: run_diet_pipeline(constraints, budget, cycle)
            Diet->>DB: SQL hard filter (is_halal=true, no allergies, PKR cap)
            DB-->>Diet: Candidate Pakistani recipes
            Diet->>Diet: In-memory TF-IDF + SVD (if >=7d history) + XGBoost Ranker
            Diet-->>Orch: 5 meals + recipes + PKR cost + macro summary (~60 ms)
        and
            Orch->>Fit: run_fitness_pipeline(level, equipment, energy, wearable)
            Fit->>DB: Filter exercises + fallback bodyweight + GIF URLs
            Fit-->>Orch: Workout schedule (sets, reps, rest, GIFs)
        and
            Orch->>Mind: run_wellness_pipeline(mood, energy, last_2d_habits)
            Mind->>DB: Select 2-3 non-repeating habits (5-10 min)
            Mind-->>Orch: Validated mental wellness habits
        end
        Orch-->>API: Aggregated DailyPlan (total PKR <= dailyBudget)
        API->>DB: INSERT INTO daily_plans (status='delivered', badge_type='ai_free')
        API->>Redis: SETEX plan:{user_id}:{today} 86400
        API-->>User: 200 OK DailyPlan JSON (Total latency ~1.8 s <= 5 s SLA)
    end
```

---

## Diagram 4B: Sequence Diagram — Premium-Tier Expert Review & 24h SLA Fallback (`Section 4.3.2`)

```mermaid
sequenceDiagram
    autonumber
    actor PUser as Premium User (Flutter Mobile)
    participant API as FastAPI Gateway
    participant Orch as PlanOrchestrator
    participant DB as Supabase PostgreSQL
    actor Expert as Licensed Expert (Flutter Web Portal)
    participant Cron as Supabase pg_cron (Every 15 min)

    PUser->>API: POST /api/v1/plans/generate (JWT role=premium)
    API->>Orch: generate_plan_parallel(context)
    Orch-->>API: AI-Generated Draft DailyPlan
    API->>DB: INSERT INTO daily_plans (status='pending_review', sla_deadline=NOW()+24h)
    API-->>PUser: 202 Accepted ("Pending Expert Review" banner, action logging locked)

    alt Expert Reviews Within 24 Hours
        Expert->>API: GET /api/v1/expert/queue (JWT role=expert, domain_tag)
        API->>DB: Fetch anonymised constraints + plans matching domain_tag
        DB-->>Expert: Pending plan queue
        alt Expert Approves or Modifies & Annotates
            Expert->>API: POST /api/v1/expert/plans/{plan_id}/review (decision='approved', modifications, annotation)
            API->>DB: UPDATE daily_plans SET status='approved', badge_type='verified_expert'
            API->>DB: INSERT INTO expert_reviews (expert_id, annotation, modified_payload)
            API-->>Expert: 200 OK (Review recorded)
            API-->>PUser: Push / In-App Notification ("Plan Verified by Licensed Expert")
            PUser->>API: GET /api/v1/plans/today
            API-->>PUser: Unlocked Plan + Verified Professional Badge
        else Expert Flags Plan as Unsafe
            Expert->>API: POST /api/v1/expert/plans/{plan_id}/review (decision='flagged_unsafe', annotation)
            API->>DB: UPDATE daily_plans SET status='revision_required'
            API-->>PUser: Notify ("Plan under safety revision — delivery held")
        end
    else 24-Hour SLA Breached (No Expert Action)
        Cron->>DB: UPDATE daily_plans SET status='auto_approved', badge_type='ai_fallback' WHERE status='pending_review' AND sla_deadline < NOW()
        DB-->>Cron: Updated expired premium plans
        PUser->>API: GET /api/v1/plans/today
        API-->>PUser: Unlocked Plan + "AI-Generated (SLA Fallback)" Badge
    end
```

---

## Diagram 5: UML Activity Diagram — Daily Adaptive Wellness Loop (`Section 4.4`)

```mermaid
flowchart TD
    Start(["Start: User Opens Humraah App"]) --> AuthCheck{"Authenticated & Email Verified?"}
    AuthCheck -- "No" --> RegisterLogin["Register / Login via Supabase Auth & Verify Email"]
    RegisterLogin --> OnboardCheck
    AuthCheck -- "Yes" --> OnboardCheck{"8-Constraint Profile Complete?"}
    OnboardCheck -- "No" --> Onboarding["Complete 8-Dimension Onboarding Wizard (Step 1 to 8)"]
    Onboarding --> SyncContext
    OnboardCheck -- "Yes" --> SyncContext["Load Previous Evening Check-In & Optional Wearable Data"]
    SyncContext --> ParallelGen["Execute Concurrent 3-Pillar PlanOrchestrator (Diet, Fitness, Wellness)"]
    ParallelGen --> TierCheck{"User Subscription Tier?"}

    TierCheck -- "Free Tier" --> FreeDeliver["Deliver Instant Plan in <= 5s (badge: ai_free)"]
    TierCheck -- "Premium Tier" --> QueueExpert["Show 'Pending Expert Review' Banner & Lock Logging"]
    QueueExpert --> ExpertAct{"Expert Action Within 24h?"}
    ExpertAct -- "Approved / Modified" --> PremDeliver["Deliver Verified Plan (badge: verified_expert)"]
    ExpertAct -- "Flagged Unsafe" --> HoldRevision["Hold Delivery & Trigger Revision"]
    ExpertAct -- "24h Timeout (pg_cron)" --> FallbackDeliver["Auto-Approve Plan (badge: ai_fallback)"]

    FreeDeliver --> UserInteract["User Follows Daily Diet, GIF Workout & Habits"]
    PremDeliver --> UserInteract
    FallbackDeliver --> UserInteract

    UserInteract --> SubCheck{"Need Ingredient Substitute?"}
    SubCheck -- "Yes" --> PgVectorSub["Query ONNX + pgvector HNSW (Halal/Allergy Filtered)"]
    PgVectorSub --> UserInteract
    SubCheck -- "No" --> VendorCheck{"Order Nearby Tiffin / Meal?"}
    VendorCheck -- "Yes" --> MealDisc["Filter Vendors by Budget/Diet & Redirect (WhatsApp/Call/Link)"]
    MealDisc --> EveningPrompt
    VendorCheck -- "No" --> EveningPrompt["Evening Check-In After 8 PM (Mood 1-5, Energy 1-5, Adherence)"]

    EveningPrompt --> PersistFeedback["Store Check-In in Supabase & Update Next-Day Weights"]
    PersistFeedback --> End(["End Daily Cycle"])
```

---

## Diagram 6: PostgreSQL Entity-Relationship Diagram (`Section 5.1`)

```mermaid
erDiagram
    users ||--o{ constraint_profiles : "has versioned"
    users ||--o{ daily_plans : "receives"
    users ||--o{ evening_checkins : "submits"
    users ||--o{ wearable_logs : "syncs"
    users ||--o| expert_profiles : "registers as"
    users ||--o{ subscriptions : "holds"
    daily_plans ||--o{ expert_reviews : "has"
    expert_profiles ||--o{ expert_reviews : "submits"
    recipes }o--o{ ingredients : "uses"

    users {
        uuid id PK
        varchar email UK
        varchar full_name
        varchar role
        boolean email_verified
        varchar language_pref
        timestamptz created_at
    }

    constraint_profiles {
        uuid id PK
        uuid user_id FK
        int version
        int daily_budget_pkr
        jsonb local_ingredients
        jsonb health_conditions
        jsonb allergies
        boolean is_halal
        varchar fitness_level
        jsonb equipment
        varchar routine_type
        int baseline_energy
        int baseline_mood
        boolean cycle_mode_enabled
        varchar cycle_phase
        timestamptz updated_at
    }

    recipes {
        uuid id PK
        varchar title
        varchar meal_slot
        int estimated_pkr
        int prep_time_mins
        boolean is_halal
        jsonb allergen_tags
        jsonb macros_json
        jsonb steps_json
        vector_384 embedding
    }

    ingredients {
        uuid id PK
        varchar local_name
        varchar english_name
        varchar unit_name
        numeric cost_per_unit_pkr
        boolean is_halal
        jsonb allergen_tags
        jsonb nutrition_per_100g
        vector_384 embedding
    }

    exercises {
        uuid id PK
        varchar name
        varchar target_muscle
        varchar difficulty_level
        varchar required_equipment
        varchar gif_url
        int default_sets
        int default_reps
        int rest_seconds
    }

    wellness_habits {
        uuid id PK
        varchar title
        varchar category
        text explanation
        int duration_mins
        int min_mood
        int max_mood
        vector_384 embedding
    }

    daily_plans {
        uuid id PK
        uuid user_id FK
        date plan_date
        varchar tier
        varchar status
        varchar badge_type
        jsonb diet_payload
        jsonb fitness_payload
        jsonb wellness_payload
        int total_pkr_cost
        timestamptz sla_deadline
        timestamptz created_at
    }

    expert_profiles {
        uuid id PK
        uuid user_id FK
        varchar domain_tag
        text license_doc_url
        varchar approval_status
        text rejection_reason
        uuid reviewed_by_admin_id FK
        timestamptz verified_at
    }

    expert_reviews {
        uuid id PK
        uuid plan_id FK
        uuid expert_id FK
        varchar decision
        jsonb modified_payload
        text annotation
        timestamptz reviewed_at
    }

    evening_checkins {
        uuid id PK
        uuid user_id FK
        date checkin_date
        int mood_score
        int energy_score
        jsonb adherence_map
        timestamptz created_at
    }

    wearable_logs {
        uuid id PK
        uuid user_id FK
        date log_date
        int steps
        int avg_heart_rate
        numeric sleep_hours
        int active_calories
        varchar source_platform
        timestamptz synced_at
    }

    vendors {
        uuid id PK
        varchar name
        varchar city
        varchar meal_type
        int avg_cost_pkr
        boolean is_halal
        varchar whatsapp_url
        varchar phone_number
        text delivery_deep_link
    }

    subscriptions {
        uuid id PK
        uuid user_id FK
        varchar gateway_provider
        varchar transaction_ref
        int amount_pkr
        varchar status
        timestamptz starts_at
        timestamptz expires_at
    }
```
