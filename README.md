# Paper Writer Agent

Paper Writer Agent is an open-source project for building trainable agents that generate or rewrite paper **Abstract** and **Introduction** sections from a user's own paper content.

The goal is not to provide generic sentence templates. The system should learn writing patterns from top conferences and journals, understand the user's actual paper context, and produce claim-grounded, venue-aware Abstract and Introduction sections.

## Project Goal

Given a full paper draft in LaTeX or PDF, the system should:

- extract the real paper context: title, problem setting, method, contributions, experiments, results, and existing Abstract/Introduction drafts;
- generate Abstract only, Introduction only, or both together;
- preserve LaTeX output format by default;
- learn reusable writing patterns from local top-conference/top-journal paper libraries;
- support venue-specific agents such as `aaai`, `tie`, and `iotj`;
- prepare high-quality SFT, LoRA/QLoRA, and DPO datasets over time.

## Development Roadmap

### Phase 1: CLI Agent System

- CLI-first workflow.
- Input: `.tex`, LaTeX project directory, or `.pdf`.
- Default output language: English.
- Default model backend: OpenAI API.
- Reserved adapters: Ollama and vLLM.
- Outputs: Abstract, Introduction, or both in LaTeX format.

### Phase 2: Local Paper Library Learning

- Import local PDF or LaTeX papers.
- Extract Abstract and Introduction.
- Analyze venue-specific writing patterns.
- Store reusable rhetorical and structural patterns.

### Phase 3: Venue-Specific Agents

Each specialized agent should combine:

- a venue profile, such as `aaai.yaml`, `tie.yaml`, or `iotj.yaml`;
- a local pattern library built from papers from that venue;
- an optional trained LoRA/QLoRA adapter.

Conceptually:

```text
AAAI Agent = base LLM + AAAI venue profile + AAAI pattern library + optional AAAI LoRA
TIE Agent  = base LLM + TIE venue profile  + TIE pattern library  + optional TIE LoRA
IoT Agent  = base LLM + IoT-J venue profile + IoT-J pattern library + optional IoT-J LoRA
```

### Phase 4: Training Data

The system should save structured traces:

- paper context;
- retrieved writing patterns;
- planner decisions;
- generated drafts;
- critic reports;
- human revisions;
- final accepted versions.

These traces can become:

- SFT instruction-output data;
- preference pairs for DPO;
- venue-specific LoRA/QLoRA training data.

## Current CLI Shape

Generate both sections:

```bash
paper-writer generate --input path/to/paper.tex --mode both --venue aaai --output outputs/demo
```

Generate only an Abstract:

```bash
paper-writer generate --input path/to/latex_project --mode abstract --venue tie
```

Generate from PDF:

```bash
paper-writer generate --input path/to/paper.pdf --mode introduction --venue iotj
```

Use dry-run mode to inspect parsed context without calling a model:

```bash
paper-writer generate --input path/to/paper.tex --mode both --dry-run
```

## Model Backends

Default:

```text
OpenAI API
```

Reserved interfaces:

```text
Ollama
vLLM
```

For OpenAI, set:

```bash
OPENAI_API_KEY=...
```

## Development Environment

Create the default runtime environment:

```bash
conda env create -f environment.yml
```

Create the development environment with testing, PDF, OpenAI, and Web/API dependencies:

```bash
conda env create -f environment-dev.yml
conda activate paper-writer-agent-dev
```

## Input Strategy

Preferred input order:

1. Full LaTeX project directory.
2. Single `.tex` file.
3. Local `.pdf`.

Full LaTeX projects are preferred because they preserve section structure, equations, citations, and contribution statements better than PDF extraction.

## License

MIT
