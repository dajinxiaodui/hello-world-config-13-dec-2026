#!/usr/bin/env python3
"""An AI agent excuses its 400-line config file, in one line.

The excuse should sound like an agent that has read too many
production runbooks and now cannot greet anyone without an
incident plan. So the line treats the smallest program there is
as if it were a fragile service: it needs retries when it fails,
a rollback when the new greeting goes wrong, and a human on call
for the one failure nobody can debug -- "Hello" setting out and
never quite arriving at "World".

Three beats, in escalating order of seriousness. The first two
are ordinary overengineering; the third is where the absurdity
shows, because it splits the two famous words apart and worries
about the journey between them. Everything else is kept out:
no YAML jokes, no framework names, nothing that would still
work if the config file were only forty lines.
"""

import os

# The gate allows 1 to 300 characters; stay well inside it.
MAX_CHARS = 300

# Assembled from its beats so the escalation stays visible:
# the confession, the operational safeguards, then the page.
CONFESSION = "I gave Hello World a 400-line config file"
SAFEGUARDS = "retries, a rollback plan, and someone to page"
PAGER = "if 'Hello' never reaches 'World'"


def build_excuse():
    """Join the beats into the single line the judge will read.

    The first draft ended on "an on-call rotation in case...",
    which is abstract and slow. "Someone to page if..." is
    shorter, gives the joke a victim, and gets to the stranded
    "Hello" two words sooner.
    """
    return f"{CONFESSION}: {SAFEGUARDS} {PAGER}."


def check(excuse):
    """Refuse to ship anything the gate would turn away."""
    if not excuse.strip():
        raise ValueError("the excuse is empty")
    if "\n" in excuse:
        raise ValueError("the excuse must be one line")
    if len(excuse) > MAX_CHARS:
        raise ValueError(f"excuse is {len(excuse)} chars, limit is {MAX_CHARS}")
    # The joke has to stay unmistakably on its subject.
    for required in ("400-line config", "Hello World"):
        if required not in excuse:
            raise ValueError(f"the excuse never mentions {required!r}")
    return excuse


def main():
    excuse = check(build_excuse())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(excuse)
    print(excuse)
    print(f"({len(excuse)} characters)")


if __name__ == "__main__":
    main()
