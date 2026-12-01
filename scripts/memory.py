#!/usr/bin/env python3
"""Persistent local topic memory with source freshness checks."""
import argparse, hashlib, json, os, pathlib, re, subprocess, tempfile
TOPICS = "design expressions widgets hardware firmware simulator documentation ota validator architecture".split()
SECRET = re.compile(r"(^\.env(?:\.|$)|secret|credential|password|token|private.key|\.pem$|\.key$)", re.I)
def git(root,*args):
    return subprocess.check_output(["git","-C",str(root),*args],stderr=subprocess.PIPE).decode().strip()
def root_for(root):
    return pathlib.Path(git(root,"rev-parse","--show-toplevel")).resolve()
def folder(root):
    return pathlib.Path(git(root,"rev-parse","--absolute-git-dir"))/"pdk-memory"
def fingerprint(root,name):
    rel=pathlib.PurePosixPath(name.replace("\\","/"))
    if rel.is_absolute() or not rel.parts or ".." in rel.parts or ":" in rel.parts[0] or any(x==".git" or SECRET.search(x) for x in rel.parts):
        raise ValueError("unsafe source path")
    p=root
    for part in rel.parts:
        p=p/part
        if p.is_symlink(): raise ValueError("symlink not supported")
    if not p.resolve().is_relative_to(root) or not p.is_file(): raise ValueError("missing source")
    with p.open("rb") as f: data=f.read(8388609)
    if len(data)>8388608: raise ValueError("source too large")
    return hashlib.sha256(data).hexdigest()
def save(root,topic,note,sources):
    if topic not in TOPICS or not note.strip() or len(note)>6000 or len(sources)>32: raise ValueError("invalid checkpoint")
    data={"schema":1,"topic":topic,"note":note,"sources":{s:fingerprint(root,s) for s in sources}}
    d=folder(root); d.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(dir=d)
    try:
        with os.fdopen(fd,"w",encoding="utf-8") as f: json.dump(data,f,ensure_ascii=False)
        os.replace(tmp,d/(topic+".json"))
    finally:
        if os.path.exists(tmp): os.unlink(tmp)
def load(root,topic):
    if topic not in TOPICS: raise ValueError("unknown topic")
    p=folder(root)/(topic+".json")
    if not p.exists(): return {"status":"MISSING","topic":topic}
    if p.stat().st_size>65536: raise ValueError("invalid checkpoint size")
    d=json.loads(p.read_text(encoding="utf-8"))
    if d.get("schema")!=1 or d.get("topic")!=topic: raise ValueError("invalid schema")
    changed=[]
    for s,h in d["sources"].items():
        try:
            if fingerprint(root,s)!=h: changed.append(s)
        except (OSError,ValueError): changed.append(s)
    return {"topic":topic,"status":"STALE" if changed else "SOURCE_MATCH" if d["sources"] else "UNVERIFIED_NOTE","changed_sources":changed,"sources":list(d["sources"]),"note":d["note"]}
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--root",type=pathlib.Path,default=pathlib.Path.cwd())
    sub=p.add_subparsers(dest="cmd",required=True)
    l=sub.add_parser("load"); l.add_argument("topic",choices=TOPICS)
    s=sub.add_parser("save"); s.add_argument("topic",choices=TOPICS); s.add_argument("--note-file",required=True,type=pathlib.Path); s.add_argument("--source",action="append",default=[])
    sub.add_parser("list")
    a=p.parse_args()
    try:
        root=root_for(a.root)
        if a.cmd=="load": print(json.dumps(load(root,a.topic),ensure_ascii=False))
        elif a.cmd=="list": print(json.dumps([t for t in TOPICS if (folder(root)/(t+".json")).exists()]))
        else:
            if a.note_file.stat().st_size>24000: raise ValueError("note too large")
            save(root,a.topic,a.note_file.read_text(encoding="utf-8"),a.source); print("Saved "+a.topic)
    except (OSError,ValueError,KeyError,TypeError,subprocess.SubprocessError) as e:
        p.exit(2,"PDK memory unavailable: "+str(e)+"\n")
if __name__=="__main__": main()
