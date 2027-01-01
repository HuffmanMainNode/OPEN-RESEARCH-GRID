# Pre-release checklist

Use this checklist for every alpha, beta, release candidate, and stable release. Do not publish a pre-release merely because packaging completed.

## Candidate identity
- [ ] Version follows the project's versioning policy.
- [ ] Candidate tag points to the exact commit under review.
- [ ] Changelog describes changes, compatibility, and known limitations.
- [ ] README and install instructions match the candidate.

## Automated verification
- [ ] All six Linux/Windows × Python 3.10/3.11/3.12 jobs completed successfully on the exact candidate SHA.
- [ ] Source and tests compile.
- [ ] Full automated test suite passes.
- [ ] Dependency consistency check passes.
- [ ] Source distribution and wheel build successfully.
- [ ] Built wheel installs and CLI smoke tests pass.
- [ ] No required job remains queued, in progress, skipped without explanation, or failed.

## Engineering review
- [ ] Changed code has tests for normal, boundary, and malformed inputs.
- [ ] Regression tests cover every defect fixed for this candidate.
- [ ] Error paths are understandable and do not silently discard important failures.
- [ ] No secrets, private data, or unintended generated files are included.
- [x] Repository license is MIT; dependency and third-party provenance review remains required.
- [ ] Security and privacy implications are documented.
- [ ] Documentation does not overstate implemented capabilities.

## Publication
- [ ] Artifact names and checksums are verified.
- [ ] Release notes state supported platforms and known limitations.
- [ ] Candidate is marked as a pre-release only after all required gates pass.
- [ ] Stable release waits for candidate feedback and any required fixes.

## Current initial milestone status

The latest packaging CI run passed all six Linux/Windows × Python 3.10/3.11/3.12 jobs on commit `3524315b7fa0c8e16aa0acca678ff42a162f3d54` ([run 53092775185](https://github.com/HuffmanMainNode/OPEN-RESEARCH-GRID/actions/runs/53092775185)). Each job compiled source/tests, ran the suite, checked dependency consistency, built sdist and wheel, ran Twine metadata checks, and installed/smoke-tested the wheel. A source distribution, wheel, and SHA-256 manifest were uploaded as Actions artifact `open-research-grid-3524315b7fa0c8e16aa0acca678ff42a162f3d54-dist` (artifact digest: `sha256:f67da4337e263bf9ede9f6fee680722a47b44657bdae3f155ecbe9a6b8cc031a`).

**Release status:** MIT is now declared in the root LICENSE and Python package metadata. A verified build artifact exists, but no version tag or permanent GitHub Release assets have been published. Do not promote a release until the exact candidate tag passes all gates and third-party provenance review is complete.
