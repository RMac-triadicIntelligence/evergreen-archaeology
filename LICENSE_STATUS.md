# License status

Resolved. This file records the scope decision; `LICENSE` is the operative text.

| Material | Terms |
| --- | --- |
| Repository tooling and generated docs (`verify_repository.py`, `tools/`, `tests/`, `docs/`, `.github/`) | Business Source License 1.1 (licensor Soulshine, Change Date 2030-12-25) |
| Preserved evidence (`archive/`, `packet/`) | Not relicensed. Reproduced as recovered, under whatever notices each artifact carries. |

The earlier state of this file — "not yet specified" — applied to the packet as
supplied on September 1, 2026. The packet did not include repository-wide terms,
and none were invented during assembly. Apache-2.0 was chosen afterward for
material created for this repository. On 2026-12-25 that material moved to the
Business Source License 1.1; copies published before then remain available under
Apache-2.0 as published.

Two consequences worth stating plainly:

- A downstream user may reuse the checking tools for non-production use. Reuse of a preserved
  source file is governed by that file, not by this repository.
- Nothing here grants rights the recovery pass did not have. Recovery
  established which bytes survived, not who may license them.
