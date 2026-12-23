"""Write the phone's funniest excuse for dying at 1% battery."""

import os

LINE = (
    "I spent my last 1% as a flashlight hunting my own charger "
    "under the couch. Tell the cushions I died doing your job."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
