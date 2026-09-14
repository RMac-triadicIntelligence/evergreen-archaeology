# Repository-assembly validation

These are current assembly checks dated **2026-09-02**. The original September 1
checks remain unchanged under [packet/checks/](../packet/checks/).

| Output | Scope |
| --- | --- |
| [frozen_replay_2026-09-02.txt](frozen_replay_2026-09-02.txt) | Original 66-entry checker plus both frozen v0.1 replays. |
| [repository_integrity.json](repository_integrity.json) | Archive and all 67 expanded files compared to the assembly manifest. |
| [index_check.txt](index_check.txt) | 18 generated reading views checked against preserved source material. |
| [integrity_tests.txt](integrity_tests.txt) | Seven focused tests of preservation failure detection. |

The original core remains `PASS`; the original adversarial verdict remains
`WOUNDED`. Both result files reproduced byte-for-byte on Python 3.12.13 on Linux.
This is informed replay, not independent replication.
