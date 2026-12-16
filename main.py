import os
from pathlib import Path


RECIPE = (
    "Quiet Blue, total 10.00 g; weights sum to 10.00 g. Top: lemon 0.18 g, "
    "grapefruit 0.09 g, mint 0.06 g. Heart: ginger 0.10 g, grapefruit 0.09 g. "
    "Base: cedarwood 0.18 g, sandalwood 0.18 g, incense 0.12 g. Perfumer "
    "alcohol 9.00 g. Mix in a clean bottle in this order: cedarwood, sandalwood, "
    "incense; ginger and grapefruit; lemon and mint; then alcohol. Cap and "
    "gently shake. Macerate 2–3 weeks in a cool, dark place, gently shaking "
    "every few days. Strain if cloudy or gritty, then let rest 1 day. Patch "
    "test: dilute a drop in carrier oil, dab inner elbow, and wait 24 hours; "
    "stop if itching or redness."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(RECIPE, encoding="utf-8")
    print(len(RECIPE))


if __name__ == "__main__":
    main()
