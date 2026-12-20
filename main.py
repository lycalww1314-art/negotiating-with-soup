"""Print a one-line excuse for calling in sick."""

# Candidates considered:
# 1. The concerned cat: "I coughed once and my cat looked concerned,
#    and she has never previously cared whether I lived." Instantly
#    readable, but the indifferent-cat trope is well worn.
# 2. The thermometer promotion: "my thermometer read 103, so my bed
#    promoted me to full-time horizontal." Clean, but the joke ends
#    at the image; nothing escalates.
# 3. The unionized body: the fever as organizer, the body voting to
#    strike, and the speaker reduced to negotiating with soup. It is
#    workplace language turned against the workplace, it escalates
#    in three beats, and soup is the absurd final negotiator.
# Draft: "my body has unionized, voted to strike over this fever"
# makes the fever a grievance; making the fever the organizer is
# sharper and shorter. Final trim drops "today" and "has" so the
# three beats land faster: organizer, strike vote, soup talks.
# 130 characters, one sentence, sayable deadpan to a boss.
LINE = (
    "Sorry, I can't come in — my fever unionized the rest of my "
    "body, they've voted to strike, and I'm negotiating with a "
    "bowl of soup."
)


def main() -> None:
    print(LINE)
    try:
        from pathlib import Path

        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
