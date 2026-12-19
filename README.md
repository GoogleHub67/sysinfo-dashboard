# sysinfo

A professional terminal dashboard for viewing local system information on **Windows and Linux**.

## Features

- Operating system and Python details
- CPU model, logical/physical cores, frequency and current usage
- Memory and swap usage
- Disk capacity and usage
- Hostname, network interfaces and private IP addresses
- System uptime
- Optional JSON export

## Requirements

- Python 3.9+
- Windows 10/11 or a modern Linux distribution

## Install

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**Linux**
```bash
source .venv/bin/activate
```

Install the project:

```bash
python -m pip install -e .
```

## Run

```bash
sysinfo
```

Or, without installing the command:

```bash
python -m sysinfo
```

Export the collected information to JSON:

```bash
sysinfo --json system-report.json
```

## Privacy

The tool reads local system information and displays it in your terminal. It does not upload or transmit information. Treat exported reports as potentially sensitive because they can contain hostnames, local IP addresses, disk names and other details about your device.

## Project structure

```text
sysinfo/
├── sysinfo/
│   ├── __init__.py
│   ├── __main__.py
│   ├── main.py
│   ├── collectors.py
│   └── dashboard.py
├── tests/
│   └── test_collectors.py
├── .gitignore
├── LICENSE
├── pyproject.toml
└── README.md
```

## Development

Run tests with:

```bash
python -m unittest discover -s tests -v
```

## License

MIT. See [LICENSE](LICENSE).
