from __future__ import annotations

import argparse
import functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .builder import build_site


def _build_command(args: argparse.Namespace) -> None:
    build_site(Path(args.project_root).resolve())
    print("Site built successfully.")


def _serve_command(args: argparse.Namespace) -> None:
    project_root = Path(args.project_root).resolve()
    build_site(project_root)
    site_dir = project_root / "site"

    handler = functools.partial(SimpleHTTPRequestHandler, directory=str(site_dir))
    server = ThreadingHTTPServer((args.host, args.port), handler)
    print(f"Serving {site_dir} at http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="material-web",
        description="Build and serve polished website templates.",
    )
    parser.add_argument(
        "--project-root",
        default=".",
        help="Path to the project root containing content/, templates/, and assets/.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    build_parser_cmd = subparsers.add_parser("build", help="Build the static site")
    build_parser_cmd.set_defaults(func=_build_command)

    serve_parser_cmd = subparsers.add_parser("serve", help="Build and serve the site locally")
    serve_parser_cmd.add_argument("--host", default="127.0.0.1")
    serve_parser_cmd.add_argument("--port", type=int, default=8000)
    serve_parser_cmd.set_defaults(func=_serve_command)
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
