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

The latest recorded CI run passed all six Linux/Windows × Python 3.10/3.11/3.12 jobs on commit `6df1935a1706516714c71a3c0423240f27b8e775` ([run 53084336662](https://github.com/HuffmanMainNode/OPEN-RESEARCH-GRID/actions/runs/53084336662)). Each job compiled source/tests, ran the suite, checked dependency consistency, built sdist and wheel, and installed/smoke-tested the wheel.\n\n**Release remains blocked:** the repository has no `LICENSE` file and no license selection has been confirmed; candidate artifacts and checksums have not been published as a GitHub release. Do not create or promote a release until licensing is resolved and the exact tagged commit passes every gate above.
