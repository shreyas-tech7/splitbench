"""Standard files from the December 2026 cleanup, and the eval cases they point to."""

import json

import pytest

from splitbench import oracle
from splitbench import tasks as T
from splitbench.budget import Budget, BudgetExhausted
from splitbench.tools import Corpus

ROOT = T.ROOT
STANDARD = [
    "AGENTS.md",
    "CLAUDE.md",
    "README.md",
    "RUNBOOK.md",
    "SCOPE.md",
    ".env.example",
    ".gitignore",
    ".gitattributes",
    "evals/cases.jsonl",
]
CASES = [json.loads(ln) for ln in (ROOT / "evals/cases.jsonl").read_text().splitlines() if ln.strip()]


def test_standard_files_exist():
    assert [f for f in STANDARD if not (ROOT / f).is_file()] == []


def test_claude_md_imports_agents_md():
    assert "@AGENTS.md" in (ROOT / "CLAUDE.md").read_text().splitlines()


def test_eval_cases_are_well_formed():
    assert 5 <= len(CASES) <= 10
    assert len({c["id"] for c in CASES}) == len(CASES)


def test_task_cases_use_dev_tasks_and_the_oracle_agrees():
    docs, tasks = T.load()
    by_id = {t["id"]: t for t in tasks}
    corpus = Corpus(docs)
    for c in (c for c in CASES if c["kind"] == "task"):
        task = by_id[c["input"]["task_id"]]
        assert task["split"] == "dev", "eval cases must not use held-out tasks"
        assert task["question"] == c["input"]["question"]
        assert task["answer"] == c["expected"]["answer"]
        assert oracle.solve(task, corpus)[0] == c["expected"]["answer"]


@pytest.mark.parametrize("case", [c for c in CASES if c["kind"] == "budget"], ids=lambda c: c["id"])
def test_budget_cases(case):
    i, want = case["input"], case["expected"]
    b = Budget(i["max_tokens"], i["max_tool_calls"])
    if "raises" in want:
        with pytest.raises(BudgetExhausted):
            b.reserve(i["reserve_input"], i["want_output"])
    else:
        assert b.reserve(i["reserve_input"], i["want_output"]) == want["granted"]
