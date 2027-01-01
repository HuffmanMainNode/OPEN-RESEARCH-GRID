"""Command-line interface."""
import argparse
import json
import sys
from pathlib import Path
from org import __version__
from org.registry import RegistryError, default_registry, list_targets, load_target, new_target, validate_target

def build_parser():
    parser = argparse.ArgumentParser(prog="org", description="Open Research Grid local research registry")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--registry", type=Path, default=None, help="Registry directory (default: .org/targets)")
    subs = parser.add_subparsers(dest="command", required=True)
    target = subs.add_parser("target", help="Manage research targets")
    actions = target.add_subparsers(dest="action", required=True)
    create = actions.add_parser("new", help="Create a dossier")
    create.add_argument("id")
    create.add_argument("--title")
    actions.add_parser("list", help="List dossiers")
    inspect = actions.add_parser("inspect", help="Print a dossier")
    inspect.add_argument("id")
    validate = actions.add_parser("validate", help="Validate a dossier")
    validate.add_argument("id")
    export = actions.add_parser("export", help="Export a dossier as JSON")
    export.add_argument("id")
    export.add_argument("--output", type=Path)
    return parser

def main(argv=None):
    args = build_parser().parse_args(argv)
    registry = args.registry or default_registry()
    try:
        if args.command == "target" and args.action == "new":
            item = new_target(args.id, args.title, registry)
            print(f"Created target: {item['id']}")
            print(f"Record: {registry / (item['id'] + '.json')}")
            return 0
        if args.command == "target" and args.action == "list":
            items = list_targets(registry)
            if not items:
                print("No targets found.")
            for item in items:
                print(f"{item.get('id', '<missing-id>')}\t{item.get('status', 'unknown')}\t{item.get('title', '')}")
            return 0
        if args.command == "target" and args.action == "inspect":
            print(json.dumps(load_target(args.id, registry), indent=2))
            return 0
        if args.command == "target" and args.action == "validate":
            errors = validate_target(load_target(args.id, registry))
            if errors:
                print("Validation failed:")
                for error in errors:
                    print(f"- {error}")
                return 1
            print(f"Validation passed: {args.id}")
            return 0
        if args.command == "target" and args.action == "export":
            payload = json.dumps(load_target(args.id, registry), indent=2) + "\n"
            if args.output:
                args.output.parent.mkdir(parents=True, exist_ok=True)
                args.output.write_text(payload, encoding="utf-8")
                print(f"Exported: {args.output}")
            else:
                sys.stdout.write(payload)
            return 0
    except RegistryError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    return 2

if __name__ == "__main__":
    raise SystemExit(main())
