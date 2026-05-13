# Patterns From Mature Data Packs

Use this file when designing the structure of a non-trivial pack.

## Patterns Observed

Worldgen packs such as Terralith and Incendium organize content by registry and namespace:

- keep a stable top-level namespace (`terralith`, `incendium`, etc.),
- use vanilla namespace only for intentional overrides,
- group worldgen registry files by type (`density_function`, `noise_settings`, biome tags, template pools, structures),
- include compatibility tags under common namespaces such as `c`,
- separate internal load/init functions into private folders or helper namespaces.

Function-heavy packs often:

- use `load` and `tick` tags only as entrypoints,
- route those entrypoints to namespaced internal functions,
- keep private implementation under `_private/` or equivalent,
- use scoreboard constants as named fake players,
- store persistent state in scoreboards or `storage`,
- make setup idempotent so `/reload` is safe.

Advancement/loot-heavy packs often:

- create one technical advancement layer for event detection,
- route rewards into functions,
- keep user-facing advancements separate from technical trigger files,
- split loot tables by feature or structure.

## Design Heuristics

- Prefer namespace-local files. Override `minecraft:*` only when changing vanilla behavior is the intended product.
- Use one `load` function for scoreboard/objective setup and one optional `tick` function for runtime polling.
- For repeated timers, use `schedule function` where possible.
- For complex packs, add a `storage <namespace>:state` contract rather than scattering state across many objectives.
- Keep generated structures/templates in predictable folders:
  - `data/<namespace>/structure/...`
  - `data/<namespace>/worldgen/template_pool/...`
  - `data/<namespace>/worldgen/structure/...`
  - `data/<namespace>/worldgen/structure_set/...`
- For user-facing packs, include a small uninstall/reset function if scoreboards, teams, bossbars, or storage are created.

## Compatibility

- Record every vanilla override.
- Document pack load order when overriding `minecraft` registries.
- Avoid broad tags that accidentally affect other packs.
- Treat worldgen packs as high-conflict: two packs that override the same preset/noise settings/biome files cannot both win.
