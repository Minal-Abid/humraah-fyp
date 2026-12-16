"""Render an ERDPlus-style Relational Schema diagram (14 normalized tables) for Humraah."""
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT_PATH = Path(r"d:\humraah-fyp\docs\diagrams\humraah_relational_schema.png")

# Each table: (name, x, y, width, [(col_name, is_pk, tag)])
# Coordinate system: x in [0, 100], y in [0, 74] (top-down layout helper)
TABLES = [
    # Column 1 (leftmost: x=3..20)
    ("users", 3.0, 70.0, 17.5, [
        ("id", True, ""),
        ("email", False, "(UQ)"),
        ("full_name", False, ""),
        ("role", False, ""),
        ("email_verified", False, ""),
        ("language_pref", False, ""),
        ("created_at", False, ""),
    ]),
    ("vendors", 3.0, 48.0, 17.5, [
        ("id", True, ""),
        ("name", False, ""),
        ("city", False, ""),
        ("meal_type", False, ""),
        ("avg_cost_pkr", False, ""),
        ("is_halal", False, ""),
        ("whatsapp_url", False, "(O)"),
        ("phone_number", False, "(O)"),
        ("delivery_deep_link", False, "(O)"),
    ]),
    ("subscriptions", 3.0, 23.0, 17.5, [
        ("id", True, ""),
        ("user_id", False, "(FK)"),
        ("gateway_provider", False, ""),
        ("transaction_ref", False, "(UQ)"),
        ("amount_pkr", False, ""),
        ("status", False, ""),
        ("starts_at", False, ""),
        ("expires_at", False, ""),
    ]),

    # Column 2 (x=27..46)
    ("constraint_profiles", 27.0, 70.0, 19.5, [
        ("id", True, ""),
        ("user_id", False, "(FK)"),
        ("version", False, ""),
        ("daily_budget_pkr", False, ""),
        ("local_ingredients", False, ""),
        ("health_conditions", False, ""),
        ("allergies", False, ""),
        ("is_halal", False, ""),
        ("fitness_level", False, ""),
        ("equipment", False, ""),
        ("routine_type", False, ""),
        ("baseline_energy", False, ""),
        ("baseline_mood", False, ""),
        ("cycle_mode_enabled", False, ""),
        ("cycle_phase", False, "(O)"),
        ("updated_at", False, ""),
    ]),
    ("evening_checkins", 27.0, 35.0, 19.5, [
        ("id", True, ""),
        ("user_id", False, "(FK)"),
        ("checkin_date", False, ""),
        ("mood_score", False, ""),
        ("energy_score", False, ""),
        ("adherence_map", False, ""),
        ("created_at", False, ""),
    ]),
    ("wearable_logs", 27.0, 17.5, 19.5, [
        ("id", True, ""),
        ("user_id", False, "(FK)"),
        ("log_date", False, ""),
        ("steps", False, "(O)"),
        ("avg_heart_rate", False, "(O)"),
        ("sleep_hours", False, "(O)"),
        ("active_calories", False, "(O)"),
        ("source_platform", False, ""),
        ("synced_at", False, ""),
    ]),

    # Column 3 (x=53..72)
    ("daily_plans", 53.0, 70.0, 19.0, [
        ("id", True, ""),
        ("user_id", False, "(FK)"),
        ("plan_date", False, ""),
        ("tier", False, ""),
        ("status", False, ""),
        ("badge_type", False, ""),
        ("diet_payload", False, ""),
        ("fitness_payload", False, ""),
        ("wellness_payload", False, ""),
        ("total_pkr_cost", False, ""),
        ("sla_deadline", False, "(O)"),
        ("created_at", False, ""),
    ]),
    ("expert_profiles", 53.0, 42.5, 19.0, [
        ("id", True, ""),
        ("user_id", False, "(FK, UQ)"),
        ("domain_tag", False, ""),
        ("license_doc_url", False, ""),
        ("approval_status", False, ""),
        ("rejection_reason", False, "(O)"),
        ("reviewed_by_admin_id", False, "(FK, O)"),
        ("verified_at", False, "(O)"),
    ]),
    ("expert_reviews", 53.0, 22.0, 19.0, [
        ("id", True, ""),
        ("plan_id", False, "(FK)"),
        ("expert_id", False, "(FK)"),
        ("decision", False, ""),
        ("modified_payload", False, "(O)"),
        ("annotation", False, "(O)"),
        ("reviewed_at", False, ""),
    ]),

    # Column 4 (x=78.5..97)
    ("recipes", 78.5, 70.0, 18.5, [
        ("id", True, ""),
        ("title", False, ""),
        ("meal_slot", False, ""),
        ("estimated_pkr", False, ""),
        ("prep_time_mins", False, ""),
        ("is_halal", False, ""),
        ("allergen_tags", False, ""),
        ("macros_json", False, ""),
        ("steps_json", False, ""),
        ("embedding", False, "(V384)"),
    ]),
    ("recipe_ingredients", 78.5, 48.0, 18.5, [
        ("recipe_id", True, "(FK)"),
        ("ingredient_id", True, "(FK)"),
        ("quantity", False, ""),
        ("unit_name", False, ""),
    ]),
    ("ingredients", 78.5, 36.5, 18.5, [
        ("id", True, ""),
        ("local_name", False, ""),
        ("english_name", False, ""),
        ("unit_name", False, ""),
        ("cost_per_unit_pkr", False, ""),
        ("is_halal", False, ""),
        ("allergen_tags", False, ""),
        ("nutrition_per_100g", False, ""),
        ("embedding", False, "(V384)"),
    ]),
    ("exercises", 78.5, 16.5, 18.5, [
        ("id", True, ""),
        ("name", False, ""),
        ("target_muscle", False, ""),
        ("difficulty_level", False, ""),
        ("required_equipment", False, ""),
        ("gif_url", False, ""),
        ("default_sets", False, ""),
        ("default_reps", False, ""),
        ("rest_seconds", False, ""),
    ]),
]

