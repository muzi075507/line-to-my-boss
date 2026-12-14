"""One line to your boss you'd never send (200 chars or fewer).

Each candidate names an exact workplace moment; scoring rewards the
specific detail over the generic complaint. The winner goes to
/output/entry.txt (or stdout when run locally).
"""
import os

LINES = [
    "That 'quick question' at 6:04pm on Friday? I answered it in the shower with a full speech — the email still just says 'per my last email.'",
    "final_v7_REAL_final2.xlsx was my cry for help and you replied 'let's circle back' like a man defusing a bomb with a calendar invite.",
    "You promoted your nephew over the person who trained him, and I clapped so hard my performance review felt it.",
    "The 2am 'thoughts?' ping got thoughts. So many thoughts. None of them about the deck.",
    "This meeting could have been an email, the email could have been a no, and the no could have been my whole personality by now.",
    "I love how 'we're a family here' only appears right before unpaid overtime and never at salary reviews.",
    "Your feedback sandwich had no filling, just two slices of 'per my last email' and a pickle of 'synergy.'",
    "You scheduled a meeting about too many meetings, at 5:30pm, with a pre-read longer than my contract.",
]


def score(line: str) -> float:
    weights = {"6:04pm": 3, "Friday": 2, "shower": 2, "final_v7": 3, "nephew": 2,
               "2am": 2, "salary reviews": 2, "overtime": 2, "deck": 1}
    specific = sum(v for w, v in weights.items() if w in line)
    return specific * 4 - max(0, len(line) - 150) / 12


def best_line() -> str:
    return max(LINES, key=score)


def main() -> None:
    line = best_line()
    assert len(line) <= 200
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        print(line)


if __name__ == "__main__":
    main()
