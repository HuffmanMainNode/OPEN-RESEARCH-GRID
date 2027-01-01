# Open Research Grid

**Linux-first open-source research and reverse-engineering workbench.**

Identify technology targets, study public knowledge, map capabilities, design independent implementations, and validate what can responsibly be released. The governing principle is **evidence first; implementation second; claims only after verification.**

## Status: initial CLI foundation

This first milestone is a working local Python CLI and JSON target registry. It is not yet a distributed intelligence platform, autonomous agent network, binary-analysis engine, or hosted dashboard.

| Capability | Status |
|---|---|
| Local target registry | Implemented |
| Create, list, inspect, validate, export | Implemented in initial CLI |
| Network collection / crawling | Not included |
| Automated binary analysis | Not included |
| AI agents / swarm execution | Planned, human-gated |
| Dashboard / hosted service | Planned |

## Quick start

Requires Python 3.10+. Runtime uses the Python standard library.

```bash
git clone https://github.com/HuffmanMainNode/OPEN-RESEARCH-GRID.git
cd OPEN-RESEARCH-GRID
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
org --help
org target new sample-library
org target list
org target inspect sample-library
org target validate sample-library
org target export sample-library --output sample-library.json
```

Windows PowerShell activation: `.venv\Scripts\Activate.ps1`. See [INSTALL.md](INSTALL.md).

## Research lifecycle

1. Nominate a target and research question.
2. Study public, lawfully accessible documentation and source material.
3. Record provenance, access dates, limitations, and confidence.
4. Decompose documented capabilities into testable behaviors.
5. Design an independent implementation using permitted materials.
6. Build and validate in a controlled environment.
7. Review security, licensing, privacy, and release claims.
8. Publish reproducible artifacts and known limitations.

Evidence labels: `VERIFIED`, `DOCUMENTED`, `INFERRED`, `HYPOTHESIS`, `UNKNOWN`, `BLOCKED`. They are not interchangeable. See [the research playbook](docs/research/PLAYBOOK.md).

## Repository map

- `src/org/` — CLI and filesystem registry.
- `tests/` — automated tests.
- `docs/` — architecture, Linux workflow, research, reverse-engineering, use cases.
- `targets/templates/` — reusable dossier template.
- `targets/examples/` — explicitly fictional sample.
- `.github/workflows/` — Linux and Windows CI only.

## Safety and scope

This project supports authorized research, public-source study, interoperability work, and defensive analysis. It does not authorize access to private systems or data. Do not bypass authentication, access controls, paywalls, DRM, or rate limits; do not use leaked credentials, stolen data, or trade secrets. Test only systems you own or are explicitly authorized to assess.

Read [SECURITY.md](SECURITY.md) and [CONTRIBUTING.md](CONTRIBUTING.md). Use established cryptographic standards and maintained libraries; do not invent cryptographic primitives.

## License

MIT. See [LICENSE](LICENSE). Third-party materials, if added, retain their original license and attribution requirements.

## Testing and releases

CI verifies Linux and Windows on Python 3.10–3.12, including compilation, automated tests, dependency consistency, source/wheel builds, and installed-wheel CLI smoke tests. Tag-triggered packaging produces source and wheel distributions plus SHA-256 checksums; it does not publish a GitHub Release automatically. See [quality gates](docs/testing/QUALITY-GATES.md) and the mandatory [pre-release checklist](PRE-RELEASE-CHECKLIST.md).

## Roadmap and contribution

See [ROADMAP.md](ROADMAP.md) for shipped versus planned work and [CONTRIBUTING.md](CONTRIBUTING.md) to participate. Planned capabilities are not represented as implemented.
