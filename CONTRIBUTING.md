# Contributing

We welcome engineers, researchers, documentarians, testers, designers, and educators. Contributions should be scoped, reproducible, and supported by evidence.

## Development
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m pip install pytest
python -m pytest -q
org --help
```
Windows PowerShell activation: `.venv\Scripts\Activate.ps1`.

## Standards
- Add tests for behavior changes and bug fixes.
- Prefer the standard library unless a dependency has a clear reviewed need.
- Keep paths contained within the selected registry.
- Never log or commit secrets.
- Preserve source provenance and distinguish fact from inference.
- Document platform-specific behavior and limitations.
- CI supports Linux and Windows only; do not add macOS runners.
- Do not describe planned capabilities as implemented.

## Research contributions
State the research question, scope, sources, access date, evidence level, limitations, and validation method. Use public materials or systems for which you have explicit authorization. Read [SECURITY.md](SECURITY.md) and [docs/research/PLAYBOOK.md](docs/research/PLAYBOOK.md).

## Pull request checklist
- [ ] Rationale and scope are clear.
- [ ] Tests added or updated and pass locally.
- [ ] Documentation and examples updated.
- [ ] No secrets, private data, or restricted material included.
- [ ] Claims and limitations are accurate.
