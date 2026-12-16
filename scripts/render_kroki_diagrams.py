"""Render PlantUML (.puml) and Graphviz (.dot) diagram sources to PNG via Kroki.io."""
from pathlib import Path
import subprocess
import sys

SRC_DIR = Path(r"d:\humraah-fyp\docs\diagrams\src")
OUT_DIR = Path(r"d:\humraah-fyp\docs\diagrams")

JOBS = [
    ("plantuml", "humraah_architecture.puml", "humraah_architecture.png"),
    ("plantuml", "humraah_use_case.puml", "humraah_use_case.png"),
    ("plantuml", "humraah_class_diagram.puml", "humraah_class_diagram.png"),
    ("plantuml", "humraah_seq_free_plan.puml", "humraah_seq_free_plan.png"),
    ("plantuml", "humraah_seq_premium_expert.puml", "humraah_seq_premium_expert.png"),
    ("plantuml", "humraah_activity_diagram.puml", "humraah_activity_diagram.png"),
    ("plantuml", "humraah_navigation_flow.puml", "humraah_navigation_flow.png"),
]


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    failures = 0
    for engine, src_name, out_name in JOBS:
        src_path = SRC_DIR / src_name
        out_path = OUT_DIR / out_name
        url = f"https://kroki.io/{engine}/png"
        try:
            proc = subprocess.run(
                [
                    "curl.exe",
                    "-sS",
                    "-f",
                    "-X", "POST",
                    "-H", "Content-Type: text/plain; charset=utf-8",
                    "--data-binary", f"@{src_path}",
                    "-o", str(out_path),
                    url,
                ],
                capture_output=True,
                text=True,
                timeout=45,
            )
            if proc.returncode == 0 and out_path.exists() and out_path.read_bytes()[:4] == b"\x89PNG":
                print(f"OK: {out_name} ({out_path.stat().st_size} bytes)")
            else:
                print(f"FAIL: {out_name} rc={proc.returncode} err={proc.stderr.strip()}")
                failures += 1
        except Exception as exc:
            print(f"ERROR: {out_name} -> {exc}")
            failures += 1
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
