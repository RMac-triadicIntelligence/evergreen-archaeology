#!/usr/bin/env python3
"""Check the recovery packet; optionally replay frozen v0.1 in a temp directory.

These are byte-integrity/reproduction checks, not independent scientific validation.
Run from an extracted packet with Python 3.12+: python verify_packet.py [--replay]
"""
from pathlib import Path
import argparse, hashlib, json, shutil, subprocess, sys, tempfile

root=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
parser=argparse.ArgumentParser()
parser.add_argument('--replay',action='store_true')
args=parser.parse_args()
manifest=json.loads((root/'PACKET_MANIFEST.json').read_text())
fail=[]
for item in manifest['files']:
 p=root/item['path']
 if not p.is_file() or sha(p)!=item['sha256']:fail.append(item['path'])
print(json.dumps({'packet_integrity':not fail,'checked':len(manifest['files']),'failures':fail},indent=2))
if fail:raise SystemExit(1)
if args.replay:
 results=[]
 with tempfile.TemporaryDirectory(prefix='evergreen_archival_replay_') as td:
  run=Path(td)
  for name in ['genesis_palette_bridge_v0_1.py','redteam_genesis_palette_bridge_v0_1.py']:
   shutil.copyfile(root/'originals'/name,run/name)
  for name in ['genesis_palette_bridge_v0_1.py','redteam_genesis_palette_bridge_v0_1.py']:
   result=name.replace('.py','_result.json')
   p=subprocess.run([sys.executable,name],cwd=run,capture_output=True,text=True,timeout=60)
   output=run/result;old=root/'originals'/result
   equal=output.is_file() and output.read_bytes()==old.read_bytes()
   record=json.loads(output.read_text()) if output.is_file() else {}
   results.append({'source':name,'exit_code':p.returncode,'byte_identical':equal,'verdict':record.get('verdict',record.get('result'))})
 print(json.dumps({'qualification':'Informed replay, not independent replication','python':sys.version,'results':results},indent=2))
 if not all(r['byte_identical'] and r['exit_code']==0 for r in results):raise SystemExit(2)
