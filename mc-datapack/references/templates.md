# Implementation Templates

Use these as starting points. Adjust `pack_format`, paths, and command syntax for the target version.

## Minimal 1.21.x Pack

```text
pack.mcmeta
data/<namespace>/function/load.mcfunction
data/<namespace>/tags/function/load.json
```

`pack.mcmeta`:

```json
{
  "pack": {
    "pack_format": 81,
    "description": "Pack description"
  }
}
```

`data/<namespace>/tags/function/load.json`:

```json
{
  "values": [
    "<namespace>:load"
  ]
}
```

## Load Function Pattern

```mcfunction
scoreboard objectives add <namespace>.state dummy
scoreboard players set $version <namespace>.state 1
tellraw @a [{"text":"[Pack] Loaded","color":"green"}]
```

## Scheduled Loop Pattern

`load.mcfunction`:

```mcfunction
schedule function <namespace>:tick 1s replace
```

`tick.mcfunction`:

```mcfunction
# Work here.
schedule function <namespace>:tick 1s replace
```

## Packaging Check

Zip root must contain:

```text
pack.mcmeta
data/
```

Not:

```text
my_pack/
  pack.mcmeta
  data/
```

## Verification Commands

```mcfunction
/reload
/datapack list
/function <namespace>:load
/schedule function <namespace>:tick 1s
```

For worldgen:

```mcfunction
/locate structure minecraft:village_plains
/execute in minecraft:the_nether run locate structure minecraft:fortress
/execute in minecraft:the_end run locate structure minecraft:end_city
```
