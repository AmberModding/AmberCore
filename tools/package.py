"""Packs the loader, the Zygisk module and the built-in mods into dist/AmberCore-<version>-magisk.zip.

usage: python tools/package.py <AmberMods.zip> [build_dir]
"""
import io
import re
import sys
import tarfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def tar_of(mods_zip):
    """The mod folders as an uncompressed tar, which the loader unpacks into ArkMods."""
    out = io.BytesIO()
    with zipfile.ZipFile(mods_zip) as mods, tarfile.open(fileobj=out, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for name in sorted(n for n in mods.namelist() if not n.endswith("/")):
            data = mods.read(name)
            info = tarfile.TarInfo(name)
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
    return out.getvalue()


def main():
    build = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build"
    version = re.search(r'kVersion = "([\d.]+)"', (ROOT / "src/main.cpp").read_text(encoding="utf-8"))[1]
    major, minor, patch = map(int, version.split("."))
    module = ROOT / "module"

    files = {str(p.relative_to(module).as_posix()): p.read_bytes().replace(b"\r\n", b"\n")
             for p in module.rglob("*") if p.is_file() and p.parent.name != "zygisk"}
    prop = files["module.prop"].decode().replace("@VERSION@", version)
    files["module.prop"] = prop.replace("@VERSIONCODE@", str(major * 10000 + minor * 100 + patch)).encode()
    files["VERSION"] = f"{version}\n".encode()
    files["LICENSE.txt"] = (ROOT / "LICENSE").read_bytes()
    files["loader/ANGELSCRIPT_LICENSE.txt"] = (ROOT / "third_party/angelscript/LICENSE").read_bytes()
    files["loader/libarkmodloader.so"] = (build / "libarkmodloader.so").read_bytes()
    files["zygisk/arm64-v8a.so"] = (build / "libarkml_zygisk.so").read_bytes()
    files["mods/bundle.tar"] = tar_of(sys.argv[1])

    out = ROOT / "dist" / f"AmberCore-{version}-magisk.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name in sorted(files):
            z.writestr(name, files[name])
    print(out)


if __name__ == "__main__":
    main()
