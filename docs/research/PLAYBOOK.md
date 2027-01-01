# Public-source research playbook

## 1. Define the question
Write a narrow, answerable research question. State target, intended outcome, and exclusions.

## 2. Establish boundaries
Use public documentation, standards, papers, public repositories with compatible licenses, official sandboxes, authorized APIs, and systems you own or have written permission to test. Do not bypass authentication, access controls, paywalls, DRM, or rate limits. Do not use leaked credentials, stolen data, trade secrets, or unauthorized private systems.

## 3. Record sources
For each source capture title, canonical URL, publisher/author when known, access date (ISO 8601), evidence level, relevant section, and limitations.

## 4. Evidence vocabulary
| Label | Meaning |
|---|---|
| VERIFIED | Independently checked with recorded method |
| DOCUMENTED | Explicitly stated by a credible source |
| INFERRED | Reasoned conclusion from available evidence |
| HYPOTHESIS | Proposed explanation awaiting testing |
| UNKNOWN | Insufficient evidence |
| BLOCKED | Cannot proceed within current authorization or safety scope |

A vendor statement is DOCUMENTED, not automatically VERIFIED.

## 5. Decompose capabilities
Record observable behavior, inputs, outputs, interfaces, constraints, dependencies, failure modes, and evidence. Separate documented behavior from assumptions.

## 6. Design independently
Prefer clean-room implementation where appropriate. Use public specifications and authorized observations. Do not copy protected code, assets, or confidential materials. Use established cryptographic standards and maintained libraries; do not invent primitives.

## 7. Validate
Define expected behavior before testing. Record environment, tool versions, test data provenance, commands, results, and limitations. Isolate untrusted artifacts.

## 8. Release review
Review security, privacy, licensing, provenance, reproducibility, and claims. Remove secrets and private data. A dossier is not proof of a working reconstruction.
