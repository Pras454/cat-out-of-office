"""Cat's Out-of-Office entry: one line, written to /output/entry.txt.

The line is an out-of-office auto-reply from a cat whose owner is
away on vacation. Two registers collide in it. The first half is
pure office procedure: a formal notice, a named absence, and a
suspension of service. The second half is pure cat: the reason
for the suspension is a food bowl that is only half empty, which
the cat treats as an emergency serious enough to halt all email
until it is resolved.

That mismatch is the joke, and it is also why the line avoids the
usual stock material. There is no pun, no nap on the keyboard,
no sunbeam, and no knocked-over object. The cat is not lazy; the
cat is administering a crisis, and the crisis is lunch.
"""

import os

# 139 characters: inside the 200-character gate with room to spare,
# short enough that the payoff lands in one breath.
LINE = (
    "Out of office: the human is on vacation, I am the cat, "
    "the bowl is half empty, and all email is suspended "
    "until this emergency is resolved."
)


def write_entry(path: str = "/output/entry.txt") -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    write_entry()
