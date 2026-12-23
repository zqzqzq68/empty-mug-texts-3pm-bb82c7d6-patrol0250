"""Write one 3 PM text message from an empty desk mug.

The whole entry is a single line: the mug identifies itself, points
at the drinker's very specific afternoon behaviour, and asks for a
refill before that behaviour turns into an email nobody can unsend.
"""

import os

# The mug speaks first, because at 3 PM it is the only one of the
# pair still capable of making a sensible decision.
MESSAGE = (
    "Your mug, 3pm: I'm empty, you've reread that email four times, "
    "and you're about to reply-all. Refill me before we both regret this."
)


def main() -> None:
    """Write the message to the harness output file."""
    # The gate allows 1 to 160 characters; fail loudly rather than
    # quietly shipping a line that can never be judged.
    if not 1 <= len(MESSAGE) <= 160:
        raise ValueError(f"message is {len(MESSAGE)} characters, cap is 160")
    if "\n" in MESSAGE:
        raise ValueError("message must be a single line")
    if MESSAGE.strip() != MESSAGE:
        raise ValueError("message must not carry stray whitespace")

    # No trailing newline: the text is the entry, byte for byte, and
    # a shorter file also wins the exact-tie break.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)


if __name__ == "__main__":
    main()
