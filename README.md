# Quantum lattice proof golf

A runnable, source-pinned Yukon challenge for shortening two written mathematical proofs in Anthropic's 2026 lattice paper. The entries are judged by an LLM review DAG. The included seed is the reference manuscript. No hosted leaderboard is represented by this download.

## Run the reference and pack an entry

Python 3.11+ is sufficient for the scorer and offline tests. From the directory containing this README:

    python3 tools/pack.py
    python3 tools/pack.py --check
    python3 -m unittest discover -s tests -v

Open site/index.html to explore the course. Read rules.md and consult source/paper.pdf for authoritative formulae. checkers/course.json records the statement, proof, page locator and prerequisites of each protected-source block. submission/metrics.json gives the exact protected seed score. Each release's course hash travels with every state.

Edit submission/entry.json. A replace operation has the form {"op":"replace","id":"7.5","fields":{"proof":["First complete paragraph.","Second complete paragraph."]}}. Those sentences illustrate the file format; entrants supply their actual mathematics. Then run the two pack commands again. The tool writes the complete state.json, bound packet.md, submission.json and metrics.json. To work in a separate output folder, use --entry PATH --out DIR. To build on an accepted nonbaseline entry:

    python3 tools/pack.py --parent path/to/state.json --parent-id YUKON_SUBMISSION_UUID
    python3 tools/pack.py --check

An empty edits array is reserved for the protected seed. The example directory distinguishes regression inputs from competition entries. A successful checker run produces a provisional score only.

## Run the mathematical verifier

verifier.json configures the Yukon llm-verifier engine, the protected structural checker and decomposed review. The GitHub Actions workflows pin the engine by commit. judges/ contains independent reviewer guidance for proof validity, counterexamples and downstream logical closure. The authenticated hosting layer enforces accepted-parent binding; the standalone audit evaluates mathematics.

An organizer can run a separate three-call model audit with an authorized OpenAI Chat Completions model and OPENAI_API_KEY in the environment. Use the organizer-recomputed metrics and packet. This command makes network calls and uses the organizer's model account:

    python3 tools/review_dag.py --gate submission/metrics.json --packet submission/packet.md --model MODEL_ID

The local runner checks the hashes and requires a reasoned verdict for every obligation from every role. Provider errors or missing coverage return review_required. Its accepted outcome describes a model judgment, never a formal proof certificate.

## Hosting and reproduction

benchmark.json exposes one minimized integer objective, lines. checker-tests.json supplies hosted structural fixtures. Before accepting nonbaseline parent citations on a hosted track, bind the organizer-owned parent-authority.json to that challenge and benchmark's actual IDs. The empty initial lists deliberately allow the seed and direct children alone. The participant edit scope is submission/. Keep all verifier inputs and policies outside it.

Use the Yukon CLI to check packaging offline:

    yukon challenge doctor --root-dir .

The pinned upstream engine can replay the bundled seed fixture without a provider call:

    llm-verifier check --root .
    llm-verifier preflight --root .
    llm-verifier simulate --root . --script simulation.json --out /tmp/lattice-golf-simulation.json
    python3 tools/replay_control.py

The expected seed envelope has `simulation_only: true`, `publishable: false` and `dossier.data.judgment.scores: [632]`. The negative control submits a 597-line candidate whose midpoint uniqueness claim is false. Its scripted regional objection is confirmed, and the engine withholds its score. Both replays exercise review routing, evidence coverage and score projection with scripted reports. A hosted mathematical verdict requires credentials and a Yukon track.

## Sources

The protected paper and accompanying excerpts are Apache-2.0 licensed. See source/LICENSE and source/NOTICE. The original PDF is from anthropics/formal-math at 487d55985d80f85f6b749248c513ec43eae38336. This package selects a course and fixes its scoring convention. Kakeya's upstream rules at eigenlabs-yukon-staging/proof-golf-kakeya, revision 1f81fdb4b5ccc5b2a87e4257a31ee7f3b678e8c4, informed the parent, proof-edit and normalized-length mechanics. The downstream-closure audit responds to its documented inherited and freshly reintroduced false-containment cases.
