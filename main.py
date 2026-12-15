"""A single Friday price call, kept deliberately plain."""

import os
from pathlib import Path

# One checkable figure, one market mechanism behind it.
# No range, no percentage: the print either matches or it does not.
CALL = (
    "Bitcoin closes Friday, December 18 at $97,412.50: crowded short "
    "futures face steady spot ETF bids into weekly options expiry, "
    "with thin offers above spot."
)
CEILING = 160


def emit() -> None:
    if not 1 <= len(CALL) <= CEILING:
        raise ValueError(f"call length {len(CALL)} outside 1..{CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    emit()
