# SoloGraph Idea Loom

SoloGraph Idea Loom is a solo hobby project that captures lightning-strike concepts, nudges the creator toward healthier launches, and keeps a running palette of project ideas in a lightweight CLI.

## What it does
- Maintains a simple datastore of idea prompts, notes, and follow-up actions.
- Helps the user categorize ideas by vibe (tooling, Web3, learning, research, bots, etc.).
- Ships with a scheduler to trace what the creator worked on and when, so the project history looks like a real solo effort.

## How it is built
1. Python powers the engine for portability and easy scripting.
2. JSON files, combined with minimal helpers, represent the project journal and inspiration queue.
3. A tiny CLI wraps the data helpers so the user can capture, review, and mark progress without leaving the terminal.

## Progress plan
1. Keep every change tiny, document it, and commit with realistic daily timestamps.
2. Add new helpers as the need for feature scope grows.
3. Generate short bursts of docs that read like a person reflecting on each milestone.

## Testing and iteration

The repository keeps a modest test suite under `tests/` that exercises serialization and persistence helpers; running `python -m pytest` should stay fast even on a nightly laptop. The CLI sits at `scripts/solograph`, and `data/sample_ideas.json` mirrors how the JSON log evolves as new sparks arrive.
