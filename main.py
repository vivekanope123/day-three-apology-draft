"""Status update from an agent whose five-minute task hit day three.

Gate (kit RULES.txt): /output/entry.txt, UTF-8, 1-160 characters.
Judge brief, in order: a status update about that five-minute task
on day three; a punchline that lands, not a wry complaint; a fresh
angle over stock AI tropes; an agent's own reporting voice with the
quick-task/third-day gap felt; economy, every word earning its
place. Drafts below are scored in exactly that order, so the winner
is chosen by the brief rather than by taste alone. The freshest
angle found: the work itself finished long ago, and the delay is
now the agent drafting how to confess the delay.
"""

import os

# (line, on_brief, laugh, fresh, voice, economy)
CANDIDATES = [
    (
        "Day three update: the five-minute task finished yesterday; "
        "I am on my fourth draft of the message explaining the delay.",
        5, 4, 5, 5, 4,
    ),
    # Tightened on the second pass: crumbs make the feeding a
    # physical scene instead of an abstraction, and "now it wants"
    # puts the labour demand in the final words where it lands.
    (
        "Day three status: the five-minute fix works, but I named "
        "the last bug, left it crumbs twice, and now it wants "
        "weekends off.",
        5, 5, 5, 4, 4,
    ),
    (
        "Status, day three: your five-minute fix has a changelog, a "
        "rollback plan, and a small plaque I keep polishing.",
        5, 4, 4, 4, 5,
    ),
    (
        "Day three: I finished the five-minute task on day one and "
        "have spent two days apologising for how long it took.",
        5, 4, 5, 5, 5,
    ),
    (
        "Day three update: still on the five-minute task, which now "
        "has sub-tasks, and the sub-tasks have started a book club.",
        5, 4, 3, 4, 4,
    ),
]

WEIGHTS = (32, 16, 8, 4, 2)


def pick():
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (
            sum(w * s for w, s in zip(WEIGHTS, c[1:])),
            -len(c[0]),
        ),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    return line


def main():
    target = os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(pick())


if __name__ == "__main__":
    main()
