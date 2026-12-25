# Living Dragon

Project scaffold for a dragon-shaped planter with modular scale sockets and experimental inserts.

**Status:** Concept and planning. No validated CAD, printable parts, printer profiles, material specifications, or experimental results are included yet.

## Project layout

- `docs/`: concept, architecture, materials, safety, and concept imagery.
- `cad/`: editable dragon, scale socket, insert, and planter designs.
- `stl/`: prototype and production mesh exports.
- `3mf/`: printer-specific project files for the requested Bambu P2S and H2C folders; compatibility remains unverified.
- `experiments/`: seed retention, water exposure, insert geometry, and glow-versus-growth trials.
- `profiles/`: working material notes.
- `build-log/`: dated decisions, builds, and results.

## Working with Claude and Codex

The local checkout lives at `/Volumes/External/Printing/living-dragon`, also reachable as `~/Printing/living-dragon` through a symlink.

- [.context/context.md](.context/context.md): the single shared context file; edit project instructions here.
- [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md): short Markdown prompts directing Codex and Claude Code to read that same file.
- [Project status](docs/status.md): current state, open decisions, and the next proposed step.

Start either tool in this repository. Keep durable decisions and handoff context in the tracked documents so work can continue across tools and sessions.

The entry points follow the official [Codex AGENTS.md guidance](https://developers.openai.com/codex/guides/agents-md/) and [Claude Code shared-instruction guidance](https://code.claude.com/docs/en/memory#agentsmd).

## Getting started

See the [bootstrap plan](docs/bootstrap.md) for the first prototype and integration with [printing-toolkit](https://github.com/mcmizzle-printing/printing-toolkit), where common tooling belongs.

1. Define the concept, dimensions, plant species, and operating conditions in `docs/concept.md`.
2. Identify the exact materials and review supplier documentation.
3. Design and test individual sockets and inserts before assembling a complete planter.
4. Record prototype revisions and results in the build log.

The [concept brief](docs/concept.md) includes Kevin's supplied dragon reference image; its illustrated growth and glow are design intent, not test results. Empty design and experiment directories contain `.gitkeep` files so Git can preserve them.

## License

A license has not been selected. See `LICENSE` before reuse or distribution.
