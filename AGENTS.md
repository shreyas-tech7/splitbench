# AGENTS.md

Every agent (Claude Code, Cowork, Codex, Hermes) reads this file before it does anything.
Confirm with this first line in your reply: "Read AGENTS.md (version <date>)."

AGENT-RULES START (version 2026-11-30)
These are stand-in rules. The agents-kit installer replaces everything between the
START and END lines with the current shared rules. Do not edit this block by hand.

1. Do not ask questions. If something is not clear, write your assumption and continue.
2. Do not stop until you have a deliverable result.
3. Use free tools and free tiers only. Do not spend money.
4. Skip any step that needs a key, a sign-in or a payment. List it under "Manual steps".
5. Never commit secrets. Keys go in .env (git ignored). List every key in .env.example.
6. Ask before you delete files, rewrite history or change anything you cannot undo.
7. Write the least code that works. Test each step before the next step.
8. Record each real choice (stack, service, data model) in DECISIONS.md.
9. Keep README.md and PROJECT_CONTEXT.md true when setup or commands change.
10. End with a plain recap: what works, what is left, Manual steps.
AGENT-RULES END

## Project notes

Put rules that are only for this project below this line. The installer keeps them.

- Read PROJECT_CONTEXT.md next, then PROGRESS.md, feature_list.json and DECISIONS.md.
- Run `./init.sh` before and after any change. It makes `.venv`, installs, lints, checks links and runs every test offline.
- Never type numbers into README.md. Run `.venv/bin/splitbench report` to write the generated blocks from `results/`.
- Never change `data/` or the answer key to make code pass. Never tune on held-out tasks.
- Tests run offline. `tests/conftest.py` blocks every non-local connection. Record mode needs a provider key and is a manual step.

### Commands

| Job | Command |
| --- | --- |
| Install, lint, test | `./init.sh` |
| Lint only | `.venv/bin/ruff check src tests scripts && .venv/bin/ruff format --check src tests scripts` |
| Tests only | `.venv/bin/python -m pytest` |
| Build a wheel | `uv build` (or `python -m build`) |
| Generated files check | `.venv/bin/splitbench readme --check` |
| Frozen data check | `.venv/bin/splitbench check-frozen` |
| Oracle run | `.venv/bin/splitbench oracle` |
| Study with the scripted model | `.venv/bin/splitbench run` |

### Folder map

- `src/splitbench/`: the package (corpus, facts, tasks, procedures, tools, oracle, budget, models, agents, metrics, runner, report, cli).
- `tests/`: pytest suite. Runs offline.
- `data/`: frozen corpus, tasks and their digest. Do not edit.
- `results/`: run files, summaries and transcripts. README numbers come only from here.
- `scripts/`: link checker and page makers.
- `docs/`: report, results page, study kit, hand-off. `docs/build/` holds the original build prompt.
- `evals/cases.jsonl`: oracle and budget cases, checked by `tests/test_standard_files.py`.
