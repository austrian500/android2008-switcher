"""
Patch buildozer so it won't try to auto-fetch a broken/retracted
pre-release build-tools version (currently 38.0.0rc2, which 404s against
Google's repository). Buildozer always picks sorted(available)[-1] with
no way to configure this from buildozer.spec, so this filters out any
pre-release version before that selection happens.
"""
import buildozer.targets.android as a

path = a.__file__
with open(path) as f:
    src = f.read()

old = "available_v_build_tools = self._android_list_build_tools_versions()\n"
new = (
    "available_v_build_tools = self._android_list_build_tools_versions()\n"
    "        available_v_build_tools = [v for v in available_v_build_tools if not v.is_prerelease] or available_v_build_tools\n"
)

assert old in src, "buildozer source changed, patch no longer applies"
src = src.replace(old, new)

with open(path, "w") as f:
    f.write(src)

print(f"Patched {path}")
