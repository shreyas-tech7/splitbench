# Scope

splitbench runs model agents (one agent or several) on fixed question tasks.
This file says what those agents may do, what they must never do, and which steps need a human.

## What the agents may do

- Call two read-only tools on the frozen corpus: `search` (BM25) and `read_doc`.
- Hand notes to each other inside one run, as the architecture says.
- Spend tokens and tool calls only up to the shared budget. The budget enforcer stops any call that would pass a cap.
- In record mode, send the task prompt to one free model endpoint over https (Groq or OpenRouter) with the key from an env var, and cache the reply under `results/cache/`.

## What they must never do

- Write to `data/`, change the answer key or see held-out answers.
- Reach any network host other than the chosen provider. Tests block every non-local connection.
- Print, log or save a provider key.
- Take any action outside the run: no sending, posting, paying or deleting. The only output is an answer string and a transcript.

## Steps that need a human yes

- Running record mode at all. It needs a key that the owner adds.
- Committing new result files, because they change the published numbers.
- Changing the budgets, the task split or the frozen data.
