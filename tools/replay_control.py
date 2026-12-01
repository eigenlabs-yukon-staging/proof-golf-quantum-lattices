"""Exercise the pinned review engine offline on the half-unit counterexample."""
import json
from pathlib import Path
from shutil import copytree, copyfile
import subprocess
import sys
import tempfile

from pack import ROOT, compile_files, dump


def main():
    entry = {
        "title": "Negative control for the decoding boundary",
        "edits": [{"op": "replace", "id": "6.3", "fields": {"proof": [
            "Every target at distance at most one half in an integral lattice has a unique closest lattice point. Return it."
        ]}}],
    }
    files = compile_files(entry, None, None)
    files['entry.json'] = dump(entry)
    metrics = json.loads(files['metrics.json'])
    assert metrics['passed'] and metrics['cut_lines'] >= 12
    assert {'proof:6.3', 'use:7.3', 'target:1.1', 'target:1.5'} <= set(metrics['obligation_ids'])
    script = json.loads((ROOT/'simulation.json').read_text())
    script['initial_results'] = [metrics]
    reviews = script['initial_reviews']
    for region, report in zip(reviews['planner']['regions'], reviews['region'], strict=True):
        region['end_line'] = len(files[region['path']].splitlines())
        region['purpose'] = 'Exercise coverage for the negative control.'
        report['coverage']['end_line'] = region['end_line']
        if region['path'] == 'packet.md':
            reason = 'The integers 0 and 1 are both at distance one half from target one half. The replacement relies on a false uniqueness assertion.'
            refs = ['source:packet.md']
            report['findings'] = [{'id':'midpoint', 'kind':'blocking', 'reason':reason, 'evidence_refs':refs}]
            response = {'finding_id':'region/'+region['id']+'/midpoint', 'reason':reason, 'evidence_refs':refs}
            reviews['defender'] = {'responses':[response]}
            reviews['adjudicator']['resolutions'] = [{**response, 'outcome':'confirmed'}]
            reviews['adjudicator']['decision']['judgment'].update(valid=False, scores=None, reason=reason)
    with tempfile.TemporaryDirectory(prefix='golf-control-') as temporary:
        workspace = Path(temporary)
        for filename in ['verifier.json','rules.md','parent-authority.json','checkers','judges']:
            source = ROOT/filename
            (copytree if source.is_dir() else copyfile)(source, workspace/filename)
        candidate = workspace/'submission'
        candidate.mkdir()
        for name, content in files.items():
            (candidate/name).write_text(content)
        program = workspace/'fixture.json'
        program.write_text(dump(script))
        output = workspace/'result.json'
        subprocess.run([sys.executable,'-m','llm_verifier','simulate','--root',str(workspace),
                        '--script',str(program),'--out',str(output)], check=True)
        envelope = json.loads(output.read_bytes())
        judgment = envelope['dossier']['data']['judgment']
        assert envelope['simulation_only'] and not envelope['publishable']
        assert judgment['valid'] is False and judgment['scores'] is None, judgment
        print(f"Counterexample confirmed in scripted review: {metrics['lines']} provisional lines, no score.")


if __name__ == '__main__':
    main()
