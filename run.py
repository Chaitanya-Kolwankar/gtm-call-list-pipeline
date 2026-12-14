"""Thin wrapper around gtm-kit.

  python run.py [options]            == gtm-kit batch --client agency_demo [options]
  python run.py <command> [options]  == gtm-kit <command> [options] (client defaults to agency_demo)
  python run.py new-client <name>    copies configs/template.json to configs/<name>.json
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COMMANDS = {"batch", "inbound", "serve", "outcome", "outcomes-import", "simulate-outcomes", "report", "check-briefs"}


def new_client(name):
    dest = ROOT / "configs" / f"{name}.json"
    if dest.exists():
        sys.exit(f"{dest} already exists")
    shutil.copy(ROOT / "configs" / "template.json", dest)
    print(f"Created {dest}\nNext:\n  1. edit it (seller, story, industries, scoring, routing)\n"
          f"  2. save the client's domains as data/{name}_accounts.csv (a `domain` column)\n"
          f"  3. python run.py --client {name}   (dry-run)\n  4. open out/{name}/console.html")


def main(argv):
    if argv and argv[0] == "new-client":
        if len(argv) < 2:
            sys.exit("usage: python run.py new-client <name>")
        return new_client(argv[1])
    cmd = argv[0] if argv and argv[0] in COMMANDS else "batch"
    rest = argv[1:] if argv and argv[0] in COMMANDS else argv
    if "--client" not in rest:
        rest = ["--client", "agency_demo"] + rest
    from gtm_kit.cli import main as kit_main
    return kit_main(["--root", str(ROOT), cmd] + rest)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]) or 0)
