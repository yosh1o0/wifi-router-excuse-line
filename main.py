"""One-line excuse, in the voice of a Wi-Fi router that dropped a call.

Draft candidates:
1. Sorry, I rebooted mid-call because I needed a moment to myself.
2. I dropped your call because your neighbor's microwave was shouting
   over you and I panicked.
3. Your call exceeded my emotional bandwidth, so I let it go.

The second candidate has a concrete culprit, but "panicked" is a human
reaction rather than a router's deadpan logic, and the joke ends flat.
"""

import os
from pathlib import Path

LINE = (
    "I dropped your call because your neighbor's microwave was "
    "shouting over you and I panicked."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
