[app]
title = CoinCropper
package.name = coincropper
package.domain = org.coincropper
source.dir = .
source.include_exts = py,onnx,png,jpg,jpeg,kv,atlas
version = 1.0
requirements = python3,kivy==2.3.0,pillow,pyjnius
orientation = portrait
fullscreen = 0
p4a.branch = v2024.01.21
android.accept_sdk_license = True
android.api = 34
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a
android.permissions = READ_MEDIA_IMAGES,READ_EXTERNAL_STORAGE
android.gradle_dependencies = com.microsoft.onnxruntime:onnxruntime-android:1.18.0
android.enable_androidx = True
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
