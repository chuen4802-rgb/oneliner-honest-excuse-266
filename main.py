"""Write the one-line honest excuse to /output/entry.txt."""

import os

# Candidates considered (scored on: boss-acceptable, funny twist, honest
# specificity, relatability, one-line landing):
# 1. I underestimated it by exactly the time I spent telling everyone it
#    was basically done. (sharp, but a flat aphorism; many entries rhyme)
# 2. I kept leaving it for tomorrow-me, who sounded very capable on
#    Monday; she arrived today, saw the calendar, and resigned.
#    (funny, but tomorrow-me is a well-worn device)
# 3. I opened the file every day and felt guilty at it professionally,
#    and mistook that for progress until Thursday. (honest, soft punch)
# 4. I did the easy 90% three times because the last 10% kept asking
#    questions I did not want to answer. (relatable, slightly generic)
# 5. I was not blocked; I was avoiding the one awkward email that would
#    have unblocked it, so it waited with me. (true, more confession)
# 6. I finished it in my head on Monday and spent the week discovering
#    my head had skipped the work. (clean twist, no concrete detail)
# 7. I waited for a clear two hours my calendar has promised since 2019.
#    (relatable, drifts toward blaming the calendar)
# 8. I treated "after this meeting" as a plan, and the week produced
#    meetings like it was their job. (meeting jokes are stock)
# 9. I said yes before checking my week, then hoped Friday would be more
#    merciful than Monday. (honest, punchline lands softly)
# 10. I reorganised everything around it until starting felt done.
#     (specific, but the excuse itself stays vague)
# 11. I planned to panic-productively on Thursday; Thursday brought
#     meetings and took the panic too. (funny, meeting-dependent)
# 12. The title-polishing line below: a small, specific, recognisable
#     act of avoidance, a self-aware twist, and a closing beat that says
#     the real work is now moving -- honest enough to confess, useful
#     enough for a boss to accept. Chosen.
LINE = (
    "I spent Tuesday polishing the title because the document underneath "
    "it scared me \u2014 the title is excellent, and the rest is finally "
    "catching up."
)


def main():
    # Gate: UTF-8 text of 1 to 280 characters, not only white space.
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
