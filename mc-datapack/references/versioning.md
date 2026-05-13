# Versioning Notes

Use this file when a data pack request depends on a Minecraft Java version, registry path names, or `pack.mcmeta`.

## Version Boundaries

- Always pin the exact Java Edition version before writing files.
- `pack.mcmeta` is mandatory at the zip/source root.
- The data pack `pack_format` changes across Minecraft releases. If uncertain, look it up for the exact version instead of guessing.
- Minecraft 1.21+ moved many data pack registry directories toward singular names. Examples seen in modern packs include:
  - `data/<namespace>/function/`
  - `data/<namespace>/advancement/`
  - `data/<namespace>/loot_table/`
  - `data/<namespace>/recipe/`
  - `data/<namespace>/tags/function/load.json`
  - `data/<namespace>/tags/function/tick.json`
- Older packs often use plural folder names:
  - `functions`
  - `advancements`
  - `loot_tables`
  - `recipes`
  - `tags/functions`

## Practical Pack Format Anchors

Verify before final delivery, but these anchors are useful for planning:

- 1.20.2: pack format 18
- 1.20.3-1.20.4: pack format 26
- 1.20.5-1.20.6: pack format 41
- 1.21-1.21.1: pack format 48
- 1.21.2-1.21.3: pack format 57
- 1.21.4: pack format 61
- 1.21.5: pack format 71
- 1.21.6-1.21.8: pack format 81
- 1.21.9-1.21.10: pack format 88
- 1.21.11: pack format 94
- Minecraft 26.1-era snapshots/releases seen in current Modrinth packs use pack format 101.

When targeting a version not listed here, search current references first.

## Worldgen Cautions

- Worldgen packs must be loaded before the world/dimension is first created.
- Generated chunks are not rewritten by later datapack changes.
- Changing `world_preset`, `dimension`, `noise_settings`, or biome source affects only worlds that actually use those registries at creation time.
- Structures may require heightmap projection or terrain adaptation. A void terrain pack can preserve structure registries yet still fail a specific structure if the structure cannot choose a valid start height.

## Path Choice Rule

If the target is 1.21+ and no existing pack dictates otherwise, use singular folders. If maintaining an old pack, preserve that pack's convention unless migrating the whole pack.
