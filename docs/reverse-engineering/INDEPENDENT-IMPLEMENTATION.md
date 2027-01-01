# Independent implementation guide

Reverse engineering here means building an evidence-backed understanding and, where lawful and appropriate, independently reproducing documented or observable behavior.

## Workflow
1. Define an interoperability or learning question.
2. Review public specifications and permitted materials.
3. Record provenance and licensing constraints.
4. Describe observable behavior without assuming internal design.
5. Write testable input/output examples.
6. Design an independent architecture.
7. Implement against defined behavior.
8. Test edge cases, failure modes, and compatibility.
9. Review security, privacy, and release claims.

## Clean-room discipline
Where appropriate, separate research and implementation roles. Keep references, notes, and implementation code traceable. Do not copy proprietary source, confidential documentation, leaked materials, or protected assets.

## Release gate
Do not call a capability reproduced until tests demonstrate the defined behavior. Do not imply full compatibility based on a small sample. Publish exact scope, test evidence, and unsupported cases.
