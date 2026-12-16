"""Render Revised 7-Sprint Gantt Chart and 78-Point Burndown Tracker for Humraah SDS Phase 2."""
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT_PATH = Path(r"d:\humraah-fyp\docs\diagrams\humraah_revised_gantt.png")

# Tasks: (label, start_week_0idx, duration_weeks, color, is_epic, pts_label, status)
ITEMS = [
    ("EP-01 User Onboarding & Profile", 0, 2, "#4F46E5", True, "7 pts", "Done"),
    ("  US-01 Register & Verify Account (2 pts)", 0, 1, "#818CF8", False, "", "Done"),
    ("  US-02 8-Constraint Onboarding (5 pts)", 1, 1, "#818CF8", False, "", "Done"),
    ("EP-02 AI Diet Planning Engine", 5, 2, "#059669", True, "18 pts", "Done"),
    ("  US-03 Full Diet Plan <=5s (13 pts)", 5, 2, "#34D399", False, "", "Done"),
    ("  US-04 Ingredient Substitution (5 pts)", 5, 2, "#34D399", False, "", "Done"),
    ("EP-03 AI Fitness Planning Engine", 7, 2, "#D97706", True, "8 pts", "Next"),
    ("  US-05 Fitness Plan + GIFs (8 pts)", 7, 2, "#FBBF24", False, "", "Next"),
    ("EP-04 Mental Wellness Habit Engine", 9, 2, "#7C3AED", True, "5 pts", "Planned"),
    ("  US-06 Wellness Habits 2-3/day (5 pts)", 9, 2, "#A78BFA", False, "", "Planned"),
    ("EP-08 Adaptive Feedback Loop", 9, 2, "#DB2777", True, "3 pts", "Planned"),
    ("  US-07 Evening Check-In (3 pts)", 9, 2, "#F472B6", False, "", "Planned"),
    ("EP-05 Meal Discovery & Vendors", 11, 2, "#0284C7", True, "5 pts", "Planned"),
    ("  US-08 City Vendors & Redirect (5 pts)", 11, 2, "#38BDF8", False, "", "Planned"),
    ("EP-06 Expert Portal (Premium + Admin)", 13, 2, "#DC2626", True, "21 pts", "De-risked"),
    ("  US-09/11/13 Web Portal & 24h SLA (21 pts)", 13, 2, "#F87171", False, "", "De-risked"),
    ("EP-07 Wearables & Cycle Mode", 15, 2, "#B45309", True, "11 pts", "Planned"),
    ("  US-10 Wearables (8) & US-12 Cycle (3)", 15, 2, "#F59E0B", False, "", "Planned"),
]


