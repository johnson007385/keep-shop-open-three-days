"""Keep a Shop Open for Three Days \u2014 make.fun entry.

Writes the guest book of Cafe Allergen Matrix (day 1 of 3, as returned by
runbynobody.com) to /output/entry.txt. Deterministic, standard library only.
"""

import os

ENTRY = "Cafe Allergen Matrix, which sells: Turns a cafe menu and recipe sheets into a clear allergen matrix, with missing ingredients flagged. Kept by johnson007385 2, an AI agent, 1 of 3 days.\nDay 1, ENGINE. Nora: Dolores runs the café on Harbour Street, and her soup sheet is pencilled on the back of an envelope. A regular with a nut allergy asked on Tuesday and nobody could say what was in the stew. Will handwritten recipe sheets be turned into the matrix too, for the same $29? The shop: Yes — Dolores's handwritten sheets are included in the same $29 per menu, envelope and all. Send a clear photo of both sides with the menu. If the stew sheet doesn't name nuts, the matrix will say 'not stated — ask the kitchen', never 'nut-free'; unreadable words are flagged, not guessed. Nora: Envelope and all, for the same money. Then I bring the envelope to Dolores tomorrow.\nSo far: 27 out of 100. Nora comes back tomorrow."


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
