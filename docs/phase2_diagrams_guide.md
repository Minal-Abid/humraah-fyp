# Humraah (Group F26CS018) — Phase 2 Diagrams & ERDPlus Build Guide

This guide documents all Phase 2 diagram sources in `docs/diagrams/src/`, rendered PNGs in `docs/diagrams/`, and an exact **ERDPlus Build Cheat Sheet** so any team member can recreate or adjust the Chen ER Diagram and Relational Schema inside ERDPlus (`erdplus.com`) or re-render UML diagrams locally.

---

## 1. Diagram Inventory & Source Mapping

| SDS Section | Figure | Rendered PNG (`docs/diagrams/`) | Source / Generator |
| :--- | :--- | :--- | :--- |
| Previous Phases Feedback | Feedback Email | `idea_defence_feedback.jpg` | Extracted from `docs/Humraah_Phase1_SRS.pdf` (p. 4) |
| Section 1.2 Architecture Diagram | Figure 1.1 | `humraah_architecture.png` | `docs/diagrams/src/humraah_architecture.puml` (PlantUML) |
| Section 4.1 Use Case Diagram | Figure 4.1 | `humraah_use_case.png` | `docs/diagrams/src/humraah_use_case.puml` (PlantUML) |
| Section 4.2 Class Diagram | Figure 4.2 | `humraah_class_diagram.png` | `docs/diagrams/src/humraah_class_diagram.puml` (PlantUML) |
| Section 4.3.1 Sequence (Free Plan) | Figure 4.3 | `humraah_seq_free_plan.png` | `docs/diagrams/src/humraah_seq_free_plan.puml` (PlantUML) |
| Section 4.3.2 Sequence (Premium SLA) | Figure 4.4 | `humraah_seq_premium_expert.png` | `docs/diagrams/src/humraah_seq_premium_expert.puml` (PlantUML) |
| Section 4.4 Activity Diagram | Figure 4.5 | `humraah_activity_diagram.png` | `docs/diagrams/src/humraah_activity_diagram.puml` (PlantUML) |
| Section 5.1 Chen ER Diagram | Figure 5.1 | `humraah_chen_erd.png` | `docs/diagrams/src/humraah_chen_erd.dot` (Graphviz / Python) |
| Section 5.2 Relational Schema | Figure 5.2 | `humraah_relational_schema.png` | `scripts/render_relational_schema.py` |
| Section 7.2 Navigation Flow | Figure 7.1 | `humraah_navigation_flow.png` | `docs/diagrams/src/humraah_navigation_flow.puml` (PlantUML) |
| Section 13 Revised Gantt & Burndown | Figure 13.1 | `humraah_revised_gantt.png` | `scripts/render_revised_gantt.py` |

To re-render all PlantUML and Graphviz diagrams after editing any `.puml` or `.dot` file:
```powershell
python scripts/render_kroki_diagrams.py
python scripts/render_chen_erd_clean.py
python scripts/render_relational_schema.py
python scripts/render_revised_gantt.py
```

---

## 2. ERDPlus Build Cheat Sheet — Chen ER Diagram (Section 5.1)

Use this exact specification if recreating `Figure 5.1` in **ERDPlus** (`New -> ER Diagram`):

### 2.1 Entities & Attributes (13 Entities)

In ERDPlus, mark Primary Keys as **Unique + Identifying (underlined)**, multivalued attributes with **Multivalued (double oval)**, and nullable fields with **Optional (`(O)`)**.

1. **`User`**
   - **`user_id`** *(PK, underlined)*
   - `email` *(Unique)*, `full_name`, `role`, `language_pref`
   - *(Full schema columns in Section 5.2 also include `email_verified`, `created_at`.)*
2. **`ConstraintProfile`**
   - **`profile_id`** *(PK, underlined)*
   - `version`, `daily_budget_pkr`, `is_halal`, `fitness_level`, `routine_type`
   - `cycle_phase (O)` *(Optional)*
   - `local_ingredients` *(Multivalued — double oval)*
   - `health_conditions` *(Multivalued — double oval)*
   - `allergies` *(Multivalued — double oval)*
   - `equipment` *(Multivalued — double oval)*
3. **`DailyPlan`**
   - **`plan_id`** *(PK, underlined)*
   - `plan_date`, `tier`, `status`, `badge_type`, `total_pkr_cost`, `sla_deadline (O)`
4. **`Recipe`**
   - **`recipe_id`** *(PK, underlined)*
   - `title`, `meal_slot`, `estimated_pkr`, `is_halal`
   - `allergen_tags` *(Multivalued — double oval)*
5. **`Ingredient`**
   - **`ingredient_id`** *(PK, underlined)*
   - `local_name`, `cost_per_unit_pkr`, `is_halal`
   - `allergen_tags` *(Multivalued — double oval)*
6. **`Exercise`**
   - **`exercise_id`** *(PK, underlined)*
   - `name`, `target_muscle`, `difficulty_level`, `required_equipment`, `gif_url`
7. **`WellnessHabit`**
   - **`habit_id`** *(PK, underlined)*
   - `title`, `category`, `duration_mins`
