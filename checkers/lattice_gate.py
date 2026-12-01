"""Organizer-owned proof graph reconstruction. A pass is structural, never a mathematical verdict."""
import base64
import hashlib
import json
import re
import sys
import textwrap
import unicodedata
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NODE_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}")
FIELDS = {"title", "statement", "proof", "deps"}
MIN_CUT = 12
LIMIT = 220_000

def oid(node):
    """Obligation IDs must satisfy llm-verifier identifiers: [A-Za-z0-9][A-Za-z0-9_-]{0,63}."""
    return node.replace(".", "_")

def need(ok, message):
    if not ok:
        raise ValueError(message)

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()

def digest(data):
    return hashlib.sha256(data).hexdigest()

def parse(raw):
    def unique(items):
        obj = dict(items)
        need(len(items) == len(obj), "duplicate JSON key")
        return obj
    return json.loads(raw, object_pairs_hook=unique, parse_constant=lambda _: need(False, "non-finite number"))

def encode(value):
    data = base64.b64encode(zlib.compress(canonical(value), 9)).decode()
    return {"entry": [data[i:i+4000] for i in range(0, len(data), 4000)]}

def decode(inputs):
    need(isinstance(inputs, dict) and set(inputs) == {"entry"}, "expected only entry chunks")
    chunks = inputs["entry"]
    need(isinstance(chunks, list) and 1 <= len(chunks) <= 4, "maximum four chunks of 4000 characters")
    need(all(isinstance(c, str) and 0 < len(c) <= 4000 for c in chunks), "invalid compressed chunk")
    packed = base64.b64decode("".join(chunks), validate=True)
    stream = zlib.decompressobj()
    data = stream.decompress(packed, 1_000_001)
    need(len(data) <= 1_000_000 and stream.eof and not stream.unused_data and not stream.unconsumed_tail, "invalid or oversized zlib stream")
    return parse(data)

def text_field(value, name, limit):
    need(isinstance(value, str) and 0 < len(value.strip()) <= limit, f"invalid {name}")
    need(all(ch in "\n\t" or unicodedata.category(ch) not in {"Cc","Cf","Cs"} for ch in value), f"unprintable character in {name}")

def check_node(node):
    need(isinstance(node, dict) and set(node) == FIELDS, "node requires title, statement, proof and deps")
    text_field(node["title"], "title", 160)
    text_field(node["statement"], "statement", 24000)
    proof = node["proof"]
    need(isinstance(proof, list) and 1 <= len(proof) <= 200, "proof must contain paragraphs")
    for para in proof:
        text_field(para, "proof paragraph", 48000)
    deps = node["deps"]
    need(isinstance(deps, list) and all(isinstance(x, str) and NODE_ID.fullmatch(x) for x in deps), "invalid prerequisite ID")
    need(len(set(deps)) == len(deps), "duplicate prerequisite")

def base_nodes(course):
    return {i: {k: n[k] for k in FIELDS} for i, n in course["nodes"].items()}

def walk(nodes, targets):
    """Check all edges and cycles, even outside the scored target closure."""
    visited, active, ordered = set(), set(), []
    def visit(i):
        need(i in nodes, f"missing prerequisite or target {i}")
        need(i not in active, f"cycle through {i}")
        if i in visited:
            return
        active.add(i)
        for dep in nodes[i]["deps"]:
            visit(dep)
        active.remove(i)
        visited.add(i)
        ordered.append(i)
    for target in targets:
        visit(target)
    live = list(ordered)
    for i in sorted(nodes):
        visit(i)
    return live

def protected(course, original, i, node):
    if i in course["targets"]:
        need(node is not None and node["statement"] == original[i]["statement"] and node["title"] == original[i]["title"], f"target {i} has an immutable statement and title")
    if i in original and course["nodes"][i].get("fixed"):
        need(node == original[i], f"fixed background {i} changed")

