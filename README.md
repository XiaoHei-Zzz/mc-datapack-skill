# mc-datapack Codex Skill

`mc-datapack` is a Codex skill for evaluating, designing, implementing, packaging, and documenting Minecraft Java datapacks.

It is built for workflows where Codex should not only explain a datapack idea, but also judge feasibility, create the datapack source, package a valid zip, and provide in-game validation commands.

## What It Covers

- Minecraft Java datapack feasibility analysis
- `pack.mcmeta` and pack format planning
- MC 1.21+ singular registry folder conventions
- functions, recipes, loot tables, advancements, predicates, tags
- dimensions, world presets, noise settings, structures, template pools, and worldgen
- packaging checks for valid datapack zips

## Install

Copy the `mc-datapack/` folder into your Codex skills directory:

```text
~/.codex/skills/mc-datapack/
```

Then invoke it with:

```text
$mc-datapack
```

## Included Helper

The skill includes `scripts/package_datapack.py`, a small packaging checker that:

- verifies `pack.mcmeta` exists at the source root,
- verifies `data/` exists,
- parses all JSON files,
- creates a zip without an extra top-level folder,
- prints the SHA512 hash.

## Author

Created and maintained for XiaoHeiZzz's Minecraft datapack workflows.

AI-assisted implementation support: OpenAI Codex.
