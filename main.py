"""One-Star Earth: An Alien's Verdict (v2).

Writes a deadpan one-star review of planet Earth, filed by a
disappointed alien tourist, to entry.txt in the output directory.
"""

import os


REVIEW = (
    "The shower had two settings, scalding and freezing, and the locals "
    "queued politely for both. One star; a world that cannot regulate its "
    "own water has no business charging for it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
