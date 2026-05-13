---
name: mc-datapack
description: Use when asked to evaluate, design, implement, debug, package, or document Minecraft Java data packs, including functions, recipes, loot tables, advancements, predicates, tags, dimensions, worldgen, structures, pack.mcmeta versioning, and datapack compatibility across Minecraft versions.
---

# MC Datapack

## Purpose

Build Minecraft Java data packs as working artifacts, not just concepts. For each request, determine whether the requested behavior is feasible in a vanilla data pack for the target Minecraft version, identify risky mechanics, implement the pack, package it as a valid zip, and give the user concrete test commands.

## Core Workflow

1. Pin the target Minecraft Java version first. If the user does not specify one, infer the most practical version from their existing files or ask only when the version changes the implementation path.
2. Classify the task:
   - **Command/function logic**: functions, tags, schedules, scoreboards, storage, predicates.
   - **Data-driven content**: recipes, loot tables, advancements, item modifiers, damage types, tags.
   - **Worldgen/structure**: dimensions, world presets, biomes, configured/placed features, structures, template pools, noise settings.
   - **Resource-pack boundary**: custom models, textures, fonts, sounds, translations.
   - **Mod/plugin boundary**: custom blocks/items/entities, new client UI, persistent arbitrary code, or event hooks unavailable to functions.
3. Run a feasibility pass before implementation. State whether it is:
   - **Datapack-feasible**: implement directly.
   - **Datapack-feasible with constraints**: possible but needs commands, predicates, scheduled ticks, markers, or resource pack support.
   - **Needs resource pack**: visual/audio/client asset requirement.
   - **Needs mod/plugin**: impossible or too brittle in pure datapack.
4. Read the relevant reference only when needed:
   - Version and folder rules: `references/versioning.md`
   - Architecture and mature-pack patterns: `references/patterns.md`
   - Feasibility checklist: `references/feasibility.md`
   - Implementation templates: `references/templates.md`
5. Implement with a narrow namespace, usually one namespace matching the pack id. Avoid writing into `minecraft` unless overriding vanilla registries is intentional and documented.
6. Validate:
   - JSON parses.
   - `pack.mcmeta` is present at zip root.
   - file paths match the target version's singular/plural conventions.
   - load/tick tags are correct for the version.
   - zip does not contain an extra top-level folder.
   - include in-game smoke commands such as `/datapack list`, `/function <namespace>:...`, `/reload`, `/locate`, or `/advancement grant`.

## Implementation Rules

- Prefer generated artifacts under the user's repo, with a source folder plus a packaged `.zip`.
- Keep one clear pack id/namespace. Use lowercase `a-z0-9_-.` for pack id and lowercase namespace/path segments.
- For MC 1.21+ data packs, prefer singular registry folders (`function`, `advancement`, `loot_table`, `recipe`, etc.) unless the target version or existing pack clearly uses older plural paths.
- For cross-version work, never assume a JSON schema. Check `pack_format`, folder names, registry names, and command syntax for the specific version.
- For worldgen tasks, create a new world for verification. Many worldgen changes do not affect already-generated chunks or already-created dimension settings.
- For structures, distinguish:
  - structure **placement/locator** behavior,
  - structure **building pieces**,
  - bounding-box spawning behavior,
  - terrain adaptation and heightmap projection.
- For behavior that needs repeated checks, prefer scheduled functions over every-tick logic unless immediate response is required.
- Document exact load order when overriding `minecraft` registries or combining packs.

## Scripts

Use `scripts/package_datapack.py` when packaging a source directory into a zip and checking basic structure. Run it with:

```powershell
python <skill_dir>/scripts/package_datapack.py --src <pack-source-dir> --out <pack.zip>
```

## Output Expectations

When completing a task, report:

- created/changed paths,
- target Minecraft version,
- feasibility decision and any limits,
- how to install,
- exact in-game validation commands,
- what was locally verified and what still needs a Minecraft runtime test.
