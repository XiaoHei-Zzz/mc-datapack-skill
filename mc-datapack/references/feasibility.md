# Feasibility Checklist

Use this before implementation, especially when the user asks whether a datapack can do something.

## Usually Feasible In A Datapack

- Run commands on load, tick, schedule, or advancement triggers.
- Add recipes, loot tables, advancements, predicates, item modifiers, damage types, tags.
- Modify vanilla loot/recipes/advancements by overriding their resource locations.
- Add or alter worldgen registries: dimensions, presets, biomes, features, structures, template pools, noise settings.
- Detect many events indirectly through advancements, predicates, scoreboard criteria, inventory checks, or scheduled scans.
- Summon/modify entities and block displays.
- Use structure files (`.nbt`) and jigsaw/template pools.

## Feasible With Constraints

- Custom mobs: can reskin/modify existing entities with tags/equipment/attributes, but not add truly new entity types.
- Custom items: can use custom model data/components and commands, but visual identity usually needs a resource pack.
- GUIs: can fake with books, tellraw, signs, interaction entities, inventories, or advancements; true custom UI needs a mod/plugin.
- Real-time mechanics: possible but tick-heavy; define performance budget and scan radius.
- Worldgen changes: require new world/new chunks and careful version-specific JSON.

## Usually Needs Resource Pack

- New textures, models, fonts, sounds, particles, language strings, item appearance.
- High-quality custom UI or icons.
- Custom block/item visual variants beyond vanilla assets.

## Usually Needs Mod Or Plugin

- New block IDs, item IDs, entity types, biomes with custom client assets beyond vanilla registries.
- Arbitrary server-side event hooks not exposed through commands/advancements.
- Client UI screens, keybinds, client-side rendering, networking.
- Reliable high-frequency logic over huge areas without performance compromises.

## Feasibility Report Template

State:

- target MC version,
- pure datapack/resource-pack/mod boundary,
- risky mechanics,
- implementation plan,
- verification commands,
- fallback if a vanilla limitation blocks the request.
