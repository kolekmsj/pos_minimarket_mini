# MiniMart POS (starter APK project)

Offline-first starter POS web app wrapped as Android with Capacitor. Transactions/products persist on the device/browser using localStorage (starter implementation); demo records are included.

## Build APK using GitHub Actions (phone-friendly)
1. Create a GitHub repository, e.g. `minimarket-pos`.
2. Upload **all contents** of this ZIP to the repository root (not the ZIP itself), or extract and upload the files/folders.
3. Commit to branch `main`.
4. Open repository → **Actions** → **Build Android APK**. If prompted, enable Actions.
5. Wait for workflow success, open the run, scroll to **Artifacts**, download `MiniMart-POS-debug-APK`.
6. Extract the artifact ZIP; install `app-debug.apk` on Android (allow install from this source if Android prompts).

Workflow also supports manual runs from Actions.

## Important
- APK is a debug build for testing/sideloading, not a Play Store signed release.
- Local data is stored on that device and is not cloud-synced. Use export/backup before clearing app data or uninstalling.
- Before real business use, add secure backup, user roles, stock purchase/supplier flow, audit logs, tax/receipt configuration, and test hardware compatibility.
