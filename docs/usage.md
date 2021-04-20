# SoloGraph Idea Loom Usage Notes

SoloGraph Idea Loom stays tiny so the creator can jot down sparks, refresh their list, and keep a log without interrupting the naked workflow.

## Recording a spark

Use the `add` subcommand whenever a small idea appears. The command captures the instant, area of the idea, and any follow-up actions.

```sh
python scripts/solograph add "Mini research planner" research -t research,bot -a "sketch data workflow" -a "outline slides"
```

## Reviewing sparks

The `list` subcommand reads the JSON journal and prints a short line per idea. Filter by area or status to see where the project energy is flowing.

```sh
python scripts/solograph list --area research
```

## Keeping the log realistic

- Keep every log entry verbose enough to read later, but not so long that it stops new sparks from being captured.
- Treat the `data/ideas.json` file as a personal diary: only append new entries, never rewrite the timeline.
- Revisit this doc whenever you add new helpers so the manual feel stays intact.
