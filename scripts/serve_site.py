#!/usr/bin/env python3
"""
Serve a static site folder locally for demos (no extra dependencies).

Examples:
  python scripts/serve_site.py sites/my-company
  python scripts/serve_site.py "C:/path/to/sites/my-company" --port 8080
  python scripts/serve_site.py sites/my-company --public   # LAN: use your PC IP
"""

from __future__ import annotations

import argparse
import http.server
import os
import socketserver
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description="Serve a static website from a folder.")
    parser.add_argument(
        "directory",
        help="Folder that contains index.html (path relative to cwd or absolute)",
    )
    parser.add_argument("--port", type=int, default=8765, help="TCP port (default: 8765)")
    parser.add_argument(
        "--bind",
        default="127.0.0.1",
        help="Listen address (default: 127.0.0.1)",
    )
    parser.add_argument(
        "--public",
        action="store_true",
        help="Listen on all interfaces (0.0.0.0) so phones/other PCs on your LAN can open the demo",
    )
    args = parser.parse_args()

    root = os.path.abspath(args.directory)
    if not os.path.isdir(root):
        print(f"Not a directory: {root}", file=sys.stderr)
        sys.exit(1)

    index = os.path.join(root, "index.html")
    if not os.path.isfile(index):
        print(f"Warning: no index.html in {root}", file=sys.stderr)

    bind = "0.0.0.0" if args.public else args.bind

    os.chdir(root)
    handler = http.server.SimpleHTTPRequestHandler
    socketserver.TCPServer.allow_reuse_address = True

    try:
        with socketserver.TCPServer((bind, args.port), handler) as httpd:
            if args.public:
                print("Serving on all interfaces — use this machine's LAN IP, e.g. http://192.168.x.x:{}/".format(args.port))
            else:
                print(f"Open in browser: http://127.0.0.1:{args.port}/")
            print(f"Root: {root}")
            print("Ctrl+C to stop.")
            httpd.serve_forever()
    except OSError as e:
        print(f"Could not bind {bind}:{args.port} — {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
