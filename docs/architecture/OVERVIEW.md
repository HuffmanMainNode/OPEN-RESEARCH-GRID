# Architecture overview

## Purpose
A local-first, auditable workflow for moving a target from nomination to evidence-backed understanding and, where appropriate, an independently implemented and validated capability.

## Implemented layers
1. **CLI:** command parsing and output.
2. **Registry:** one JSON dossier per target in a local directory.
3. **Validation:** required fields, safe target IDs, and evidence vocabulary.
4. **Export:** portable JSON output.

The initial registry has no network behavior and does not execute target code.

## Planned layers
- Target catalog and authorization/scope metadata
- Source ledger with provenance and access dates
- Capability map: behaviors, interfaces, inputs, outputs, constraints
- Independent implementation workbench
- Validation engine: tests, reproducibility, security and license checks
- Community task and review workflow
- Optional allowlisted automation and bounded assistants

## Lifecycle
`Target proposal → Public-source dossier → Capability decomposition → Independent design → Build → Validation → Release review`

A source description does not prove an implementation works.

## Data handling
Records are local JSON under `.org/`, excluded from Git by default. The CLI does not transmit records or make outbound requests. Users must inspect exports before sharing.

## Security model
This CLI is a data utility, not a sandbox. Future analysis adapters must be isolated, permission-scoped, and disabled by default until reviewed.
