"""The pillow pleads its case: softness versus three alarms."""
import os

DEFENCE = (
    "Your Honor, three alarms were set. I defeated every one with "
    "nothing but softness and one warm spot."
)


def write_entry():
    assert len(DEFENCE) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "./entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(DEFENCE + "\n")


if __name__ == "__main__":
    write_entry()
