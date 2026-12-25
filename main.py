"""One-line excuse, in the voice of a Wi-Fi router that dropped a call.

Draft candidates:
1. Sorry, I rebooted mid-call because I needed a moment to myself.
2. I dropped your call because your neighbor's microwave was shouting
   over you and I panicked.
3. Your call exceeded my emotional bandwidth, so I let it go.

The second candidate has a concrete culprit, but "panicked" is a human
reaction rather than a router's deadpan logic, and the joke ends flat.

Revision: the final line makes the router a stoic survivor instead of
a panicker, stacking the interference it endured (microwave, baby
monitor, fourteen smart bulbs) so the drop reads as a principled
refusal, and saves the punchline for the very end: it held on through
all of that, and let go at "per my last email."
"""

import os
from pathlib import Path

LINE = (
    "I held your call through the microwave, the baby monitor, and "
    "14 smart bulbs; I dropped it when you said 'per my last email.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
