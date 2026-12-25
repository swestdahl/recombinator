"""Acquire exact source bytes or stop on drift. Use a fresh directory."""
import json,hashlib,pathlib,subprocess
for name,item in json.load(open('sources.json')).items():
 if 'url' not in item:continue
 path=pathlib.Path(name)
 if not path.exists():subprocess.run(['curl','-fsSL',item['url'],'-o',name],check=True)
 if hashlib.file_digest(path.open('rb'),'sha256').hexdigest()!=item['sha256']:raise ValueError('source changed: '+name)
