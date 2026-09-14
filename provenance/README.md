# Provenance and preservation

The repository contains two byte-preserving forms of the supplied packet:

- [`archive/Evergreen_Archaeology_Evidence_Packet_2026-09-01.zip`](../archive/Evergreen_Archaeology_Evidence_Packet_2026-09-01.zip)
  is the exact uploaded ZIP. Only its outer filename was normalized to remove
  the download suffix `(1)`.
- [`packet/`](../packet/) contains every original ZIP entry at its original
  relative path. No source, ledger, result, or manifest content was edited.

The original uploaded filename was
`Evergreen_Archaeology_Evidence_Packet_2026-09-01(1).zip`.

Archive SHA-256:

```text
acc272e9b889c44525d8b244a088d15c404a14eb036676327a4de0a6048476c2
```

## Three integrity layers

| Layer | Scope |
| --- | --- |
| Original experimental manifests/seals | Their historical package contents and stated coverage. Some packages are incomplete as documented. |
| September 1 `PACKET_MANIFEST.json` | 66 recovery-packet files; it excludes itself. This is a recovery manifest, not an original experimental seal. |
| September 2 `source_manifest.json` | The exact uploaded ZIP and all 67 expanded files, including the original packet manifest. |

The new [source manifest](source_manifest.json) records original paths, sizes,
and hashes. `verify_repository.py` checks all three representations relevant
to this assembly: the uploaded archive, its expanded files, and the original
recovery-packet manifest. It does not re-adjudicate historical experimental
manifest claims.

The original inventory includes one cached Python bytecode file and several
download remnants. They are preserved because removing them would change the
packet and break its supplied manifest. New runtime caches elsewhere in the
repository are ignored. `.gitattributes` disables line-ending conversion for
all archived evidence so checkouts preserve exact bytes.

## Added during repository assembly

The root README, upload guide, integrity checker and its tests, generated
reading views, GitHub workflow, and repository documentation are new. The
September 2 validation outputs live outside the preserved packet.

The generated claim pages copy every original field and link back to the
authoritative JSON. Recovery-queue entries retain their original status and
wording. Regenerate or check these views with `tools/build_indexes.py`.

Hashes identify bytes. This repository does not turn recovery timestamps into
composition dates, create independent replication, or manufacture missing
artifacts. Git history begins with this assembly rather than simulated
historical commits.
