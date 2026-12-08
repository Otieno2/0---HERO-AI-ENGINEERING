# 0 → HERO — Companion Code

This repository follows the folder layout specified in the *0 → HERO* manuscript. It contains:

- chapter-by-chapter code and configuration examples extracted from the manuscript;
- complete, runnable teaching implementations for Portfolio Projects 1–9;
- five additional practice projects and three deliberate debugging exercises;
- unit tests and synthetic sample data;
- an optional local Ollama adapter and optional model-training integrations;
- the Chapter 63 capstone starter and learning-management templates.

## Requirements

- Python 3.11 or newer (tested here with Python 3.13.5).
- Git for Project 8's local patch checks.
- Optional: Ollama and a downloaded local model for generated responses.
- Optional: Docker for the container exercises.
- Optional: PyTorch, Transformers and PEFT for Project 6 LoRA training.

The deterministic/demo paths are designed to run without API keys or internet access after Python and the repository have been prepared. Optional integrations are never silently required by the default tests.

## Quick start

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[test]"
python -m pytest -q  # runs root and all project unit tests
```

The root install provides shared helpers and test tooling. Project-specific optional dependencies are documented in each project folder. You can run any project directly from its own directory using the commands in that project's README.

## Repository map

```text
0-to-hero/
  shared/hero_common/                 Shared text, JSON and Ollama helpers
  part1_foundations/                  Chapters 1–18 and their extracted examples
  part2_machine_learning/             Chapters 19–31 and their extracted examples
  part3_llm_stack/                    Chapters 32–43 and their extracted examples
  part4_software/                     Chapters 44–53 and their extracted examples
  part5_portfolio/
    tier1_tools/                      Projects 1–4 (Chapters 54–57)
    tier2_systems/                    Projects 5–7 (Chapters 58–60)
    tier3_autonomous/                 Projects 8–9 (Chapters 61–62)
    additional_practice/              5 extra projects + separate debugging lab
  part6_learning_management/          Learning log, assessment and documentation templates
  capstone/                           Chapter 63 starter project
  exercises/answers/                  Answer-key navigation and learner templates
  tests/                              Repository-wide checks
```

Each chapter folder has an `examples/snippets/` directory. These are verbatim manuscript code blocks, not necessarily standalone programs; the chapter text explains which are fragments. The portfolio project folders contain the complete runnable implementations described below.

## Portfolio projects

| Manuscript chapter | Project | Default run mode | Optional integration |
|---|---|---|---|
| 54 | Document Q&A | local extractive RAG + FastAPI | Ollama; Chroma adapter |
| 55 | AI email assistant | parse `.eml` and produce a safe draft | Ollama; no email sending |
| 56 | Meeting summariser | parse VTT/transcript and extract evidence | Ollama can be added behind the interface |
| 57 | Resume analyser | redact data and organise quoted evidence | PDF extraction via `pypdf` |
| 58 | Domain-specific RAG | metadata-filtered local retrieval | Ollama; optional Chroma adapter |
| 59 | Fine-tuned model | validate/deduplicate/group-split JSONL | PyTorch + Transformers + PEFT |
| 60 | Tool-using agent | bounded calculator and local-note tools | planner can be replaced by a model |
| 61 | GitHub repository agent | bounded local repo inspection and reviewed patch | local Git only; no push or PR |
| 62 | Research agent | local source/page registry and quote verification | PDF parsing via `pypdf` |

## Additional practice and debugging

Five more projects extend the manuscript's nine portfolio projects: a CSV data-quality auditor, support-ticket triage assistant, RAG retrieval-evaluation lab, AI usage-cost monitor, and PII redaction auditor. See [`ADDITIONAL_PRACTICE_AND_DEBUGGING.md`](ADDITIONAL_PRACTICE_AND_DEBUGGING.md) and `part5_portfolio/additional_practice/` for run instructions. Three separate debugging exercises intentionally contain defects and failing acceptance tests; they are excluded from the normal root test suite.

## Publishing this repository

See [`PUSH_TO_GITHUB.md`](PUSH_TO_GITHUB.md) for the commands to initialise Git and push this folder to a new GitHub repository. The ZIP does not include a remote or credentials.

## Important safety and verification boundaries

1. Demo mode is deterministic and does not demonstrate language-model quality.
2. The default agents do not execute arbitrary shell commands, send email, push commits, open pull requests or make hiring decisions.
3. The resume project organises job-related evidence only. It does not score, rank or recommend candidates.
4. Project 8 requires a human to inspect a patch and enter the exact approval phrase before a local patch can be applied. It never pushes to GitHub.
5. Project 6 does not download a base model automatically. Training requires explicit user confirmation and model weights that the user is licensed to use.
6. PDF, Chroma, Ollama, Docker, GPU and remote-service integrations require separate environment-specific tests. Passing unit tests is not evidence that these integrations work.

## Reproducibility

See `VERIFICATION.md` for the test results from the environment used to assemble this ZIP, `DEPENDENCY_POLICY.md` for version policy, and `LICENSES_AND_DATA.md` for third-party and sample-data notes. The repository has not been assigned an open-source licence; the publisher must choose one after confirming ownership of all included material.
