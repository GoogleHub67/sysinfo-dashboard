"""Rich terminal presentation for the collected system snapshot."""

from __future__ import annotations

from typing import Any

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box

console = Console()


def _gib(value: int | float) -> str:
    return f"{value / (1024 ** 3):.1f} GiB"


def _bar(percent: float, width: int = 18) -> Text:
    percent = max(0.0, min(100.0, float(percent)))
    filled = round(width * percent / 100)
    result = Text()
    result.append("█" * filled, style="cyan")
    result.append("░" * (width - filled), style="grey50")
    result.append(f" {percent:5.1f}%", style="bold")
    return result


def render_dashboard(data: dict[str, Any]) -> None:
    system = data["system"]
    cpu = data["cpu"]
    memory = data["memory"]

    title = Text("SYSINFO", style="bold bright_cyan")
    title.append("  /  SYSTEM DASHBOARD", style="bold white")
    subtitle = (
        f'{system["hostname"]}  •  {system["os"]} {system["os_release"]}  '
        f'•  {system["architecture"]}'
    )
    console.print(Panel.fit(title, subtitle=subtitle, border_style="bright_blue"))

    overview = Table(box=box.SIMPLE, expand=True, show_header=False, padding=(0, 1))
    overview.add_column("Key", style="cyan", width=18)
    overview.add_column("Value", style="white")
    overview.add_row("Operating system", f'{system["os"]} {system["os_release"]}')
    overview.add_row("Kernel / version", system["version"])
    overview.add_row("Architecture", system["architecture"])
    overview.add_row("Python", system["python"])
    overview.add_row("Hostname", system["hostname"])
    overview.add_row("Uptime", system["uptime"])
    console.print(Panel(overview, title="System", border_style="blue"))

    cpu_table = Table(box=box.SIMPLE, expand=True, show_header=False)
    cpu_table.add_column("Key", style="cyan", width=18)
    cpu_table.add_column("Value")
    cpu_table.add_row("Processor", cpu["name"])
    cpu_table.add_row("Cores", f'{cpu["physical_cores"] or "?"} physical / {cpu["logical_cores"] or "?"} logical')
    cpu_table.add_row("Frequency", f'{cpu["frequency_mhz"]:.0f} MHz' if cpu["frequency_mhz"] else "Unavailable")
    cpu_table.add_row("Current usage", _bar(cpu["usage_percent"]))
    console.print(Panel(cpu_table, title="CPU", border_style="magenta"))

    mem_table = Table(box=box.SIMPLE, expand=True, show_header=False)
    mem_table.add_column("Key", style="cyan", width=18)
    mem_table.add_column("Value")
    mem_table.add_row("RAM total", _gib(memory["total"]))
    mem_table.add_row("RAM used", f'{_gib(memory["used"])}  ({memory["percent"]:.1f}%)')
    mem_table.add_row("RAM available", _gib(memory["available"]))
    mem_table.add_row("RAM usage", _bar(memory["percent"]))
    mem_table.add_row("Swap", f'{_gib(memory["swap_used"])} / {_gib(memory["swap_total"])}')
    console.print(Panel(mem_table, title="Memory", border_style="green"))

    disk_table = Table(box=box.SIMPLE, expand=True)
    disk_table.add_column("Mount", style="cyan")
    disk_table.add_column("Device")
    disk_table.add_column("Filesystem")
    disk_table.add_column("Used / Total", justify="right")
    disk_table.add_column("Usage")
    for disk in data["disks"]:
        disk_table.add_row(
            disk["mountpoint"],
            disk["device"],
            disk["filesystem"],
            f'{_gib(disk["used"])} / {_gib(disk["total"])}',
            _bar(disk["percent"], width=10),
        )
    if not data["disks"]:
        disk_table.add_row("No accessible disks", "-", "-", "-", "-")
    console.print(Panel(disk_table, title="Storage", border_style="yellow"))

    network_table = Table(box=box.SIMPLE, expand=True)
    network_table.add_column("Interface", style="cyan")
    network_table.add_column("State")
    network_table.add_column("Addresses")
    for interface in data["network"]:
        state = "UP" if interface["is_up"] else "DOWN" if interface["is_up"] is False else "?"
        network_table.add_row(interface["name"], state, ", ".join(interface["addresses"]))
    if not data["network"]:
        network_table.add_row("-", "-", "No non-loopback addresses found")
    console.print(Panel(network_table, title="Network", border_style="bright_blue"))

    console.print(
        Text("Local information only • No data is transmitted", style="dim"),
        justify="center",
    )
