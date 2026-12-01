"""Build or reproduce the local contestant submission. Uses only Python's standard library."""
import argparse
import json
import sys
from pathlib import Path
from uuid import UUID

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"checkers"))
from lattice_gate import canonical, digest, encode, parse, run

def dump(obj):
    return json.dumps(obj,ensure_ascii=False,indent=2,sort_keys=True)+"\n"

def compile_files(entry,parent,parent_id):
    inputs=encode({"parent":parent,"entry":entry})
    detail={}
    gate=run(inputs,ROOT,detail)
    if not gate["passed"]:
        raise ValueError("; ".join(gate["errors"]))
    manifest={"version":1,"title":entry["title"],"experiments":[],"checks":[{"check":"lattice_gate","inputs":inputs}],
              "claims":["The supplied manuscript establishes both protected targets under rules.md.\nLATTICE-STATE {} DEPTH {} LINES {}".format(gate['state_sha256'],gate['depth'],gate['lines'])]}
    if parent is not None:
        if not parent_id:
            raise ValueError("a nonbaseline parent requires its accepted Yukon submission UUID")
        manifest["prior_results"]=[{"submission_id":str(UUID(parent_id))}]
    return {"submission.json":dump(manifest),"metrics.json":dump(gate),"packet.md":detail["packet"],"state.json":dump(detail["state"])}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entry",type=Path,default=ROOT/"submission/entry.json")
    parser.add_argument("--out",type=Path,default=ROOT/"submission")
    parser.add_argument("--parent",type=Path,help="state.json of the accepted parent")
    parser.add_argument("--parent-id",help="Yukon submission UUID of the accepted parent")
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    if args.check:
        # Reproduce from exactly the evidence submitted, then bind the editable entry too.
        from lattice_gate import decode
        manifest=parse((args.out/"submission.json").read_bytes())
        payload=decode(manifest["checks"][0]["inputs"])
        if parse((args.out/"entry.json").read_bytes())!=payload["entry"]:
            raise ValueError("entry.json differs from packed entry")
        parent=payload["parent"]
        prior=manifest.get("prior_results",[])
        parent_id=prior[0]["submission_id"] if prior else None
        files=compile_files(payload["entry"],parent,parent_id)
        for name,text in files.items():
            if (args.out/name).read_bytes()!=text.encode():
                raise ValueError(name+" differs from the reconstructed result")
        print("MATCH · manifest, entry, state, metrics and packet reproduce.")
        return
    if bool(args.parent)!=bool(args.parent_id):
        raise ValueError("--parent and --parent-id must be used together")
    parent=parse(args.parent.read_bytes()) if args.parent else None
    if parent is not None and parent.get("depth")==0:
        raise ValueError("omit parent flags to build directly on the reference")
    entry=parse(args.entry.read_bytes())
    files=compile_files(entry,parent,args.parent_id)
    args.out.mkdir(parents=True,exist_ok=True)
    files["entry.json"]=dump(entry)
    for name,text in files.items():
        # Write only complete, structurally passing entries.
        target=args.out/name
        temp=target.with_suffix(target.suffix+".tmp")
        temp.write_text(text,encoding="utf-8")
        temp.replace(target)
    result=parse(files["metrics.json"])
    print(f"{result['lines']} standard lines · cut {result['cut_lines']} · {len(result['obligation_ids'])} review obligations")
    print("Structural checks passed. Mathematical acceptance requires independent review.")

if __name__=="__main__":
    try:
        main()
    except (OSError,ValueError,KeyError,IndexError,TypeError) as exc:
        sys.exit("Entry did not pack: "+str(exc))
