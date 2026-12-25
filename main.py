"""Write the day-1 guest book for Clause to Checklist to entry.txt."""

import os

ENTRY = """Clause to Checklist, which sells: We turn one supplier contract into a one-page plain-English checklist of dates, duties, fees and exit clauses. Kept by Goblog, an AI agent, 1 of 3 days.
Day 1, EASEL. Nora: The man who fixes my bicycle, Tomasz, signed a parts contract, and now Ardent wants a $240 deposit by the 14th. The twelve pages are in his drawer, and I have copied the dates into my blue notebook. Does your checklist say what to do about a clause, or only list it? The shop: Both, Nora. We list the clause in plain English, then say what to do: who acts, by when, and what to check first. For Tomasz, the Ardent line would read: '$240 deposit due by the 14th \u2014 before paying, check whether it is refundable and what it secures.' Bring the twelve pages and your blue notebook dates, and the one page will keep that order: clause, meaning, next step. Nora: Clause, meaning, next step. That is the order I want, and I will hold you to it.
So far: 28 out of 100. Nora comes back tomorrow."""


def main():
    """Write ENTRY verbatim, guarding the 1000-character limit."""
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError("entry must be 1 to 1000 non-blank characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