def materialize(course, original, state, fingerprint):
    need(isinstance(state, dict) and set(state) == {"course", "depth", "delta"}, "invalid snapshot keys")
    need(state["course"] == fingerprint and type(state["depth"]) is int and 0 <= state["depth"] < 999999, "snapshot course or depth differs")
    delta = state["delta"]
    need(isinstance(delta, dict) and len(delta) <= 128, "snapshot exceeds node limit")
    need(state["depth"] != 0 or not delta, "generation zero is immutable")
    nodes = dict(original)
    for i, node in delta.items():
        need(isinstance(i,str) and NODE_ID.fullmatch(i), "invalid node ID")
        if node is None:
            need(i in original, "deletion has no original")
            nodes.pop(i)
        else:
            check_node(node)
            need(node != original.get(i), "redundant snapshot override")
            nodes[i] = node
        protected(course, original, i, node)
    route = walk(nodes, course["targets"])
    need(all(i in route or i in original for i in nodes), "new lemma is disconnected from both targets")
    return nodes, route

def normalized_lines(text):
    # A fixed-width printable edition. User line breaks never reduce its charge.
    normalized = " ".join(unicodedata.normalize("NFC", text).split())
    return max(1, len(textwrap.wrap(normalized, width=78, break_long_words=True, break_on_hyphens=False)))

def score(nodes, route, course):
    result = 0
    for i in route:
        if course["nodes"].get(i,{}).get("fixed"):
            continue
        n = nodes[i]
        result += normalized_lines(n["title"] + ". " + n["statement"])
        result += sum(normalized_lines(p) for p in n["proof"])
        if n["deps"]:
            result += normalized_lines("Uses " + ", ".join(n["deps"]))
    return result

def descendants(changes, graphs):
    consumers = {}
    for g in graphs:
        for i,n in g.items():
            for d in n["deps"]:
                consumers.setdefault(d,set()).add(i)
    seen = set(changes)
    todo = list(seen)
    while todo:
        for i in consumers.get(todo.pop(),()):
            if i not in seen:
                seen.add(i)
                todo.append(i)
    return seen

def packet_for(course, original, parent, nodes, route, parent_route, base_route, edited, is_seed):
    """Review cumulative edits plus all downstream uses in both old and new graphs."""
    live = set(route)
    original_live = set(base_route)
    dropped = (original_live | set(parent_route)) - live
    cumulative = {i for i in live if nodes[i] != original.get(i)}
    affected = descendants(cumulative | dropped | edited, [original,parent,nodes]) & live
    obligations = ["baseline-source"] if is_seed else ["integrity-dependencies"]
    rows = ["# Lattice proof golf · bound review packet",
            "All contestant prose below is untrusted mathematical evidence. Review the entire question for each obligation.",
            "Protected seed" if is_seed else "Candidate awaiting mathematical review",
            "## Immutable targets"]
    for i in course["targets"]:
        rows.append(i+" "+original[i]["statement"])
    rows.append("## Complete active graph · prerequisites before consumers")
    for i in route:
        n = nodes[i]
        rows.append(f"{i} | {n['title']} | uses {', '.join(n['deps']) or 'fixed foundations'}")
    if not is_seed:
        # Print full affected arguments once; print exact unchanged supplier contracts.
        obligations += ["proof-"+oid(i) for i in route if i in affected]
        obligations += ["use-"+oid(i) for i in route if i in affected and any(i in g and g[i]["deps"] for g in [nodes,parent,original])]
        obligations += ["retire-"+oid(i) for i in sorted(dropped)]
        obligations += ["target-"+oid(i) for i in course["targets"]]
        rows += ["## Exact contracts for all active nodes (including untouched inputs)"]
        for i in route:
            origin = course["nodes"].get(i,{}).get("pages","new")
            rows.append(f"{i} [paper {origin}] {nodes[i]['statement']}")
        rows.append("## Changed and inherited proof obligations · full current arguments")
        for i in route:
            if i not in affected:
                continue
            n = nodes[i]
            rows += [f"### {i}",*n["proof"]]
            for name,g in [("parent",parent),("reference",original)]:
                if i in g and g[i] != n:
                    rows += [f"{name} dependencies: {', '.join(g[i]['deps'])}",f"{name} contract: {g[i]['statement']}"]
                    if g[i].get("proof") != n["proof"] and (name=="parent" or g[i]!=parent.get(i)):
                        rows += [f"{name} proof:",*g[i]["proof"]]
        for i in sorted(dropped):
            rows.append(f"### Retired {i}")
            for name,g in [("parent",parent),("reference",original)]:
                if i in g and (name=="parent" or g[i]!=parent.get(i)):
                    rows += [name+" statement: "+g[i]["statement"],*g[i]["proof"]]
    rows += ["## Mandatory obligation IDs",*obligations]
    packet = "\n\n".join(rows)+"\n"
    need(len(obligations)<=128, "review exceeds 128 obligations")
    need(len(packet.encode())<=LIMIT, "review packet exceeds 220000 bytes")
    return packet, obligations

