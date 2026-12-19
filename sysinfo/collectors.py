"""Collect local system information using cross-platform Python libraries."""

from __future__ import annotations

import platform
import socket
import time
from datetime import timedelta
from pathlib import Path
from typing import Any

import psutil


def _cpu_name() -> str:
    """Return a best-effort CPU model name across Windows and Linux."""
    name = platform.processor().strip()
    if name:
        return name

    # Linux commonly exposes the model name in /proc/cpuinfo.
    cpuinfo = Path("/proc/cpuinfo")
    if cpuinfo.exists():
        try:
            for line in cpuinfo.read_text(errors="replace").splitlines():
                if line.lower().startswith(("model name", "hardware")):
                    _, value = line.split(":", 1)
                    if value.strip():
                        return value.strip()
        except OSError:
            pass

    return "Unknown"


def _bytes_gib(value: int | float) -> str:
    return f"{value / (1024 ** 3):.1f} GiB"


def _uptime() -> str:
    seconds = max(0, int(time.time() - psutil.boot_time()))
    return str(timedelta(seconds=seconds))


def collect_system_info() -> dict[str, Any]:
    """Collect a snapshot of system information.

    CPU percentage is sampled briefly so it is more useful than the first
    non-blocking psutil.cpu_percent() reading.
    """
    cpu_percent = psutil.cpu_percent(interval=0.25)
    virtual_memory = psutil.virtual_memory()
    swap = psutil.swap_memory()

    disks = []
    for partition in psutil.disk_partitions(all=False):
        # Skip inaccessible or removable filesystems that cannot be queried.
        try:
            usage = psutil.disk_usage(partition.mountpoint)
        except (PermissionError, OSError):
            continue
        disks.append({
            "device": partition.device or "Unknown",
            "mountpoint": partition.mountpoint,
            "filesystem": partition.fstype or "Unknown",
            "total": usage.total,
            "used": usage.used,
            "free": usage.free,
            "percent": usage.percent,
        })

    interfaces = []
    addresses = psutil.net_if_addrs()
    stats = psutil.net_if_stats()
    for interface, entries in addresses.items():
        ips = []
        for entry in entries:
            # AF_INET is IPv4; AF_INET6 is IPv6.
            if entry.family in (socket.AF_INET, socket.AF_INET6):
                if entry.address and not entry.address.startswith("127.") and entry.address != "::1":
                    ips.append(entry.address.split("%")[0])
        if ips:
            interfaces.append({
                "name": interface,
                "addresses": sorted(set(ips)),
                "is_up": stats.get(interface).isup if interface in stats else None,
            })

    physical_cores = psutil.cpu_count(logical=False)
    logical_cores = psutil.cpu_count(logical=True)
    frequency = psutil.cpu_freq()

    return {
        "system": {
            "hostname": socket.gethostname(),
            "os": platform.system(),
            "os_release": platform.release(),
            "version": platform.version(),
            "architecture": platform.machine() or "Unknown",
            "python": platform.python_version(),
            "uptime": _uptime(),
        },
        "cpu": {
            "name": _cpu_name(),
            "physical_cores": physical_cores,
            "logical_cores": logical_cores,
            "frequency_mhz": round(frequency.current, 0) if frequency else None,
            "usage_percent": cpu_percent,
        },
        "memory": {
            "total": virtual_memory.total,
            "available": virtual_memory.available,
            "used": virtual_memory.used,
            "percent": virtual_memory.percent,
            "swap_total": swap.total,
            "swap_used": swap.used,
            "swap_percent": swap.percent,
        },
        "disks": disks,
        "network": interfaces,
    }
