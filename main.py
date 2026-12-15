"""Write the one-line status (248 chars) for the judge."""

import os

LINE = (
    "Great news: my quick fix finally shipped! All it took was renaming "
    "the company, migrating 214,000 users to a database I invented, and "
    "teaching support to call the original bug a 'legacy feature' "
    "\u2014 it now has documentation, a roadmap, and seniority."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
