#!/usr/bin/env python3
"""The Printer's Defence — final polish entry.

Brief: one line, at most 200 characters, the office printer's own excuse
spoken in the first person after it jammed five minutes before the big
deadline. Family-friendly, plain English, no brands, no links. Judged on:
printer's-own-excuse first, then first-read laugh, originality, brevity
and timing, then cleanliness.

Round lessons applied: an earlier petty, specific, leverage-flipping line
scored in the top ~8%; a softer, politer angle crashed badly. So this
final returns to petty and specific: one named document, an exact time,
exact page counts, a grievance that flips into leverage, and the sting in
the final clause. No begging, no stock jam excuse.

Variants drafted fresh in this session:
  A (chosen, tightened on revision): "You sent me the 61-page
     'FINAL_v9' at 4:55 and called it urgent; I jammed on page 58 so
     you'd read the appendix you swore you'd checked — it still says
     'insert numbers here.'"
     Why: most concrete (61 pages, 4:55, page 58, a named file), the jam
     flips from fault to favour, and the placeholder sting lands last.
  B (rejected): "I printed your 40-page 'quick update' twice at 4:55
     without a word; the third copy jammed because even I know nobody
     reads page 2 — I saved the trees, you owe me toner."
     Why not: funny, but the trees/toner ending is a stock printer
     grievance and the twist arrives softer than A's.
  C (rejected): "At 4:55 you sent 73 pages marked 'one small change';
     I stopped at page 71, where your budget total was wrong by exactly
     one zero — you're welcome, and I accept apologies in toner."
     Why not: strong numbers, but printer-as-proofreader is a well-worn
     angle and 'you're welcome' dilutes the final sting.
"""

import os

LINE = (
    "You sent me the 61-page 'FINAL_v9' at 4:55 and called it urgent; "
    "I jammed on page 58 so you'd read the appendix you swore you'd "
    "checked \u2014 it still says 'insert numbers here.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
