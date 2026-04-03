from __future__ import annotations

import argparse
import sys

from pyfetch import __version__
from pyfetch.colors import Colors
from pyfetch.display import display

COLOR_MAP = {
    "black": Colors.BLACK,
    "red": Colors.RED,
    "green": Colors.GREEN,
    "yellow": Colors.YELLOW,
    "blue": Colors.BLUE,
    "magenta": Colors.MAGENTA,
    "cyan": Colors.CYAN,
    "white": Colors.WHITE,
    "bright_black": Colors.BRIGHT_BLACK,
    "bright_red": Colors.BRIGHT_RED,
    "bright_green": Colors.BRIGHT_GREEN,
    "bright_yellow": Colors.BRIGHT_YELLOW,
    "bright_blue": Colors.BRIGHT_BLUE,
    "bright_magenta": Colors.BRIGHT_MAGENTA,
    "bright_cyan": Colors.BRIGHT_CYAN,
    "bright_white": Colors.BRIGHT_WHITE,
}


def parse_colors(color_str: str) -> list[str]:
    parts = [p.strip().lower() for p in color_str.split(",")]
    result = []
    for p in parts:
        if p in COLOR_MAP:
            result.append(COLOR_MAP[p])
        else:
            print(f"Warning: unknown color '{p}', skipping.", file=sys.stderr)
    return result or list(COLOR_MAP.values())[:8]


def main():
    parser = argparse.ArgumentParser(
        prog="pyfetch",
        description="A fast, customizable system information tool.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    parser.add_argument(
        "--colors",
        type=str,
        default=None,
        help="Comma-separated color list (e.g. 'red,green,blue')",
    )
    parser.add_argument(
        "--title",
        type=str,
        default=None,
        help="Custom title text",
    )
    parser.add_argument(
        "--separator",
        type=str,
        default=":",
        help="Separator between label and value (default: ':')",
    )

    args = parser.parse_args()

    colors = parse_colors(args.colors) if args.colors else None
    display(colors=colors, title=args.title, separator=args.separator)


if __name__ == "__main__":
    main()
