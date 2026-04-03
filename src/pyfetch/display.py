from __future__ import annotations

from pyfetch.colors import Colors
from pyfetch.logos import get_logo
from pyfetch.sysinfo import collect_all

INFO_ORDER = [
    "os",
    "host",
    "kernel",
    "uptime",
    "packages",
    "shell",
    "resolution",
    "de",
    "wm",
    "terminal",
    "cpu",
    "cpu_info",
    "gpu",
    "memory",
    "disk",
]

INFO_LABELS = {
    "os": "OS",
    "host": "Host",
    "kernel": "Kernel",
    "uptime": "Uptime",
    "packages": "Packages",
    "shell": "Shell",
    "resolution": "Resolution",
    "de": "DE",
    "wm": "WM",
    "terminal": "Terminal",
    "cpu": "CPU",
    "cpu_info": "CPU Info",
    "gpu": "GPU",
    "memory": "Memory",
    "disk": "Disk",
}


def _color_bar(colors: list[str]) -> str:
    return "".join(f"{c}\u2588\u2588{Colors.RESET}" for c in colors)


def _render_logo(os_name: str, color: str) -> list[str]:
    logo_lines, logo_color = get_logo(os_name)
    return [
        line.replace("{color}", logo_color).replace("{reset}", Colors.RESET) for line in logo_lines
    ]


def _render(
    colors: list[str] | None = None, title: str | None = None, separator: str = ":"
) -> None:
    info = collect_all()
    os_name = info.get("os", "linux").lower()

    if colors is None:
        colors = [
            Colors.RED,
            Colors.GREEN,
            Colors.YELLOW,
            Colors.BLUE,
            Colors.MAGENTA,
            Colors.CYAN,
            Colors.WHITE,
            Colors.BRIGHT_BLACK,
        ]

    if title is None:
        title = Colors.bold(info.get("host", ""))

    logo_lines = _render_logo(os_name, "")
    max_label_len = max(len(INFO_LABELS.get(k, k)) for k in INFO_ORDER if k in info)

    info_lines: list[str] = []
    for key in INFO_ORDER:
        if key not in info or not info[key]:
            continue
        label = INFO_LABELS.get(key, key)
        padding = " " * (max_label_len - len(label))
        value = info[key]
        info_lines.append(f"{Colors.BOLD}{label}{Colors.RESET}{padding}{separator} {value}")

    info_lines.append("")
    info_lines.append(_color_bar(colors))

    max_lines = max(len(logo_lines), len(info_lines))
    while len(logo_lines) < max_lines:
        logo_lines.append("")
    while len(info_lines) < max_lines:
        info_lines.append("")

    logo_color = get_logo(os_name)[1]
    gap = "  "

    print(title)
    print()
    for logo_line, info_line in zip(logo_lines, info_lines):
        colored_logo = f"{logo_color}{logo_line}{Colors.RESET}"
        print(f"{colored_logo}{gap}{info_line}")


def display(
    colors: list[str] | None = None, title: str | None = None, separator: str = ":"
) -> None:
    _render(colors=colors, title=title, separator=separator)