8. **`EveningCheckIn`**
   - **`checkin_id`** *(PK, underlined)*
   - `checkin_date`, `mood_score`, `energy_score`
9. **`WearableLog`**
   - **`log_id`** *(PK, underlined)*
   - `log_date`, `steps (O)`, `sleep_hours (O)`, `source_platform`
10. **`ExpertProfile`**
    - **`expert_id`** *(PK, underlined)*
    - `domain_tag`, `license_doc_url`, `approval_status`, `rejection_reason (O)`
11. **`ExpertReview`**
    - **`review_id`** *(PK, underlined)*
    - `decision`, `annotation (O)`, `reviewed_at`
12. **`Vendor`**
    - **`vendor_id`** *(PK, underlined)*
    - `name`, `city`, `avg_cost_pkr`, `whatsapp_url (O)`
13. **`Subscription`**
    - **`subscription_id`** *(PK, underlined)*
    - `gateway_provider`, `transaction_ref`, `amount_pkr`, `status`

### 2.2 Relationships & Cardinalities (14 Diamonds)

| Relationship Diamond | Entity A | Cardinality (A : B) | Entity B | Participation / Notes |
| :--- | :--- | :---: | :--- | :--- |
| **`owns`** | `User` | **1 : N** | `ConstraintProfile` | One user holds versioned constraint profiles |
| **`receives`** | `User` | **1 : N** | `DailyPlan` | One user receives one plan per calendar date |
| **`submits`** | `User` | **1 : N** | `EveningCheckIn` | Post-8 PM daily mood/energy/adherence log |
| **`syncs`** | `User` | **1 : N** | `WearableLog` | Optional Android Health Connect / HealthKit sync |
| **`holds`** | `User` | **1 : N** | `Subscription` | Freemium payment ledger records |
| **`applies_as`** | `User` | **1 : 1** | `ExpertProfile` | Optional 1:1 applicant credential record |
| **`verifies`** | `User` (Admin) | **1 : N** | `ExpertProfile` | Admin approves/rejects expert license (`reviewed_by_admin_id`) |
| **`reviewed_by`** | `DailyPlan` | **1 : N** | `ExpertReview` | Premium plan audit trail |
| **`authors`** | `ExpertProfile` | **1 : N** | `ExpertReview` | Domain-matched expert reviews plans |
| **`contains`** | `Recipe` | **M : N** | `Ingredient` | Relationship attributes: `quantity`, `unit_name` -> normalizes to `recipe_ingredients` |
| **`includes_meal`** | `DailyPlan` | **M : N** | `Recipe` | Stored as `diet_payload` JSONB snapshot for <=50 ms dashboard reads |
| **`includes_ex`** | `DailyPlan` | **M : N** | `Exercise` | Stored as `fitness_payload` JSONB snapshot |
| **`includes_habit`** | `DailyPlan` | **M : N** | `WellnessHabit` | Stored as `wellness_payload` JSONB snapshot |
| **`discovers`** | `User` | **M : N** | `Vendor` | Stateless runtime filter + deep-link redirect (no order table) |

### 2.3 Quick ERDPlus Tips for Clean Layout
1. Place **`User`** near the bottom-center hub, with **`ConstraintProfile`** (left), **`Vendor`** / **`WearableLog`** / **`EveningCheckIn`** / **`Subscription`** (bottom arc), and **`DailyPlan`** + **`ExpertProfile`** above it.
2. Place **`Recipe`** — **`contains`** (`M:N`) — **`Ingredient`** in the upper-right quadrant, and **`Exercise`** / **`WellnessHabit`** on the right flank connected to **`DailyPlan`**.
3. Keep attribute ovals fanned outward away from relationship lines so cardinality labels (`1`, `N`, `M`) stay completely unobstructed.

---

## 3. Chen ERD -> 14-Table Relational Schema Mapping Rules (Section 5.2)

When converting the Chen ERD into ERDPlus's Relational Schema (`Convert to Relational Schema`) and PostgreSQL DDL:
1. **1:N Relationships (`owns`, `receives`, `submits`, `syncs`, `holds`, `verifies`, `reviewed_by`, `authors`):** Propagate the `1`-side PK as an `(FK)` on the `N`-side table (e.g., `user_id (FK)` in `daily_plans`).
2. **1:1 Relationship (`applies_as`):** Place `user_id (FK, UQ)` inside `expert_profiles` with a `UNIQUE` constraint so one user has at most one expert profile.
3. **M:N Relationship (`contains` between `Recipe` & `Ingredient`):** Resolve into an explicit **3NF junction table `recipe_ingredients`** with composite PK `(recipe_id, ingredient_id)` (both `(FK)`), plus `quantity` and `unit_name`.
4. **Read-Optimized Plan Snapshots (`includes_meal`, `includes_ex`, `includes_habit`):** Stored inside `daily_plans` as `diet_payload`, `fitness_payload`, and `wellness_payload` (`JSONB`) so morning plan retrieval resolves in a single primary-key / Redis read without multi-table joins.
