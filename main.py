"""Leave a practical morning favor and its affectionate consequence on the mirror.

The 6am windscreen scrape gives the writer a small cost to bear for their partner.
Frozen feet carry that same cold into the final joke, so no metaphor needs
explaining. The fixed ASCII note is 121 characters, or 122 with its trailing LF.
"""

import os
from pathlib import Path


ENTRY = (
    "I scraped your windscreen at 6, love. "
    "If you crawl back into that warm bed, "
    "I'm putting both frozen feet on your stomach."
)


def main() -> None:
    """Create the output directory and write one UTF-8 line ending in LF."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes((ENTRY + "\n").encode("utf-8"))
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
