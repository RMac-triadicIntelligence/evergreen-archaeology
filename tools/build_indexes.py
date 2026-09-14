#!/usr/bin/env python3
"""Render GitHub reading indexes directly from the unchanged packet JSON."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from urllib.parse import quote
import zipfile


ROOT = Path(__file__).resolve().parents[1]


def cell(value) -> str:
    return str(value).replace("|", "\\|").replace("\n", "<br>")


def link(path: str) -> str:
    return quote(path, safe="/._-")


def render(root: Path) -> dict[str, str]:
    packet = root / "packet"
    claims = json.loads((packet / "archaeology_claim_records.json").read_text(encoding="utf-8"))
    sources = json.loads((packet / "source_index.json").read_text(encoding="utf-8"))
    queue = json.loads((packet / "recovery_queue.json").read_text(encoding="utf-8"))
    outputs = {}
    rows = [
        "# Claim index", "", "Generated from the unchanged [claim records](../packet/archaeology_claim_records.json).",
        "", claims["status_policy"], "",
        "Each record below preserves every field and its exact text. These dispositions were recorded in the September 1 packet.",
        "", "| Record | Artifact | Recorded archaeological disposition |", "| --- | --- | --- |",
    ]
    for card in claims["cards"]:
        record_id = card["artifact_id"]
        rows.append(f"| [{record_id}](claims/{record_id}.md) | {cell(card['artifact_name'])} | {cell(card['archaeological_disposition'])} |")
        record = [
            f"# {record_id}: {card['artifact_name']}", "",
            "[Claim index](../CLAIMS.md) · [Authoritative JSON](../../packet/archaeology_claim_records.json)", "",
            "Generated reading view. All fields below come directly from the September 1 claim record; no status or wording was revised.",
        ]
        for field, value in card.items():
            record.extend(["", f"## {field.replace('_', ' ').capitalize()}", ""])
            if isinstance(value, list):
                for item in value:
                    if field == "available_raw_artifacts_hashes_results" and (packet / "originals" / item).is_file():
                        record.append(f"- [{item}]({link('../../packet/originals/' + item)})")
                    else:
                        record.append(f"- {item}")
            elif isinstance(value, str):
                record.append(value)
            else:
                record.extend(["```json", json.dumps(value, ensure_ascii=False, indent=2), "```"])
        outputs[f"docs/claims/{record_id}.md"] = "\n".join(record) + "\n"
    outputs["docs/CLAIMS.md"] = "\n".join(rows) + "\n"

    rows = [
        "# Recovered source index", "",
        "Generated from the unchanged [source index](../packet/source_index.json).",
        "", sources["hash_policy"], "",
        "The full JSON retains recovered file identities and catalog timestamps. Hashes below are the first 12 characters of each full recovery SHA-256.",
        "", "| Recovered file or package | Bytes | Recovery SHA-256 prefix |", "| --- | ---: | --- |",
    ]
    for item in sources["files"]:
        name = item["filename"]
        rows.append(f"| [{cell(name)}]({link('../packet/originals/' + name)}) | {item['bytes']:,} | `{item['recovery_sha256'][:12]}` |")
    rows.extend(["", "PDF/DOCX originals remain authoritative. [Extracted text](../packet/extracted_text/) is a convenience reading aid."])
    outputs["docs/SOURCES.md"] = "\n".join(rows) + "\n"

    rows = [
        "# Recovery queue", "",
        "Generated from the unchanged [recovery queue](../packet/recovery_queue.json).",
        "", "These are the eleven open retrieval/review items recorded on September 1, 2026. Their presence here does not mark them as completed or execute their proposed next steps.",
    ]
    for number, item in enumerate(queue, 1):
        rows.extend(["", f"## {number}. {item['branch']}", "", "**Recorded recovery state**", "", item["recovery"], "", "**Recorded next step**", "", item["next"]])
    outputs["docs/RECOVERY_QUEUE.md"] = "\n".join(rows) + "\n"

    rows = [
        "# Preserved nested packages", "",
        "These ten ZIP packages remain unchanged inside the packet. Listings below expose their contents for navigation without running historical code.",
        "", "Directory entries are omitted. See [validation](VALIDATION.md) for the recorded incomplete July v1 package.",
    ]
    for archive in sorted((packet / "originals").glob("*.zip")):
        with zipfile.ZipFile(archive) as zipped:
            names = [entry.filename for entry in zipped.infolist() if not entry.is_dir()]
        rows.extend(["", f"## {archive.name}", "", f"[Download original package]({link('../packet/originals/' + archive.name)}) · {len(names)} files", "", "```text", *names, "```"])
    outputs["docs/ARCHIVES.md"] = "\n".join(rows) + "\n"
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail when a generated view is missing or differs")
    args = parser.parse_args()
    outputs = render(ROOT)
    changed = []
    for name, content in outputs.items():
        path = ROOT / name
        if args.check:
            if not path.is_file() or path.read_bytes() != content.encode("utf-8"):
                changed.append(name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
    if changed:
        print("Generated views differ from the source JSON:\n" + "\n".join(changed))
        return 1
    print(f"{'Verified' if args.check else 'Generated'} {len(outputs)} reading views from the preserved packet.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
