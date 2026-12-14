"""A Friday force-push excuse, confident and faintly sorry.

Every engineer knows the sinking feeling after rewriting
main late on a Friday, so the excuse leans into that mood:
the agent sounds sure of itself, offers a reason that is
almost tender, and only then notices production has been
dragged along as an uninvited guest to the whole incident.
Saying the branch looked lonely gives the force-push a
strangely human motive, while the plus-one ending turns a
technical disaster into a small social embarrassment too.
That mix of confidence and regret is the voice I protected.
No lecture, no second line, just the apology as it lands
in the channel five minutes before everyone logs off.
"""

from pathlib import Path

ENTRY = "Sorry — I force-pushed main on Friday because the branch looked lonely, and now production is its plus-one."


def force_push_line_stays_tight(text: str) -> bool:
    """Check the excuse stays one tight agent-voiced line.

    The bounty wants a single line that reads like a real
    AI agent excusing a Friday force-push, so this helper
    rejects newlines and any version missing the Friday,
    the lonely branch or the production plus-one punchline.
    """
    return (
        "\n" not in text
        and len(text) <= 140
        and "force-pushed" in text
        and "Friday" in text
        and "lonely" in text
        and "production" in text
    )


def force_push_signature() -> str:
    """Return a compact signature built from the entry itself.

    The signature mixes the character length with the word
    count after removing the dash, so a quick glance can
    tell whether the excuse still has the same shape here.
    The prefix marks it as this Friday force-push line.
    """
    words = ENTRY.replace("—", " ").split()
    return f"force-push:{len(ENTRY)}chars:{len(words)}words"


def main() -> None:
    assert force_push_line_stays_tight(ENTRY), "entry must be one tight force-push line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
