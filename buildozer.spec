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
# The newest build-tools buildozer tries to auto-fetch (38.0.0rc2) is a
# broken/retracted release candidate that 404s. Skip the auto-update so
# it uses whatever build-tools version ships with the SDK/NDK already
# installed instead of trying to grab the latest.
android.skip_update = True

[buildozer]
log_level = 2
