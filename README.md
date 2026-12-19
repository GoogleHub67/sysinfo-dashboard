# sysinfo-dashboard

A cross-platform system information dashboard for **Windows and Linux**, built with Python.

`sysinfo` collects and displays essential system information in a clean, colourful terminal interface. It also supports exporting system information as JSON for further analysis and record-keeping.

## Features

- **Cross-platform:** Supports Windows and Linux.
- **System information:** Displays operating system, processor, memory, storage, and other system details.
- **Terminal dashboard:** Clean terminal interface powered by [Rich](https://github.com/Textualize/rich).
- **System monitoring data:** Collects information using [psutil](https://github.com/giampaolo/psutil).
- **JSON export:** Export system information into a JSON file.
- **Command-line interface:** Run the dashboard directly using the `sysinfo` command.
- **Standalone Windows executable:** Run the application without installing Python.

## Installation

### Option 1: Install using pip (recommended)

Requires Python 3.9 or later.

**Windows:**

```cmd
py -m pip install sysinfo-dashboard
```

**Linux:**

```bash
python3 -m pip install sysinfo-dashboard
```

After installation, you can launch the dashboard directly:

```bash
sysinfo
```

No need to navigate to the project directory or execute a Python file manually.

The package creates the `sysinfo` command through its command-line entry point.

> **Note:** Make sure Python's scripts directory is included in your system's `PATH`. Otherwise, your terminal may not recognize the `sysinfo` command.

### Option 2: Standalone Windows executable

Windows users can download `sysinfo.exe` from the [GitHub Releases](https://github.com/GoogleHub67/sysinfo-dashboard/releases) page.

The standalone executable does not require a separate Python installation.

Download the executable and run it from CMD or another terminal.

To use `sysinfo` from any directory, place the executable in a directory included in your Windows `PATH`.

## Usage

### Launch the dashboard

```bash
sysinfo
```

### Export system information as JSON

```bash
sysinfo --json report.json
```

This exports the collected system information to `report.json`.

## Requirements

| Requirement | Version |
|---|---|
| Python | 3.9 or later |
| psutil | 5.9 or later |
| Rich | 13.7 or later |

Dependencies are installed automatically when installing through pip.

## Building from source

Clone the repository:

```bash
git clone https://github.com/GoogleHub67/sysinfo-dashboard.git
cd sysinfo-dashboard
```

Install the project:

**Windows:**

```cmd
py -m pip install .
```

**Linux:**

```bash
python3 -m pip install .
```

Run:

```bash
sysinfo
```

### Building a standalone executable

Install PyInstaller:

```bash
python -m pip install pyinstaller
```

Build the executable:

```bash
python -m PyInstaller --clean --onefile --name sysinfo build_sysinfo.py
```

The generated executable will be placed in the `dist/` directory.

**Note:** PyInstaller builds are platform-specific. Build the executable on the target operating system.

## Project structure

```text
sysinfo-dashboard/
│
├── sysinfo/
│   ├── __init__.py
│   ├── __main__.py
│   ├── build_sysinfo.py
│   ├── collectors.py
│   ├── dashboard.py
│   └── main.py
│
├── tests/
│   └── test_collectors.py
│
├── build_sysinfo.py
├── sysinfo.spec
├── pyproject.toml
├── README.md
├── LICENSE
└── .gitignore
```

## Releases

Download the latest version from [GitHub Releases](https://github.com/GoogleHub67/sysinfo-dashboard/releases).

Available distributions:

| File | Description |
|---|---|
| `sysinfo.exe` | Standalone Windows executable |
| `.whl` | Installable Python wheel |
| `.tar.gz` | Python source distribution |

The Python distributions support Windows and Linux. The standalone executable is currently provided for Windows.

## Dependencies

This project uses:

- [psutil](https://github.com/giampaolo/psutil) — system and process information.
- [Rich](https://github.com/Textualize/rich) — terminal formatting and dashboard rendering.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

**Version:** 1.0.0

**Repository:** [GoogleHub67/sysinfo-dashboard](https://github.com/GoogleHub67/sysinfo-dashboard)
