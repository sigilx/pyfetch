"""System information collectors."""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
from pathlib import Path
from typing import Any

import psutil


def get_os_info() -> str:
    os_release = Path("/etc/os-release")
    if os_release.exists():
        try:
            content = os_release.read_text()
            for line in content.splitlines():
                if line.startswith("PRETTY_NAME="):
                    return line.split("=", 1)[1].strip('"')
        except OSError:
            pass

    if platform.system() == "Darwin":
        return f"macOS {platform.mac_ver()[0]}"

    if platform.system() == "Windows":
        return f"Windows {platform.release()} {platform.version()}"

    return f"{platform.system()} {platform.release()}"


def get_kernel() -> str:
    return platform.release()


def get_hostname() -> str:
    return platform.node()


def get_uptime() -> str:
    boot_time = psutil.boot_time()
    uptime_seconds = int(psutil.time.time() - boot_time)

    days = uptime_seconds // 86400
    hours = (uptime_seconds % 86400) // 3600
    minutes = (uptime_seconds % 3600) // 60

    parts = []
    if days > 0:
        parts.append(f"{days} days")
    if hours > 0:
        parts.append(f"{hours} hours")
    parts.append(f"{minutes} mins")

    return ", ".join(parts)


def get_packages() -> str:
    dpkg = shutil.which("dpkg")
    if dpkg:
        try:
            result = subprocess.run(
                ["dpkg", "-l"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            count = sum(1 for line in result.stdout.splitlines() if line.startswith("ii"))
            if count > 0:
                return f"dpkg: {count}"
        except (subprocess.TimeoutExpired, OSError):
            pass

    rpm = shutil.which("rpm")
    if rpm:
        try:
            result = subprocess.run(
                ["rpm", "-qa"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            count = len(result.stdout.strip().splitlines())
            if count > 0:
                return f"rpm: {count}"
        except (subprocess.TimeoutExpired, OSError):
            pass

    brew = shutil.which("brew")
    if brew:
        try:
            result = subprocess.run(
                ["brew", "list"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            count = len(result.stdout.strip().splitlines())
            if count > 0:
                return f"brew: {count}"
        except (subprocess.TimeoutExpired, OSError):
            pass

    pip = shutil.which("pip") or shutil.which("pip3")
    if pip:
        try:
            result = subprocess.run(
                [pip, "list", "--format=columns"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            lines = [
                line
                for line in result.stdout.splitlines()
                if line.strip() and not line.startswith("Package")
            ]
            count = len(lines)
            if count > 0:
                return f"pip: {count}"
        except (subprocess.TimeoutExpired, OSError):
            pass

    return "N/A"


def get_shell() -> str:
    shell = os.environ.get("SHELL", "")
    if shell:
        return Path(shell).name
    if os.name == "nt":
        return os.environ.get("COMSPEC", "cmd.exe").split("\\")[-1]
    return "unknown"


def get_resolution() -> str:
    xrandr = shutil.which("xrandr")
    if xrandr:
        try:
            result = subprocess.run(
                ["xrandr"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            for line in result.stdout.splitlines():
                if " connected" in line:
                    parts = line.split()
                    for part in parts:
                        if "x" in part and part[0].isdigit():
                            return part
        except (subprocess.TimeoutExpired, OSError):
            pass

    if platform.system() == "Darwin":
        try:
            result = subprocess.run(
                ["system_profiler", "SPDisplaysDataType"],
                capture_output=True,
                text=True,
                timeout=10,
            )
            for line in result.stdout.splitlines():
                line = line.strip()
                if "Resolution:" in line:
                    res_part = line.split(":", 1)[1].strip()
                    res_part = res_part.replace(" ", "").replace("Retina", "")
                    return res_part
        except (subprocess.TimeoutExpired, OSError):
            pass

    if os.name == "nt":
        try:
            result = subprocess.run(
                ["wmic", "path", "Win32_VideoController", "get", "VideoModeDescription"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            for line in result.stdout.splitlines():
                if "x" in line and line.strip()[0].isdigit():
                    parts = line.strip().split("x")
                    if len(parts) >= 2:
                        return f"{parts[0].strip()}x{parts[1].strip().split()[0]}"
        except (subprocess.TimeoutExpired, OSError):
            pass

    cols, rows = shutil.get_terminal_size()
    return f"{cols}x{rows} (terminal)"


def get_de() -> str:
    de = os.environ.get("XDG_CURRENT_DESKTOP", "")
    if de:
        return de
    de = os.environ.get("DESKTOP_SESSION", "")
    if de:
        return de
    if platform.system() == "Darwin":
        return "Aqua"
    if os.name == "nt":
        return "Explorer"
    return "N/A"


def get_wm() -> str:
    xprop = shutil.which("xprop")
    if xprop:
        try:
            result = subprocess.run(
                ["xprop", "-root", "_NET_WM_NAME"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            if result.returncode == 0 and "=" in result.stdout:
                return result.stdout.split("=", 1)[1].strip().strip('"')
        except (subprocess.TimeoutExpired, OSError):
            pass

    wm = os.environ.get("DESKTOP_SESSION", "")
    if wm:
        return wm

    if platform.system() == "Darwin":
        return "Quartz Compositor"
    if os.name == "nt":
        return "DWM"

    return "N/A"


def get_terminal() -> str:
    term = os.environ.get("TERM_PROGRAM", "")
    if term:
        return term

    term = os.environ.get("COLORTERM", "")
    if term:
        return term

    known_terminals = (
        "alacritty",
        "kitty",
        "wezterm",
        "ghostty",
        "gnome-terminal-server",
        "konsole",
        "xfce4-terminal",
        "iterm2",
        "warp",
        "tabby",
        "foot",
        "st",
        "rxvt",
        "xterm",
        "windowsterminal",
        "WindowsTerminal",
        "wt",
        "tmux",
        "screen",
        "tilix",
    )

    try:
        for proc in psutil.process_iter(["name"]):
            try:
                name = proc.info["name"] or ""
                name_lower = name.lower()
                for known_term in known_terminals:
                    if name_lower == known_term or name_lower.startswith(known_term):
                        return name
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
    except Exception:
        pass

    term_env = os.environ.get("TERM", "")
    if term_env and term_env != "linux":
        return term_env
    return "unknown"


def get_cpu() -> str:
    cpuinfo = Path("/proc/cpuinfo")
    if cpuinfo.exists():
        try:
            content = cpuinfo.read_text()
            for line in content.splitlines():
                if line.startswith("model name"):
                    return line.split(":", 1)[1].strip()
        except OSError:
            pass

    if platform.system() == "Darwin":
        try:
            result = subprocess.run(
                ["sysctl", "-n", "machdep.cpu.brand_string"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            if result.returncode == 0:
                return result.stdout.strip()
        except (subprocess.TimeoutExpired, OSError):
            pass

    if os.name == "nt":
        try:
            result = subprocess.run(
                ["wmic", "cpu", "get", "name"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            for line in result.stdout.splitlines():
                line = line.strip()
                if line and line != "Name":
                    return line
        except (subprocess.TimeoutExpired, OSError):
            pass

    return platform.processor() or "Unknown CPU"


def get_cpu_info() -> str:
    physical = psutil.cpu_count(logical=False) or 0
    logical = psutil.cpu_count(logical=True) or 0
    freq = psutil.cpu_freq()
    freq_str = f"{freq.current / 1000:.2f} GHz" if freq else "N/A"

    cores_str = f"{physical} cores" if physical else ""
    threads_str = f" ({logical} threads)" if logical != physical else ""

    return f"{cores_str}{threads_str} @ {freq_str}"


def get_gpu() -> str:
    gpus = []

    lspci = shutil.which("lspci")
    if lspci:
        try:
            result = subprocess.run(
                ["lspci"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            for line in result.stdout.splitlines():
                if "VGA" in line or "3D" in line or "Display" in line:
                    if ":" in line:
                        gpu_name = line.split(":", 2)[-1].strip()
                        gpus.append(gpu_name)
            if gpus:
                return ", ".join(gpus)
        except (subprocess.TimeoutExpired, OSError):
            pass

    if platform.system() == "Darwin":
        try:
            result = subprocess.run(
                ["system_profiler", "SPDisplaysDataType"],
                capture_output=True,
                text=True,
                timeout=10,
            )
            current_name = ""
            for line in result.stdout.splitlines():
                line = line.strip()
                if "Chipset Model:" in line:
                    current_name = line.split(":", 1)[1].strip()
                elif "Total Number of Cores:" in line and current_name:
                    cores = line.split(":", 1)[1].strip()
                    gpus.append(f"{current_name} ({cores} cores)")
                    current_name = ""
            if current_name:
                gpus.append(current_name)
            if gpus:
                return ", ".join(gpus)
        except (subprocess.TimeoutExpired, OSError):
            pass

    if os.name == "nt":
        try:
            result = subprocess.run(
                ["wmic", "path", "win32_VideoController", "get", "name"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            for line in result.stdout.splitlines():
                line = line.strip()
                if line and line != "Name":
                    gpus.append(line)
            if gpus:
                return ", ".join(gpus)
        except (subprocess.TimeoutExpired, OSError):
            pass

    return "N/A"


def get_memory() -> str:
    mem = psutil.virtual_memory()
    used_mb = mem.used / (1024 * 1024)
    total_mb = mem.total / (1024 * 1024)

    if total_mb >= 1024:
        used_str = f"{used_mb / 1024:.1f} GiB"
        total_str = f"{total_mb / 1024:.1f} GiB"
    else:
        used_str = f"{used_mb:.0f} MiB"
        total_str = f"{total_mb:.0f} MiB"

    return f"{used_str} / {total_str}"


def get_disk() -> str:
    disk = shutil.disk_usage("/")
    used_gb = disk.used / (1024**3)
    total_gb = disk.total / (1024**3)
    return f"{used_gb:.1f} GB / {total_gb:.1f} GB"


def get_colors() -> str:
    try:
        import curses

        curses.setupterm()
        colors = curses.tigetnum("colors")
        return str(colors) if colors > 0 else "unknown"
    except Exception:
        return "unknown"


def collect_all() -> dict[str, str]:
    info: dict[str, Any] = {}

    info["os"] = get_os_info()
    info["host"] = get_hostname()
    info["kernel"] = get_kernel()
    info["uptime"] = get_uptime()
    info["packages"] = get_packages()
    info["shell"] = get_shell()
    info["resolution"] = get_resolution()
    info["de"] = get_de()
    info["wm"] = get_wm()
    info["terminal"] = get_terminal()
    info["cpu"] = get_cpu()
    info["cpu_info"] = get_cpu_info()
    info["gpu"] = get_gpu()
    info["memory"] = get_memory()
    info["disk"] = get_disk()
    info["colors"] = get_colors()

    return info
