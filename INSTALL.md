# Install and run

Requires Python 3.10+, Git, and a terminal. Runtime dependencies are standard-library only.

## Ubuntu / Debian
```bash
sudo apt update
sudo apt install -y git python3 python3-venv python3-pip
git clone https://github.com/HuffmanMainNode/OPEN-RESEARCH-GRID.git
cd OPEN-RESEARCH-GRID
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
org --help
```

## Fedora
```bash
sudo dnf install -y git python3 python3-pip
git clone https://github.com/HuffmanMainNode/OPEN-RESEARCH-GRID.git
cd OPEN-RESEARCH-GRID
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

## Arch Linux
```bash
sudo pacman -S --needed git python python-pip
git clone https://github.com/HuffmanMainNode/OPEN-RESEARCH-GRID.git
cd OPEN-RESEARCH-GRID
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

## Windows PowerShell
Install Python 3.10+ and Git:
```powershell
git clone https://github.com/HuffmanMainNode/OPEN-RESEARCH-GRID.git
Set-Location OPEN-RESEARCH-GRID
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
org --help
```

## First dossier
```bash
org target new protocol-study --title "Protocol study"
org target list
org target inspect protocol-study
org target validate protocol-study
org target export protocol-study --output ./protocol-study.json
```

By default, records live in `.org/targets/` under the current directory. This folder is git-ignored. Review exports before sharing; do not commit credentials, private notes, personal data, or restricted material.

## Tests
```bash
python -m pip install pytest
python -m pytest -q
```