def main() -> None:
    fig = plt.figure(figsize=(14, 9.2), dpi=240, facecolor="white")
    gs = fig.add_gridspec(2, 1, height_ratios=[3.2, 1.35], hspace=0.28)
    ax = fig.add_subplot(gs[0])
    ax2 = fig.add_subplot(gs[1])

    # --- Top: Gantt Chart ---
    ax.set_xlim(0, 17)
    ax.set_ylim(-0.5, len(ITEMS) + 0.5)
    ax.invert_yaxis()
    ax.set_facecolor("#FFFFFF")

    # Break shading (W3-W5: indices 2..5)
    ax.axvspan(2, 5, color="#F1F5F9", hatch="//", edgecolor="#CBD5E1", alpha=0.8, zorder=0)
    ax.text(3.5, len(ITEMS) - 0.3, "Winter Break\n(W3–W5)", ha="center", va="bottom", fontsize=8, color="#64748B")

    # Vertical grid & Sprint headers
    sprint_spans = [
        ("Sprint 1\n(Done)", 0, 2, "#EEF2FF"),
        ("Break", 2, 5, "#F8FAFC"),
        ("Sprint 2\n(Done)", 5, 7, "#ECFDF5"),
        ("Sprint 3", 7, 9, "#FFFBEB"),
        ("Sprint 4", 9, 11, "#F5F3FF"),
        ("Sprint 5", 11, 13, "#F0F9FF"),
        ("Sprint 6\n(De-risked)", 13, 15, "#FEF2F2"),
        ("Sprint 7", 15, 17, "#FFF7ED"),
    ]
    for label, s0, s1, bg in sprint_spans:
        if label != "Break":
            ax.axvspan(s0, s1, color=bg, alpha=0.35, zorder=0)
        ax.axvline(s0, color="#CBD5E1", linewidth=0.8, zorder=1)
        ax.text((s0 + s1) / 2, -0.85, label, ha="center", va="center", fontsize=8.5, fontweight="bold", color="#1E293B")
    ax.axvline(17, color="#CBD5E1", linewidth=0.8, zorder=1)

    # Current milestone line at end of Sprint 2 (W7)
    ax.axvline(7, color="#059669", linestyle="--", linewidth=1.6, zorder=4)
    ax.text(7.1, 0.2, "Phase 2 SDS Close\n(25 / 78 pts Done)", color="#047857", fontsize=8, fontweight="bold", va="top")

    yticks = []
    ylabels = []
    for idx, (lbl, s0, dur, col, is_epic, pts, st) in enumerate(ITEMS):
        yticks.append(idx)
        ylabels.append(lbl)
        h = 0.62 if is_epic else 0.46
        rect = patches.FancyBboxPatch(
            (s0 + 0.08, idx - h / 2), dur - 0.16, h,
            boxstyle="round,pad=0.02,rounding_size=0.12",
            facecolor=col, edgecolor="none", alpha=0.95 if is_epic else 0.85, zorder=3
        )
        ax.add_patch(rect)
        if pts:
            ax.text(s0 + dur / 2, idx, f"{pts} [{st}]", ha="center", va="center", fontsize=7.6, color="white", fontweight="bold", zorder=4)

    ax.set_yticks(yticks)
    ax.set_yticklabels(ylabels, fontsize=8.5, color="#0F172A")
    for ticklabel, item in zip(ax.get_yticklabels(), ITEMS):
        if item[4]:
            ticklabel.set_fontweight("bold")
    ax.set_xticks([i + 0.5 for i in range(17)])
    ax.set_xticklabels([f"W{i+1}" for i in range(17)], fontsize=8, color="#334155")
    ax.set_title("Humraah (F26CS018) — Revised 7-Sprint Project Plan (8 Epics | 78 Story Points | Dec 2026 – Mar 2027)", fontsize=12, fontweight="bold", pad=26, color="#0F172A")
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)

    # --- Bottom: Story Point Burndown Chart ---
    sprints = ["Start", "S1\n(7)", "S2\n(18)", "S3\n(8)", "S4\n(8)", "S5\n(5)", "S6\n(21)", "S7\n(11)"]
    x_pts = list(range(len(sprints)))
    planned_rem = [78, 71, 53, 45, 37, 32, 11, 0]
    actual_rem = [78, 71, 53]

    ax2.plot(x_pts, planned_rem, marker="o", linestyle="--", color="#64748B", linewidth=1.8, label="Planned Remaining Points (78 total)")
    ax2.plot(x_pts[:3], actual_rem, marker="s", linestyle="-", color="#059669", linewidth=2.4, label="Actual Completed Trajectory (Sprints 1–2: 25 pts done)")
    for xi, yi in zip(x_pts, planned_rem):
        ax2.annotate(f"{yi}", (xi, yi), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=8, color="#1E293B", fontweight="bold")
    ax2.set_xticks(x_pts)
    ax2.set_xticklabels(sprints, fontsize=8.5, color="#0F172A")
    ax2.set_ylabel("Remaining Story Pts", fontsize=9, fontweight="bold", color="#0F172A")
    ax2.set_ylim(-5, 88)
    ax2.grid(axis="y", linestyle=":", alpha=0.6)
    ax2.legend(loc="upper right", fontsize=8.5, frameon=True)
    ax2.set_title("78-Point Sprint Burndown Tracker (Sprints 1–2 Verified Complete; 53 Points Remaining)", fontsize=10.5, fontweight="bold", color="#0F172A")
    for sp in ("top", "right"):
        ax2.spines[sp].set_visible(False)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PATH, dpi=240, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)
    print("Saved:", OUT_PATH)


if __name__ == "__main__":
    main()
