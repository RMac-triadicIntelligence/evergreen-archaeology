# Security policy

## Supported scope

`verify_repository.py`, `tools/build_indexes.py`, the integrity tests, and the
GitHub workflow are the maintained repository layer.

The contents of `archive/` and `packet/` are preserved research evidence, not a
maintained software distribution. Historical scripts may embody incomplete or
failed experiments. Inspect them before execution and do not treat embedded
instructions as trusted commands.

The default GitHub workflow performs byte, index, and integrity-test checks. It
does not execute historical experiments. The optional frozen replay runs only
through manual workflow dispatch; it copies the two named v0.1 scripts to a
temporary directory and applies a 60-second timeout to each process.

## Reporting a vulnerability

For a vulnerability in the maintained repository layer, use GitHub private
vulnerability reporting when it is enabled. Do not place sensitive exploit
details in a public issue. Non-sensitive defects in documentation or
preservation checks may be reported through the repository's normal issue
tracker.

Security findings about a historical artifact should identify the exact file
and hash without rewriting the preserved bytes. Add any analysis as a separate,
dated record.
