"""Render a clean, wide-landscape, zero-overlap Chen-notation ER Diagram for Humraah (Section 5.1)."""
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT_PATH = Path(r"d:\humraah-fyp\docs\diagrams\humraah_chen_erd.png")

# Coordinate grid: x in [0, 108], y in [0, 68] (wide landscape)
ENTITIES = {
    "ConstraintProfile": (16.5, 40.0, 11.4, 3.6),
    "User":              (43.0, 33.0, 7.6, 3.6),
    "ExpertProfile":     (20.0, 19.5, 9.8, 3.6),
    "ExpertReview":      (42.0, 10.5, 9.6, 3.6),
    "DailyPlan":         (63.0, 30.0, 8.8, 3.6),
    "Recipe":            (83.5, 45.0, 7.6, 3.6),
    "Ingredient":        (96.0, 24.5, 8.6, 3.6),
    "Exercise":          (84.5, 10.5, 7.8, 3.6),
    "WellnessHabit":     (63.0, 10.5, 9.8, 3.6),
    "EveningCheckIn":    (12.5, 58.0, 10.4, 3.6),
    "WearableLog":       (36.0, 58.0, 9.4, 3.6),
    "Subscription":      (58.5, 58.0, 9.4, 3.6),
    "Vendor":            (82.5, 58.0, 7.8, 3.6),
}

DIAMONDS = {
    "owns":           (29.5, 36.5, 6.4, 3.4, "owns"),
    "applies_as":     (29.5, 24.5, 7.6, 3.4, "applies_as"),
    "verifies":       (35.5, 19.5, 6.8, 3.4, "verifies"),
    "authors":        (30.0, 10.5, 6.8, 3.4, "authors"),
    "reviewed_by":    (53.0, 19.5, 8.0, 3.4, "reviewed_by"),
    "receives":       (53.0, 31.5, 7.0, 3.4, "receives"),
    "submits":        (26.5, 48.0, 6.8, 3.4, "submits"),
    "syncs":          (39.0, 47.0, 6.4, 3.4, "syncs"),
    "holds":          (50.5, 47.0, 6.2, 3.4, "holds"),
    "discovers":      (62.5, 47.0, 7.4, 3.4, "discovers"),
    "includes_meal":  (74.0, 38.0, 8.4, 3.4, "includes_meal"),
    "includes_ex":    (75.5, 20.0, 7.8, 3.4, "includes_ex"),
    "includes_habit": (63.0, 20.0, 8.6, 3.4, "includes_habit"),
    "contains":       (94.0, 36.0, 6.8, 3.4, "contains"),
}

REL_LINKS = [
    ("User", "owns", "ConstraintProfile", "1", "N"),
    ("User", "applies_as", "ExpertProfile", "1", "1"),
    ("User", "verifies", "ExpertProfile", "1 (Admin)", "N"),
    ("ExpertProfile", "authors", "ExpertReview", "1", "N"),
    ("DailyPlan", "reviewed_by", "ExpertReview", "1", "N"),
    ("User", "receives", "DailyPlan", "1", "N"),
    ("User", "submits", "EveningCheckIn", "1", "N"),
    ("User", "syncs", "WearableLog", "1", "N"),
    ("User", "holds", "Subscription", "1", "N"),
    ("User", "discovers", "Vendor", "M", "N"),
    ("DailyPlan", "includes_meal", "Recipe", "M", "N"),
    ("DailyPlan", "includes_ex", "Exercise", "M", "N"),
    ("DailyPlan", "includes_habit", "WellnessHabit", "M", "N"),
    ("Recipe", "contains", "Ingredient", "M", "N"),
]

