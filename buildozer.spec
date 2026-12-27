[app]

title = CoinCropper
package.name = coincropper
package.domain = org.coincropper

source.dir = .
source.include_exts = py,onnx,png,jpg,jpeg,kv,atlas

version = 1.0

requirements = python3,kivy,pillow,numpy,pyjnius

orientation = portrait
fullscreen = 0

# Android SDK / NDK конфігурація
android.accept_sdk_license = True
android.api = 35
android.minapi = 23
android.ndk = 25b
android.archs = arm64-v8a

# Дозволи для роботи з галереєю
android.permissions = READ_MEDIA_IMAGES,READ_EXTERNAL_STORAGE

# Gradle-залежність для підключення ONNX Runtime в Android
android.gradle_dependencies = com.microsoft.onnxruntime:onnxruntime-android:1.18.0

android.enable_androidx = True
android.allow_backup = True


[buildozer]

log_level = 2
warn_on_root = 1
