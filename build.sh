#!/bin/bash

# Ensure the script stops if any command fails
set -e

echo "Starting Defold Android Debug Build..."

# The bob.jar build command
java --enable-native-access=ALL-UNNAMED -jar bob.jar \
  --archive \
  --platform armv7-android \
  --architectures armv7-android,arm64-android \
  --variant debug \
  --bundle-output ./bundles/android_debug \
  resolve build bundle

echo "Build successful! Your APK is located in ./bundles/android_debug"

# ==========================================
# ADB AUTO-INSTALL SECTION
# ==========================================

echo "Checking for ADB (Android Debug Bridge)..."

# Check if adb is installed and available in the terminal
if command -v adb &> /dev/null; then
    
    # Find the APK file we just built (Defold names it based on your project title)
    APK_PATH=$(find ./bundles/android_debug -name "*.apk" | head -n 1)
    
    if [ -n "$APK_PATH" ]; then
        echo "Found APK at: $APK_PATH"
        echo "Installing to connected Android device..."
        
        # We temporarily disable 'set -e' so the script doesn't crash if no phone is plugged in
        set +e 
        
        # Install the APK (-r means replace/update if it's already installed)
        adb install -r "$APK_PATH"
        
        if [ $? -eq 0 ]; then
            echo "✅ Successfully installed on your device!"
        else
            echo "❌ Installation failed. Is your device plugged in and USB debugging enabled?"
        fi
        
        set -e
    else
        echo "Could not find the generated APK to install."
    fi
else
    echo "ADB command not found. Skipping auto-install."
    echo "Make sure Android SDK Platform-Tools are installed and in your PATH."
fi