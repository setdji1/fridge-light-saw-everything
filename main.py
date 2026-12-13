"""Fridge light one-liner for make.fun.

Writes one line (<=160 chars) spoken by the fridge light at 3 a.m.:
concrete leftover, mumbled excuse, who gets blamed at breakfast,
and a final-clause turn.
"""

import os

ENTRY = (
    "I lit you eating your sister's last birthday-cake slice at 3 a.m., "
    "'just evening the frosting.' The cat gets blamed at breakfast; "
    "it sleeps with an alibi now."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
