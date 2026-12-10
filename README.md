# HackerRank Orchestrate · December 2026

## Are the Campaigns Working?

Build an agent that recommends which ads to fund, where to run them, and how to split the remaining budget. Evaluate whether its recommendations follow from the evidence and respect the client's limits.

| Start here | Use it for |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Coding-agent instructions and the first checks to run |
| [Problem statement](problem_statement.md) | The challenge and what to build |
| [SPEC.md](SPEC.md) | Where to find the inputs, decision rules, and output contract |
| [RULES.md](RULES.md) | Fair play, AI assistance, and how scoring works |
| [Worked example](examples/README.md) | One allocation record with comparison evidence and an evaluator verdict |
| [SUBMISSION.md](SUBMISSION.md) | The transcript, local artifacts, and upload steps |

## 1. Open the repository

```bash
git clone https://github.com/interviewstreet/hackerrank-orchestrate-december26.git
cd hackerrank-orchestrate-december26
```

If you already have the repository, open that checkout. Start your coding assistant at the root so it can read [AGENTS.md](AGENTS.md) or [CLAUDE.md](CLAUDE.md). Start the [development transcript](SUBMISSION.md#development-transcript) with your first AI-assisted development turn.

## 2. Get oriented before kickoff

Read a [campaign brief](dataset/campaign_briefs/) and open the [worked CSV](examples/output.csv). See how the example uses the primary metric and secondary limit to make an allocation.

If you plan to start with Python, run:

```bash
python3 code/main.py
```

On Windows, use `py code/main.py` if you use the Python launcher. Before kickoff, the starter exits with a list of missing dataset paths. Once those paths are present, it prompts you to connect your implementation.

## 3. Build one campaign run

Once you have the kickoff pack, start with one request from `dataset/marketing_request.csv`. Use the [specification](SPEC.md) to connect the brief, booked creative variants, and performance evidence. Compare eligible ads or propose a test when it would help. Check both client metrics and stay within the request's budget.

Generate one allocation record and record the evaluator's verdict, reason, and relevant steps in `evaluation.md`. The Python files under [`code/`](code/) are starting points. You can use any language you can document and reproduce.

## 4. Run the full pack and submit

Generate `output.csv` at the repository root using the [submission header](dataset/output.csv). Include one record per scored request. Follow the [submission guide](SUBMISSION.md) to package the solution, evaluation report, and transcript.
