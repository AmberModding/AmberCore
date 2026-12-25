# mod.json

A mod is a folder in `ArkMods/` with a `mod.json`:

```json
{
  "id": "spawner",
  "version": "1.2.0",
  "loader": ">=1.0",
  "dependencies": { "arkml.ui": "^1.0" },
  "native": ["lib/arm64/libspawner.so"],
  "scripts": "scripts/main.as",
  "paks": ["paks/spawner.pak", { "file": "paks/big.pak", "order": 200 }]
}
```

| Key | Description |
|---|---|
| `id` | Required. 1-64 characters of `a-z 0-9 . _ -` |
| `version` | Required. `1`, `1.2` or `1.2.3` |
| `name`, `description`, `authors`, `icon` | Shown in the mod list |
| `loader` | Required loader version range |
| `dependencies` | Required mods, `{ "id": "range" }`. Loaded first |
| `optional_dependencies` | Same, but may be missing |
| `load_after`, `load_before` | Load order only |
| `native` | arm64 libraries, loaded in order |
| `scripts` | AngelScript entry point (`.as`) |
| `network` | `required`: the host and every guest need this mod in the same version. `optional` by default |
| `paks` | Paths or `{ "file", "order", "mount" }`. Higher `order` wins |

Paths are relative to the mod folder.

Version ranges: `*`, `1.2.3`, `>=1.2`, `<2`, `^1.2` (compatible), `~1.2.3` (same minor). Separate with a space to combine.
