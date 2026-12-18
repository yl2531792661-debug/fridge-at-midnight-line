"""One line about opening the fridge at midnight, for a make.fun bounty.

Three angles were drafted: leftovers starting a better life, the fridge
light as a spotlight for bad decisions, and the fridge owing an apology.
The debt frame won: it is the shortest, and cheese is the payoff.
Revised after a Vale pass: wording kept, length re-checked at 81 chars.
"""
import os

ENTRY = (
    "At midnight I open the fridge like it owes me an apology "
    "and might pay in cheese."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 280
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