# Add wellness_habits cleanly in Column 1 bottom? Wait: Col 1 has space below subscriptions?
# Subscriptions ends around y = 23 - (8*1.65 + 0.8) = 9.0.
# Col 4 exercises ends at 16.5 - (9*1.65 + 0.8) = 0.8.
# Let's shift Col 1 slightly or place wellness_habits in Col 3 bottom or widen canvas for 5th col?
# Even better: increase canvas height y to [0, 82] so Col 4 cleanly holds wellness_habits or Col 1 holds wellness_habits at bottom!
# Let's put wellness_habits cleanly in Col 1 or Col 3? Let's use y in [0, 84] and place wellness_habits in Col 4 below exercises, or in Col 3 below expert_reviews!
# Wait: Col 3 expert_reviews ends at 22 - (7*1.55 + 0.7) = 10.45 -> if canvas goes up to 84 and Col 3 starts at 80:
# daily_plans: 80 -> 60.5; expert_profiles: 56 -> 42.5; expert_reviews: 38 -> 26; wellness_habits: 21 -> 8! That fits super cleanly!

ROW_H = 1.62
PAD_Y = 0.55

TABLES_84 = [
    # Column 1 (x=3..20.5)
    ("users", 3.0, 80.0, 17.5, [
        ("id", True, ""),
        ("email", False, "(UQ)"),
        ("full_name", False, ""),
        ("role", False, ""),
        ("email_verified", False, ""),
        ("language_pref", False, ""),
        ("created_at", False, ""),
    ]),
    ("subscriptions", 3.0, 62.0, 17.5, [
        ("id", True, ""),
        ("user_id", False, "(FK)"),
        ("gateway_provider", False, ""),
        ("transaction_ref", False, "(UQ)"),
        ("amount_pkr", False, ""),
        ("status", False, ""),
        ("starts_at", False, ""),
        ("expires_at", False, ""),
    ]),
    ("vendors", 3.0, 41.5, 17.5, [
        ("id", True, ""),
        ("name", False, ""),
        ("city", False, ""),
        ("meal_type", False, ""),
        ("avg_cost_pkr", False, ""),
        ("is_halal", False, ""),
        ("whatsapp_url", False, "(O)"),
        ("phone_number", False, "(O)"),
        ("delivery_deep_link", False, "(O)"),
    ]),
    ("wellness_habits", 3.0, 20.5, 17.5, [
        ("id", True, ""),
        ("title", False, ""),
        ("category", False, ""),
        ("explanation", False, ""),
        ("duration_mins", False, ""),
        ("min_mood", False, ""),
        ("max_mood", False, ""),
        ("embedding", False, "(V384)"),
    ]),

    # Column 2 (x=27..46.5)
    ("constraint_profiles", 27.0, 80.0, 19.5, [
        ("id", True, ""),
        ("user_id", False, "(FK)"),
        ("version", False, ""),
        ("daily_budget_pkr", False, ""),
        ("local_ingredients", False, ""),
        ("health_conditions", False, ""),
        ("allergies", False, ""),
        ("is_halal", False, ""),
        ("fitness_level", False, ""),
        ("equipment", False, ""),
        ("routine_type", False, ""),
        ("baseline_energy", False, ""),
        ("baseline_mood", False, ""),
        ("cycle_mode_enabled", False, ""),
        ("cycle_phase", False, "(O)"),
        ("updated_at", False, ""),
    ]),
    ("evening_checkins", 27.0, 47.5, 19.5, [
        ("id", True, ""),
        ("user_id", False, "(FK)"),
        ("checkin_date", False, ""),
        ("mood_score", False, ""),
        ("energy_score", False, ""),
        ("adherence_map", False, ""),
        ("created_at", False, ""),
    ]),
    ("wearable_logs", 27.0, 29.5, 19.5, [
        ("id", True, ""),
        ("user_id", False, "(FK)"),
        ("log_date", False, ""),
        ("steps", False, "(O)"),
        ("avg_heart_rate", False, "(O)"),
        ("sleep_hours", False, "(O)"),
        ("active_calories", False, "(O)"),
        ("source_platform", False, ""),
        ("synced_at", False, ""),
    ]),

    # Column 3 (x=53..72)
    ("daily_plans", 53.0, 80.0, 19.0, [
        ("id", True, ""),
        ("user_id", False, "(FK)"),
        ("plan_date", False, ""),
        ("tier", False, ""),
        ("status", False, ""),
        ("badge_type", False, ""),
        ("diet_payload", False, ""),
        ("fitness_payload", False, ""),
        ("wellness_payload", False, ""),
        ("total_pkr_cost", False, ""),
        ("sla_deadline", False, "(O)"),
        ("created_at", False, ""),
    ]),
    ("expert_profiles", 53.0, 53.5, 19.0, [
        ("id", True, ""),
        ("user_id", False, "(FK, UQ)"),
        ("domain_tag", False, ""),
        ("license_doc_url", False, ""),
        ("approval_status", False, ""),
        ("rejection_reason", False, "(O)"),
        ("reviewed_by_admin_id", False, "(FK, O)"),
        ("verified_at", False, "(O)"),
    ]),
    ("expert_reviews", 53.0, 33.0, 19.0, [
        ("id", True, ""),
        ("plan_id", False, "(FK)"),
        ("expert_id", False, "(FK)"),
        ("decision", False, ""),
        ("modified_payload", False, "(O)"),
        ("annotation", False, "(O)"),
        ("reviewed_at", False, ""),
    ]),

    # Column 4 (x=78.5..97.5)
    ("recipes", 78.5, 80.0, 19.0, [
        ("id", True, ""),
        ("title", False, ""),
        ("meal_slot", False, ""),
        ("estimated_pkr", False, ""),
        ("prep_time_mins", False, ""),
        ("is_halal", False, ""),
        ("allergen_tags", False, ""),
        ("macros_json", False, ""),
        ("steps_json", False, ""),
        ("embedding", False, "(V384)"),
    ]),
    ("recipe_ingredients", 78.5, 57.5, 19.0, [
        ("recipe_id", True, "(FK)"),
        ("ingredient_id", True, "(FK)"),
        ("quantity", False, ""),
        ("unit_name", False, ""),
    ]),
    ("ingredients", 78.5, 44.5, 19.0, [
        ("id", True, ""),
        ("local_name", False, ""),
        ("english_name", False, ""),
        ("unit_name", False, ""),
        ("cost_per_unit_pkr", False, ""),
        ("is_halal", False, ""),
        ("allergen_tags", False, ""),
        ("nutrition_per_100g", False, ""),
        ("embedding", False, "(V384)"),
    ]),
    ("exercises", 78.5, 22.5, 19.0, [
        ("id", True, ""),
        ("name", False, ""),
        ("target_muscle", False, ""),
        ("difficulty_level", False, ""),
        ("required_equipment", False, ""),
        ("gif_url", False, ""),
        ("default_sets", False, ""),
        ("default_reps", False, ""),
        ("rest_seconds", False, ""),
    ]),
]


