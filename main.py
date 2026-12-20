"""Entry for the Wi-Fi outage backup-plan one-liner.

The joke: an outage turns the fridge into a buffering screen, and the
buffering always resolves the same way -- with the good cheese gone.
"""

import os

# Hard ceiling from the competition gate; stay comfortably under it.
CHARACTER_CAP = 240

BACKUP_PLAN = (
    "When the Wi-Fi dies, I open the fridge and stare into it like it's "
    "buffering, and by the time it refreshes I have eaten the good cheese "
    "I was saving for a better version of myself."
)


def emit_entry():
    """Write the one-liner where the grader expects to find it."""
    if len(BACKUP_PLAN) > CHARACTER_CAP:
        raise ValueError(
            f"entry runs {len(BACKUP_PLAN)} characters, cap is {CHARACTER_CAP}"
        )
    destination = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(BACKUP_PLAN)
    print(f"wrote {len(BACKUP_PLAN)} characters to {destination}/entry.txt")


if __name__ == "__main__":
    emit_entry()
