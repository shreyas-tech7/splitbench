# Runbook

splitbench is a command-line benchmark. There is no server and no database.

## Start

```bash
./init.sh
source .venv/bin/activate
splitbench check-frozen
splitbench oracle
splitbench run          # held-out study with the scripted model
splitbench report       # rewrite the generated README blocks
```

## Stop

Press Ctrl+C. The runner appends each finished run to a JSONL file, so the next `splitbench run` resumes where it stopped. A line cut by a hard stop is skipped and that run is done again.

## Deploy

There is nothing to deploy. People install it from the repo with `./init.sh` or `pip install -e .`.

## Roll back

- A merged change on `main`: revert the merge commit with `git revert -m 1 <merge sha>` and open a PR.
- A bad study run: delete the new runs file under `results/` on your machine and run again. Never edit `data/`.

## Check health

- `./init.sh` must end with `init.sh: all checks passed`.
- `.venv/bin/splitbench readme --check` must pass.
- `.venv/bin/splitbench check-frozen` must confirm the corpus and tasks match `data/FROZEN.sha256`.
- `.venv/bin/splitbench probe` checks that the record-mode hosts answer. It needs network.

## Rotate a key (owner steps)

Only record mode uses a key: `GROQ_API_KEY` or `OPENROUTER_API_KEY`.

1. Create a new key in the provider console (free tier).
2. Put it in your shell or a git ignored `.env`. Never commit it.
3. Delete the old key in the provider console.
4. Run `splitbench probe` to confirm the host answers with the new key.

## Common errors

| Error | What it means | Fix |
| --- | --- | --- |
| `no recording for request ...` | Replay mode found no saved answer. | Run record mode once with a key (manual). |
| `base_url must be https ...` | A provider URL is not https. | Use the https URL. Plain http works only on localhost in tests. |
| `provider answered with no choices` | The provider sent an empty reply. | Retry later. Nothing was cached. |
| `check-frozen` fails | `data/` changed. | Restore `data/` from `main`. Never regenerate it to make code pass. |
| `readme --check` fails in CI | README blocks do not match the result files. | Run `.venv/bin/splitbench report` and commit the result. |
