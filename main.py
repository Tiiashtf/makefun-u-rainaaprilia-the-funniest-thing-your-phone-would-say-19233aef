#!/usr/bin/env python3
"""Write the funniest line a phone would say to /output/entry.txt.

The program keeps a small field of candidate lines, each written in the
phone's own first-person voice, and scores every one against the qualities
that make such a line land: it must sound like a phone (its jobs, parts and
limits), it must notice its owner's habits, it must turn at the end rather
than merely describe, and it must stay short enough to repeat to a friend
the same day. The highest-scoring line wins; ties break toward the shorter
line, which is the more repeatable one.
"""

import os

# Each candidate is one utterance. They are deliberately varied in angle --
# battery dread, storage shame, the alarm, the camera -- so the scorer, not
# a fixed choice, decides which angle carries the strongest joke.
CANDIDATES = [
    "I was bought to make calls; now I'm your flashlight, mirror, alarm clock, and emotional support rectangle.",
    "I'm at 2% and you're opening the camera. Bold of you to plan my funeral photoshoot.",
    "You whisper 'don't die' at 3%, then open a video app. That's not love, that's a hostage negotiation.",
    "My storage is full because you screenshot conversations you will never win.",
    "Your alarm snoozed nine times. At this point I'm not waking you, I'm enabling you.",
    "You have me on silent, then blame me for never telling you anything. Classic.",
    "I know you're not 'on your way'. Your location and I share a secret now.",
    "Face ID fails when you wake up. Even I don't recognise that version of you.",
    "You ask me for directions, then argue with me at every turn. Literally.",
    "I'm waterproof, not judgement-proof. I have seen that search history.",
    "You tap 'remind me later' so often I have started taking it personally.",
    "Stop shaking me when the Wi-Fi drops. I'm not a snow globe, I'm suffering too.",
]

# Words that only a phone would reach for: its parts, jobs and limits.
PHONE_WORDS = {
    "battery", "camera", "calls", "flashlight", "alarm", "storage",
    "silent", "location", "screen", "vibrate", "charge", "mirror",
    "rectangle", "snoozed", "waterproof", "search",
}

# Phrases that show the phone has been watching its owner, not just itself.
OWNER_HABITS = (
    "you're", "you ", "your ", "you whisper", "you ask", "you have",
)

# Markers of a turn: the line sets one expectation, then breaks it.
TURN_MARKERS = (
    "now i'm", "bold of you", "that's not", "enabling you", "classic",
    "share a secret", "literally", "judgement-proof", "never win",
    "don't recognise",
)


def score(line):
    """Score one candidate; higher is funnier by the brief's lights."""
    low = line.lower()
    words = {w.strip(".,;:'%") for w in low.split()}

    points = 0.0
    # Voice: the more of the phone's own world it names, the truer it sounds.
    points += 2.0 * len(words & PHONE_WORDS)
    # It has feelings about its owner's habits, in the second person.
    points += 1.5 * sum(1 for habit in OWNER_HABITS if habit in low)
    # First person: the phone itself is speaking, not being described.
    if low.startswith("i ") or " i'm " in low or " i " in low:
        points += 3.0
    # A turn at the end earns the laugh; a flat observation does not.
    points += 4.0 * sum(1 for marker in TURN_MARKERS if marker in low)
    # A list that escalates to an absurd final job is a classic phone grievance.
    if line.count(",") >= 2:
        points += 3.0
    # Repeatability: reward the 80-125 character sweet spot, punish sprawl.
    length = len(line)
    if 80 <= length <= 125:
        points += 5.0
    elif length > 160:
        points -= (length - 160) / 10.0
    elif length < 55:
        points -= 2.0
    # One clear idea: a second sentence is allowed only as the punchline,
    # so more than two sentences dilutes the joke.
    if line.count(".") > 2:
        points -= 3.0
    # A line with no owner in it is a phone talking to itself; the grievance
    # needs its target, so lines that never address the owner lose ground.
    if "you" not in low:
        points -= 2.0
    return points


def choose():
    """Return the best line; the shorter one wins a tie."""
    return max(CANDIDATES, key=lambda line: (score(line), -len(line)))


def main():
    line = choose()
    assert 1 <= len(line) <= 200 and line.strip(), "line must fit the gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