# Carefully spaced non-overlapping attributes
ATTRS = [
    # User
    ("User", False, 45.2, 23.8, "user_id", "pk"),
    ("User", False, 49.5, 36.5, "email", "norm"),
    ("User", False, 49.5, 27.5, "full_name", "norm"),
    ("User", False, 39.2, 24.5, "role", "norm"),
    ("User", False, 34.5, 30.2, "language_pref", "norm"),

    # ConstraintProfile (clean fan on left side)
    ("ConstraintProfile", False, 5.2, 48.2, "profile_id", "pk"),
    ("ConstraintProfile", False, 16.5, 48.8, "daily_budget_pkr", "norm"),
    ("ConstraintProfile", False, 24.0, 44.8, "is_halal", "norm"),
    ("ConstraintProfile", False, 3.8, 41.5, "fitness_level", "norm"),
    ("ConstraintProfile", False, 3.8, 37.0, "routine_type", "norm"),
    ("ConstraintProfile", False, 5.0, 32.5, "cycle_phase (O)", "opt"),
    ("ConstraintProfile", False, 14.5, 30.2, "local_ingredients", "mv"),
    ("ConstraintProfile", False, 23.0, 32.5, "allergies", "mv"),
    ("ConstraintProfile", False, 14.5, 34.2, "health_conditions", "mv"),
    ("ConstraintProfile", False, 9.8, 44.8, "equipment", "mv"),

    # EveningCheckIn
    ("EveningCheckIn", False, 5.0, 63.2, "checkin_id", "pk"),
    ("EveningCheckIn", False, 13.0, 64.2, "checkin_date", "norm"),
    ("EveningCheckIn", False, 21.0, 63.2, "mood_score", "norm"),
    ("EveningCheckIn", False, 5.0, 53.5, "energy_score", "norm"),

    # WearableLog
    ("WearableLog", False, 28.5, 63.2, "log_id", "pk"),
    ("WearableLog", False, 35.8, 64.2, "log_date", "norm"),
    ("WearableLog", False, 42.5, 63.2, "steps (O)", "opt"),
    ("WearableLog", False, 29.5, 53.0, "sleep_hours (O)", "opt"),
    ("WearableLog", False, 43.2, 53.2, "source_platform", "norm"),

    # Subscription
    ("Subscription", False, 50.0, 62.6, "subscription_id", "pk"),
    ("Subscription", False, 59.5, 64.8, "gateway_provider", "norm"),
    ("Subscription", False, 68.5, 62.6, "transaction_ref", "norm"),
    ("Subscription", False, 51.2, 52.8, "amount_pkr", "norm"),
    ("Subscription", False, 65.0, 53.2, "status", "norm"),

    # Vendor
    ("Vendor", False, 75.5, 63.2, "vendor_id", "pk"),
    ("Vendor", False, 83.0, 64.2, "name", "norm"),
    ("Vendor", False, 90.0, 63.0, "city", "norm"),
    ("Vendor", False, 91.5, 58.0, "avg_cost_pkr", "norm"),
    ("Vendor", False, 90.2, 53.2, "whatsapp_url (O)", "opt"),

    # ExpertProfile
    ("ExpertProfile", False, 10.5, 25.0, "expert_id", "pk"),
    ("ExpertProfile", False, 9.0, 20.5, "domain_tag", "norm"),
    ("ExpertProfile", False, 10.0, 15.8, "license_doc_url", "norm"),
    ("ExpertProfile", False, 15.5, 13.0, "approval_status", "norm"),
    ("ExpertProfile", False, 25.5, 14.2, "rejection_reason (O)", "opt"),

    # ExpertReview
    ("ExpertReview", False, 35.0, 5.2, "review_id", "pk"),
    ("ExpertReview", False, 42.0, 4.8, "decision", "norm"),
    ("ExpertReview", False, 49.5, 5.2, "annotation (O)", "opt"),
    ("ExpertReview", False, 50.5, 10.5, "reviewed_at", "norm"),

    # DailyPlan (keep ovals in upper-left/right/far-left away from downward diamonds!)
    ("DailyPlan", False, 56.5, 36.2, "plan_id", "pk"),
    ("DailyPlan", False, 64.0, 36.5, "plan_date", "norm"),
    ("DailyPlan", False, 70.5, 32.5, "tier", "norm"),
    ("DailyPlan", False, 71.0, 27.5, "sla_deadline (O)", "opt"),
    ("DailyPlan", False, 55.8, 25.2, "badge_type", "norm"),
    ("DailyPlan", False, 69.2, 24.2, "total_pkr_cost", "norm"),
    ("DailyPlan", False, 57.5, 39.8, "status", "norm"),

    # Recipe
    ("Recipe", False, 75.0, 49.5, "recipe_id", "pk"),
    ("Recipe", False, 83.0, 50.8, "title", "norm"),
    ("Recipe", False, 90.5, 49.5, "meal_slot", "norm"),
    ("Recipe", False, 92.2, 44.8, "estimated_pkr", "norm"),
    ("Recipe", False, 75.5, 44.2, "is_halal", "norm"),
    ("Recipe", False, 84.5, 38.8, "allergen_tags", "mv"),

    # Contains relationship attributes
    ("contains", True, 102.5, 39.0, "quantity", "norm"),
    ("contains", True, 102.5, 33.5, "unit_name", "norm"),

    # Ingredient
    ("Ingredient", False, 103.0, 28.2, "ingredient_id", "pk"),
    ("Ingredient", False, 103.2, 23.2, "local_name", "norm"),
    ("Ingredient", False, 101.8, 18.2, "cost_per_unit_pkr", "norm"),
    ("Ingredient", False, 92.5, 18.0, "is_halal", "norm"),
    ("Ingredient", False, 87.5, 29.0, "allergen_tags", "mv"),

    # Exercise
    ("Exercise", False, 78.0, 5.2, "exercise_id", "pk"),
    ("Exercise", False, 85.0, 4.8, "name", "norm"),
    ("Exercise", False, 92.5, 5.5, "target_muscle", "norm"),
    ("Exercise", False, 95.0, 10.2, "difficulty_level", "norm"),
    ("Exercise", False, 94.0, 14.2, "required_equipment", "norm"),
    ("Exercise", False, 86.0, 15.8, "gif_url", "norm"),

    # WellnessHabit
    ("WellnessHabit", False, 57.0, 5.2, "habit_id", "pk"),
    ("WellnessHabit", False, 63.5, 4.8, "title", "norm"),
    ("WellnessHabit", False, 70.0, 5.2, "category", "norm"),
    ("WellnessHabit", False, 71.5, 10.5, "duration_mins", "norm"),
]


