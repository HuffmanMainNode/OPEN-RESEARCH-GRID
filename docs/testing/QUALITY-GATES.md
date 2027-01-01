# Quality gates and verification policy

Open Research Grid uses explicit gates so a green check means something repeatable. A successful CI run verifies only the checks it actually executed; it is not proof that every behavior is correct or that the whole research platform is complete.

## Pull request / push checks

The current CI matrix runs on:
- Ubuntu latest and Windows latest
- Python 3.10, 3.11, and 3.12

Each matrix job must:
1. Install the package and declared test dependencies.
2. Compile all source and test modules.
3. Run the complete automated test suite.
4. Pass `pip check`.
5. Build source and wheel distributions.
6. Install the built wheel and execute CLI version/help smoke tests.

No macOS runner is configured.

## Test layers

- **Unit tests:** target identifiers, record creation, file handling, evidence vocabulary, date and URL validation, malformed input.
- **CLI tests:** command parsing and end-to-end create/list/inspect/validate/export flows.
- **Build checks:** wheel and source distribution creation, then installed-wheel smoke tests.
- **Platform matrix:** behavior under supported Python versions on Linux and Windows.

As functionality expands, add contract tests, property-based tests, fuzzing for parsers, and integration tests for each adapter. These must be introduced with the feature they verify, not claimed prematurely.

## Failure handling

- A failed job blocks release readiness.
- A queued or in-progress job is not a pass.
- A skipped check requires documented justification.
- Diagnose the failing step; do not hide or weaken a test just to turn the badge green.
- Fix the cause, add a regression test, and rerun the full required matrix.
- Record known limitations and flaky infrastructure separately from product defects.

## Release gate

A release candidate may be prepared only when:
- The exact candidate commit has all six matrix jobs completed successfully.
- The test suite, compile check, dependency check, distribution build, and installed-wheel smoke test pass.
- No required check is pending, skipped without justification, or failing.
- The version, changelog, installation instructions, and supported platforms agree.
- Security, privacy, licensing, provenance, and release claims have been reviewed.
- The maintainer has inspected the final artifact and release notes.

A green run on an earlier commit does not qualify a later commit. Re-run and verify the exact release-candidate SHA.
