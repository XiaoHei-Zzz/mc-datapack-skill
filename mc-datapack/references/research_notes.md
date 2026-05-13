# Research Notes

These notes summarize sources and sample-pack observations used when creating this skill.

## Web References

- Minecraft Wiki: Data pack, pack format, custom world generation, and worldgen registry pages.
- Misode generators and schemas for version-specific Minecraft data JSON authoring.
- Modrinth project/version metadata for Terralith, Incendium, Skyblock Infinite, and Shared Inventory.

## Sample Packs Inspected

- Terralith datapack: large worldgen pack with density functions, noise settings, biome tags, loot tables, and compatibility tags.
- Incendium datapack: Nether worldgen/structure pack with advancements, loot tables, functions, private load/init namespaces, and custom structure logic.
- Skyblock Infinite datapack: void terrain/worldgen pack with config menu functions and vanilla registry overrides; useful as a cautionary example because it did not independently override End noise settings in the inspected versions.

## Lessons

- Mature worldgen packs separate registry types and rely on tags for compatibility.
- Load/tick functions are thin routers; heavy logic lives under pack namespaces or private folders.
- Technical advancements are a common event-detection layer.
- Worldgen behavior must be verified in game because valid JSON can still fail semantically when heightmaps, structure starts, or dimension settings interact.
