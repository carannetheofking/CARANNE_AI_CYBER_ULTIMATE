[app]

title = CARANNE AI CYBER ULTIMATE
package.name = caranneaicyberultimate
package.domain = org.caranne

source.dir = .
source.include_exts = py,kv,png,jpg,atlas

version = 1.0.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.permissions = INTERNET
android.api = 35
android.minapi = 23
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
android.build_tools_version = 35.0.0