def main() -> None:
    fig, ax = plt.subplots(figsize=(18.5, 11.5), dpi=260)
    ax.set_xlim(0, 109)
    ax.set_ylim(1.5, 67.5)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(
        54.5, 66.4,
        "Humraah (F26CS018) — Chen-Notation Entity-Relationship Diagram (ERD)",
        ha="center", va="center", fontsize=14, fontweight="bold", fontfamily="DejaVu Sans", color="#0F172A",
    )

    for pkey, is_diam, ax_pos, ay_pos, lbl, kind in ATTRS:
        px, py = DIAMONDS[pkey][:2] if is_diam else ENTITIES[pkey][:2]
        ax.plot([px, ax_pos], [py, ay_pos], color="#64748B", linewidth=0.9, zorder=1)

    for e1, dname, e2, c1, c2 in REL_LINKS:
        x1, y1 = ENTITIES[e1][:2]
        dx, dy = DIAMONDS[dname][:2]
        x2, y2 = ENTITIES[e2][:2]
        ax.plot([x1, dx], [y1, dy], color="#1E3A5F", linewidth=1.35, zorder=2)
        ax.plot([dx, x2], [dy, y2], color="#1E3A5F", linewidth=1.35, zorder=2)
        m1x, m1y = 0.55 * x1 + 0.45 * dx, 0.55 * y1 + 0.45 * dy
        m2x, m2y = 0.45 * dx + 0.55 * x2, 0.45 * dy + 0.55 * y2
        ax.text(m1x, m1y, c1, ha="center", va="center", fontsize=8.0, fontweight="bold", color="#0F172A",
                bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none"), zorder=6)
        ax.text(m2x, m2y, c2, ha="center", va="center", fontsize=8.0, fontweight="bold", color="#0F172A",
                bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none"), zorder=6)

    for ename, (ex, ey, ew, eh) in ENTITIES.items():
        rect = patches.Rectangle((ex - ew / 2, ey - eh / 2), ew, eh, linewidth=1.6, edgecolor="#1E3A5F", facecolor="#E8F1FA", zorder=4)
        ax.add_patch(rect)
        ax.text(ex, ey, ename, ha="center", va="center", fontsize=9.2, fontweight="bold", fontfamily="DejaVu Sans", color="#0F172A", zorder=5)

    for dname, (dx, dy, dw, dh, dlbl) in DIAMONDS.items():
        poly = patches.Polygon(
            [(dx, dy + dh / 2), (dx + dw / 2, dy), (dx, dy - dh / 2), (dx - dw / 2, dy)],
            closed=True, linewidth=1.3, edgecolor="#9A3412", facecolor="#FFF3E0", zorder=4
        )
        ax.add_patch(poly)
        ax.text(dx, dy, dlbl, ha="center", va="center", fontsize=7.6, fontweight="bold", fontfamily="DejaVu Sans", color="#7C2D12", zorder=5)

    boxes = []
    for pkey, is_diam, ax_pos, ay_pos, lbl, kind in ATTRS:
        ow = max(4.6, len(lbl) * 0.46 + 1.4)
        oh = 2.45
        boxes.append((lbl, ax_pos - ow / 2, ax_pos + ow / 2, ay_pos - oh / 2, ay_pos + oh / 2))
        if kind == "mv":
            outer = patches.Ellipse((ax_pos, ay_pos), ow + 0.55, oh + 0.45, linewidth=1.0, edgecolor="#475569", facecolor="#FFFFFF", zorder=4)
            inner = patches.Ellipse((ax_pos, ay_pos), ow, oh, linewidth=1.0, edgecolor="#475569", facecolor="#FFFFFF", zorder=4)
            ax.add_patch(outer)
            ax.add_patch(inner)
        else:
            ell = patches.Ellipse((ax_pos, ay_pos), ow, oh, linewidth=1.0, edgecolor="#475569", facecolor="#FFFFFF", zorder=4)
            ax.add_patch(ell)
        ax.text(ax_pos, ay_pos, lbl, ha="center", va="center", fontsize=7.2,
                fontweight=("bold" if kind == "pk" else "normal"), fontfamily="DejaVu Sans", color="#0F172A", zorder=5)
        if kind == "pk":
            ul_w = len(lbl) * 0.42
            ax.plot([ax_pos - ul_w / 2, ax_pos + ul_w / 2], [ay_pos - 0.55, ay_pos - 0.55], color="#0F172A", linewidth=1.0, zorder=5)

    for i in range(len(boxes)):
        n1, x1a, x1b, y1a, y1b = boxes[i]
        for j in range(i + 1, len(boxes)):
            n2, x2a, x2b, y2a, y2b = boxes[j]
            if x1a < x2b and x1b > x2a and y1a < y2b and y1b > y2a:
                print(f"WARN overlap: {n1} vs {n2}")

    ax.text(
        2.0, 2.5,
        "Chen Notation:  [Rectangle] = Entity   |   <Diamond> = Relationship   |   (Oval) = Attribute   |   (Underlined) = Primary Key   |   ((Double Oval)) = Multivalued Attribute   |   (O) = Optional",
        ha="left", va="center", fontsize=8.0, fontfamily="DejaVu Sans", color="#334155",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#F8FAFC", edgecolor="#CBD5E1", linewidth=0.9),
    )

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PATH, dpi=260, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)
    print("Saved:", OUT_PATH)


if __name__ == "__main__":
    main()
