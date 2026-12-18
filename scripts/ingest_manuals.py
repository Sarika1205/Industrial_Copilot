import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from copilot.tools.manuals import ingest  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description="Index the maintenance manuals into ChromaDB.")
    ap.add_argument("--rebuild", action="store_true", help="drop the collection first")
    args = ap.parse_args()
    print(f"indexed {ingest(rebuild=args.rebuild)} chunks")


if __name__ == "__main__":
    main()
