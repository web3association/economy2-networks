"""Check Networks against the converter revision listed in README.md."""

import argparse
from pathlib import Path
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tooling", type=Path, help="Path to the pinned docs-tooling checkout")
    parser.add_argument("--sync", action="store_true", help="Regenerate the Mintlify files first")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(args.tooling.resolve(strict=True)))

    from gitbook_spacing import check_sources
    from mintlify_check import check_pages
    from sites import Site
    from sync_to_mintlify import Converter

    # Keep the mapping here until the shared registry includes this topic.
    site = Site(
        "economy2-networks", "Networks", "gitbook",
        (
            "introduction",
            "choosing-a-network",
            "governance-and-exit",
            "web3-networks",
            "web3-network-coins",
            "evidence-and-adoption",
            "resources",
        ),
        spreadsheet_label="Open the comparison spreadsheet",
    )
    converter = Converter(root, site)
    if args.sync:
        converter.sync(check=False)
    if not converter.sync(check=True):
        return 1
    sources_ok = check_sources(root, site.source)
    return int(check_pages([root]) or not sources_ok)


if __name__ == "__main__":
    sys.exit(main())
