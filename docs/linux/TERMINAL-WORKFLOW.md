# Linux terminal workflow

Linux is the primary documented environment. Do not run unknown target code on a daily-use host.

## Prepare
```bash
mkdir -p ~/research-grid/work
cd ~/research-grid/work
git clone https://github.com/HuffmanMainNode/OPEN-RESEARCH-GRID.git
cd OPEN-RESEARCH-GRID
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

## Create and validate
```bash
org target new protocol-study --title "Protocol study"
org target inspect protocol-study
org target validate protocol-study
org target export protocol-study --output protocol-study.json
```

Edit `.org/targets/protocol-study.json` to add sources and capabilities. Record only material actually reviewed.

## Safer analysis environment
For future reverse-engineering tasks, use a disposable VM or container, non-privileged accounts, snapshots, no shared host credentials, and restricted networking. The current ORG CLI does not execute or analyze binaries.

## Useful habits
- Confirm location with `pwd` and `ls -la`.
- Check `git status --short` before committing.
- Record command lines, tool versions, and hashes when reproducibility matters.
- Keep raw source snapshots separate from normalized notes.
- Never put secrets in shell history or public issue reports.
