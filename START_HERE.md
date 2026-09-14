# Start here: publishing and mirroring

This guide records how the repository is published, so a mirror or a
re-upload reproduces the same tree. Repository name: **evergreen-archaeology**.

Repository description:

> Raised, Not Rented research archaeology: preserved sources, claim records, frozen results, provenance checks, and an open recovery queue.

## Create and upload

1. [Create an empty GitHub repository](https://github.com/new) named
   `evergreen-archaeology`. Choose your desired visibility. Leave the generated
   README, `.gitignore`, and license options off.
2. Upload the tree's contents while preserving directories. `README.md`
   belongs at the repository root. Include `.github`, `.gitattributes`, and
   `.gitignore`. Use separate upload batches if needed.
3. Check the **Actions** tab after the upload. The default workflow verifies
   preservation and reading indexes.

GitHub's browser instructions are in
[Adding a file to a repository](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository).

## Upload with Git

From the repository root, replace `YOUR-USERNAME`
with your account or organization and run:

```bash
git init -b main
git add .
git commit -m "Preserve Evergreen archaeology packet with reading indexes"
git remote add origin https://github.com/YOUR-USERNAME/evergreen-archaeology.git
git push -u origin main
```

Use your normal GitHub authentication and Git author settings. The Git route is
the preferred one: it carries the cached `.pyc` entry that the original packet
manifest requires, which browser uploads and some archive tools silently drop.
See GitHub's
[local repository upload guide](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github).

## First checks

With Python 3.12 or newer:

```bash
python verify_repository.py
python tools/build_indexes.py --check
python -m unittest discover -s tests -v
```

No `pip install` is needed for these commands. To repeat the two frozen v0.1
experiments, use `python -I packet/verify_packet.py --replay`. Expect both
processes to complete, with research verdicts `PASS` and `WOUNDED` respectively.

The [claim index](docs/CLAIMS.md) is the quickest route into the evidence.
The [recovery queue](docs/RECOVERY_QUEUE.md) preserves work still open in the
September 1 packet. Licensing scope is in
[LICENSE_STATUS.md](LICENSE_STATUS.md).
