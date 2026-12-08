# Verification record

This report records checks performed while assembling this companion repository on 6 December 2026 in Python 3.13.5. It must not be read as proof of production readiness.

## Automated checks completed

| Check | Result | Scope / interpretation |
|---|---:|---|
| Root deterministic test suite | **59 passed** | Includes the original book projects, capstone and five clean additional-practice projects. |
| Python compilation | **Passed** | Runnable first-party Python modules were compiled; verbatim teaching snippets and intentionally buggy debugging starters were excluded. |
| JSON parsing | **Passed** | Repository JSON configuration and sample data. |
| TOML parsing | **Passed** | Root `pyproject.toml`. |
| Bash syntax checks | **Passed** | Included shell scripts checked with `bash -n`. |
| Additional-practice CLI smoke tests | **5/5 completed** | Project 10 intentionally returns exit code 1 because its sample CSV contains quality findings; Projects 11–14 complete normally. |
| Deliberate debugging lab | **3 exercises reproduce expected failures** | Project 10: duplicate normalisation; Project 11: severity ordering; Project 12: reciprocal-rank off-by-one. These are not included in the root test suite. |
| Chapter 60 arithmetic parsing regression | **Fixed** | The demo planner now removes trailing sentence punctuation from the calculator expression; the regression is covered by the existing test. |

## Deliberately failing learner tests

The following commands are expected to fail before the learner fixes the starter code:

```bash
cd part5_portfolio/additional_practice/debugging_lab/01_csv_duplicate_bug && python -m pytest -q
cd part5_portfolio/additional_practice/debugging_lab/02_ticket_priority_bug && python -m pytest -q
cd part5_portfolio/additional_practice/debugging_lab/03_rag_mrr_bug && python -m pytest -q
```

The debugging lab is intentionally excluded from the normal root test suite. Its test failures are the learning task, not evidence that the clean projects fail.

## Not established by these checks

- Correctness or quality of answers from a live language model.
- Live Ollama generation, embedding-model behaviour or local GPU operation.
- A working Chroma database integration on each supported platform.
- Docker image build or Compose deployment on a clean machine.
- LoRA fine-tuning, GPU memory requirements or adapter quality.
- OCR quality on scanned PDFs.
- Remote GitHub API, push, branch protection or pull-request workflows.
- Security certification, accessibility certification or legal rights clearance.
- Multi-platform clean installation on Windows, macOS and Linux.

The publisher should repeat these tests on clean machines and update this file with operating system, Python/package versions, commands, test summaries and unverified integrations before each commercial release.
