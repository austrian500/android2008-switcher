[app]
title = Android 2008 Switcher
package.name = android2008
package.domain = org.yourname
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 1

android.api = 29
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
# Note: buildozer's own logic always tries to auto-fetch the "latest"
# build-tools version, which right now resolves to a broken/retracted
# release candidate (38.0.0rc2) that 404s. That's patched out in the
# CI workflow (see .github/workflows/build.yml) rather than here, since
# there's no buildozer.spec key that controls it.

[buildozer]
log_level = 2