def draw_ortho_arrow(ax, pts, color="#1E3A5F"):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ax.plot(xs[:-1], ys[:-1], color=color, linewidth=1.15, zorder=2)
    ax.annotate(
        "",
        xy=pts[-1],
        xytext=pts[-2],
        arrowprops=dict(arrowstyle="-|>", color=color, lw=1.15, shrinkA=0, shrinkB=0, mutation_scale=11),
        zorder=3,
    )


def main() -> None:
    fig, ax = plt.subplots(figsize=(16, 12.8), dpi=250)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 91)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(
        50, 89.0,
        "Humraah (F26CS018) — PostgreSQL Relational Schema (3NF + pgvector)",
        ha="center", va="center", fontsize=14, fontweight="bold", fontfamily="DejaVu Sans", color="#0F172A",
    )

    # Track exact coordinates of every (table, col) left/right connection points
    anchors = {}

    for tname, x, top_y, w, cols in TABLES_84:
        box_h = len(cols) * ROW_H + 2 * PAD_Y
        bottom_y = top_y - box_h
        # Header title above box (ERDPlus style)
        ax.text(x + w / 2, top_y + 0.75, tname, ha="center", va="bottom", fontsize=10, fontweight="bold", fontfamily="DejaVu Sans", color="#0F172A")
        rect = patches.Rectangle((x, bottom_y), w, box_h, linewidth=1.25, edgecolor="#1E293B", facecolor="#FFFFFF", zorder=4)
        ax.add_patch(rect)

        for idx, (cname, is_pk, tag) in enumerate(cols):
            ry = top_y - PAD_Y - (idx + 0.5) * ROW_H
            weight = "bold" if is_pk else "normal"
            color = "#0F172A"
            txt = ax.text(x + 0.6, ry, cname, ha="left", va="center", fontsize=8.3, fontweight=weight, fontfamily="DejaVu Sans", color=color, zorder=5)
            if is_pk:
                # Draw underline accurately scaled by text length
                ul_w = min(w - 3.5, max(1.6, len(cname) * 0.49))
                ax.plot([x + 0.6, x + 0.6 + ul_w], [ry - 0.52, ry - 0.52], color="#0F172A", linewidth=0.95, zorder=5)
            if tag:
                ax.text(x + w - 0.5, ry, tag, ha="right", va="center", fontsize=7.6, fontfamily="DejaVu Sans", color="#475569", zorder=5)
            anchors[(tname, cname)] = (x, x + w, ry)

    # Helper to route FK -> PK via clean gutter lanes
    def link(src_tbl, src_col, dst_tbl, dst_col, lane_x, src_side="left", dst_side="right", bus_y=None):
        sx_l, sx_r, sy = anchors[(src_tbl, src_col)]
        dx_l, dx_r, dy = anchors[(dst_tbl, dst_col)]
        sx = sx_l if src_side == "left" else sx_r
        dx = dx_l if dst_side == "left" else dx_r
        if bus_y is None:
            pts = [(sx, sy), (lane_x, sy), (lane_x, dy), (dx, dy)]
        else:
            pts = [(sx, sy), (lane_x, sy), (lane_x, bus_y), (dx - 1.5 if dst_side == "left" else dx + 1.5, bus_y), (dx - 1.5 if dst_side == "left" else dx + 1.5, dy), (dx, dy)]
        draw_ortho_arrow(ax, pts)

    # 1. subscriptions.user_id -> users.id (left gutter x=1.6)
    link("subscriptions", "user_id", "users", "id", lane_x=1.5, src_side="left", dst_side="left")

    # 2. constraint_profiles.user_id -> users.id (lane x=22.4)
    link("constraint_profiles", "user_id", "users", "id", lane_x=22.4, src_side="left", dst_side="right")

    # 3. evening_checkins.user_id -> users.id (lane x=23.5)
    link("evening_checkins", "user_id", "users", "id", lane_x=23.5, src_side="left", dst_side="right")

    # 4. wearable_logs.user_id -> users.id (lane x=24.6)
    link("wearable_logs", "user_id", "users", "id", lane_x=24.6, src_side="left", dst_side="right")

    # 5. daily_plans.user_id -> users.id (top bus above Col 2 at y=84.8)
    _, sx_r, sy = anchors[("daily_plans", "user_id")]
    sx_l, _, _ = anchors[("daily_plans", "user_id")]
    _, ux_r, uy = anchors[("users", "id")]
    draw_ortho_arrow(ax, [(sx_l, sy), (49.5, sy), (49.5, 84.8), (21.4, 84.8), (21.4, uy + 0.15), (ux_r, uy + 0.15)])

    # 6. expert_profiles.user_id -> users.id (top bus y=84.0)
    ep_xl, _, ep_y = anchors[("expert_profiles", "user_id")]
    draw_ortho_arrow(ax, [(ep_xl, ep_y), (48.4, ep_y), (48.4, 84.0), (21.9, 84.0), (21.9, uy - 0.15), (ux_r, uy - 0.15)])

    # 7. expert_profiles.reviewed_by_admin_id -> users.id (lane x=50.6 -> bus y=85.6)
    ep_axl, _, ep_ay = anchors[("expert_profiles", "reviewed_by_admin_id")]
    draw_ortho_arrow(ax, [(ep_axl, ep_ay), (50.6, ep_ay), (50.6, 85.6), (20.9, 85.6), (20.9, uy + 0.35), (ux_r, uy + 0.35)])

    # 8. expert_reviews.plan_id -> daily_plans.id (right side of Col 3 lane x=74.3)
    link("expert_reviews", "plan_id", "daily_plans", "id", lane_x=74.3, src_side="right", dst_side="right")

    # 9. expert_reviews.expert_id -> expert_profiles.id (left side of Col 3 lane x=51.6)
    link("expert_reviews", "expert_id", "expert_profiles", "id", lane_x=51.6, src_side="left", dst_side="left")

    # 10. recipe_ingredients.recipe_id -> recipes.id (left of Col 4 lane x=76.4)
    link("recipe_ingredients", "recipe_id", "recipes", "id", lane_x=76.4, src_side="left", dst_side="left")

    # 11. recipe_ingredients.ingredient_id -> ingredients.id (right of Col 4 lane x=98.6)
    link("recipe_ingredients", "ingredient_id", "ingredients", "id", lane_x=98.6, src_side="right", dst_side="right")

    # Legend at bottom right
    ax.text(
        53.0, 4.0,
        "Notation: Bold Underlined = Primary Key (PK)   |   (FK) = Foreign Key   |   (UQ) = Unique   |   (O) = Optional / Nullable   |   (V384) = pgvector VECTOR(384)\n"
        "Note: daily_plans stores JSONB snapshots of selected recipes, exercises, and habits for <=50 ms dashboard reads; recipes <-> ingredients is 3NF via recipe_ingredients.",
        ha="left", va="center", fontsize=8.0, fontfamily="DejaVu Sans", color="#334155",
        bbox=dict(boxstyle="round,pad=0.5", facecolor="#F8FAFC", edgecolor="#CBD5E1", linewidth=0.9),
    )

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PATH, dpi=250, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)
    print("Saved:", OUT_PATH)


if __name__ == "__main__":
    main()