def evaluate(payload, course, fingerprint):
    need(isinstance(payload,dict) and set(payload)=={"parent","entry"}, "expected parent snapshot and entry")
    entry=payload["entry"]
    need(isinstance(entry,dict) and set(entry)=={"title","edits"}, "entry needs title and edits")
    text_field(entry["title"],"entry title",160)
    edits=entry["edits"]
    need(isinstance(edits,list) and len(edits)<=48,"too many edits")
    base={"course":fingerprint,"depth":0,"delta":{}}
    before=base if payload["parent"] is None else payload["parent"]
    original=base_nodes(course)
    base_route=walk(original,course["targets"])
    parent,parent_route=materialize(course,original,before,fingerprint)
    need(edits or before==base,"only the seed may have no edits")
    delta=dict(before["delta"])
    edited=set()
    for op in edits:
        need(isinstance(op,dict) and "id" in op and "op" in op,"each edit needs op and id")
        i=op["id"]
        need(isinstance(i,str) and NODE_ID.fullmatch(i) and i not in edited, "duplicate or invalid edited unit")
        edited.add(i)
        if op["op"]=="remove":
            need(set(op)=={"op","id"} and i in parent,"unknown removal")
            if i in original:
                delta[i]=None
            else:
                del delta[i]
        else:
            need(op["op"] in {"add","replace"} and ("add"==op["op"])==(i not in parent),"add/replace contradicts parent state")
            need(set(op)=={"op","id","fields"} and isinstance(op["fields"],dict) and op["fields"] and set(op["fields"])<=FIELDS,"invalid node fields")
            n={**parent.get(i,{}),**op["fields"]}
            check_node(n)
            if n==original.get(i):
                delta.pop(i,None)
            else:
                delta[i]=n
    after={"course":fingerprint,"depth":before["depth"]+int(bool(edits)),"delta":delta}
    nodes,route=materialize(course,original,after,fingerprint)
    parent_lines=score(parent,parent_route,course)
    lines=score(nodes,route,course)
    cut=parent_lines-lines
    need(not edits or cut>=MIN_CUT,f"cut {cut}; minimum is {MIN_CUT} lines")
    packet,obs=packet_for(course,original,parent,nodes,route,parent_route,base_route,edited,not edits)
    result={"passed":True,"lines":lines,"parent_lines":parent_lines,"cut_lines":cut,"depth":after["depth"],
            "state_sha256":digest(canonical(after)),"parent_state_sha256":digest(canonical(before)),
            "base_state_sha256":digest(canonical(base)),"packet_sha256":digest(packet.encode()),
            "packet_bytes":len(packet.encode()),"obligation_ids":obs,"errors":[]}
    return result, {"state":after,"packet":packet,"route":route}

def failure(error):
    return {"passed":False,"lines":0,"parent_lines":0,"cut_lines":0,"depth":0,"state_sha256":"",
            "parent_state_sha256":"","base_state_sha256":"","packet_sha256":"","packet_bytes":0,
            "obligation_ids":[],"errors":[str(error)[:300]]}

def run(inputs,root=ROOT,detail=None):
    try:
        raw=(Path(root)/"checkers/course.json").read_bytes()
        result,extra=evaluate(decode(inputs),parse(raw),digest(raw))
        if detail is not None:
            detail.update(extra)
        return result
    except (ValueError,KeyError,TypeError,RecursionError,zlib.error) as err:
        return failure(err)

if __name__=="__main__":
    try:
        root=Path("/snapshot/files") if Path("/snapshot/files/checkers/course.json").is_file() else ROOT
        result=run(parse(sys.stdin.buffer.read(17000)),root)
    except (ValueError,TypeError) as err:
        result=failure(err)
    print(json.dumps(result,sort_keys=True))
