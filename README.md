# AmberCore

[![build](https://github.com/AmberModding/AmberCore/actions/workflows/build.yml/badge.svg)](https://github.com/AmberModding/AmberCore/actions/workflows/build.yml)

Mod loader for ARK: Survival Evolved Mobile 2.0.29 (Android arm64, Unreal Engine 4.17).

- Loads mods from folders: AngelScript, native libraries and `.pak` files
- Resolves dependencies and load order, reloads changed mods live
- Hooks UFunctions and exported engine functions

## Installing

Use [AmberManager](https://github.com/AmberModding/AmberManager), or install `AmberCore-<version>-magisk.zip` from the [releases](https://github.com/AmberModding/AmberCore/releases) as a Magisk, KernelSU or APatch module with Zygisk.

## Building

Requires CMake 3.18+, Ninja and Android NDK r27.

```sh
cmake -B build -G Ninja \
  -DCMAKE_TOOLCHAIN_FILE=$ANDROID_NDK_HOME/build/cmake/android.toolchain.cmake \
  -DANDROID_ABI=arm64-v8a -DANDROID_PLATFORM=android-24 -DCMAKE_BUILD_TYPE=Release
cmake --build build
```

The output is `build/libarkmodloader.so`. `python tools/package.py AmberMods.zip` packs it with the [built-in mods](https://github.com/AmberModding/AmberMods/releases) into a module. Configuring without the toolchain file builds the unit tests instead.

## Writing mods

- [`mod.json` format](docs/mod-json.md)
- [Native API](include/arkmod.h) and [services](include/arkml_services.h)

## License

[GPL-3.0](LICENSE). AngelScript is under the [zlib license](third_party/angelscript/LICENSE).

Not affiliated with Studio Wildcard. No game files are included.
