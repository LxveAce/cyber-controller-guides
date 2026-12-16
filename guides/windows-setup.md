# Choose what to install on Windows

The component choices below are in development for 2.1. You won't find them in 2.0.1.

If you want an entry in **Settings > Apps > Installed apps** on Windows, use Setup. It keeps the program and its dependencies in one folder. Leave the files together. The portable single-file download has a different update procedure.

## Before you run Setup

Choose the installer for an x64-compatible Windows system from the project's [release page](https://github.com/LxveAce/cyber-controller/releases). Check its filename and SHA-256 against the same release's `SHA256SUMS.txt`. In PowerShell, `Get-FileHash` followed by the quoted path to the file gives you the hash. Stop if it differs. If Windows warns about an unsigned download, review the [project's Windows checks](https://github.com/LxveAce/cyber-controller/blob/dev/docs/WINDOWS-SECURITY.md) before proceeding.

Let any board or drive work finish, then close Cyber Controller. Setup can ask you to close a running copy. Keep personal files outside the installation folder. An upgrade replaces the contents of `_internal`.

## Pick the components

Setup defaults to the current user, usually under `%LOCALAPPDATA%\Programs\CyberController`. The installer can also offer an all-users installation. Use the same scope when updating an existing installation.

**Full installation (recommended)** includes all the optional packages. If you want a smaller install, use **Select Components** and clear what you don't need. The main application stays selected.

- **Bluetooth LE (Bleak and Windows Runtime)** supplies the Windows libraries for the Bluetooth LE scanner. You still need a compatible adapter.
- **USB radio support (PyUSB)** includes the Python USB library. You still need a compatible USB backend and driver. USB LoRa radio discovery in this app is limited to Linux.
- **Wi-Fi audit tools** includes the bundled packs and their manifests. The list can show tool names and versions. The app waits until a tool is enabled to unpack it. Use only on systems you own or have explicit permission to test.

Choose whether to create a desktop shortcut. If you use the installer's `/NOICONS` option, Setup omits Start menu shortcuts. That option has no separate page in the wizard.

## Check the installed copy

Launch Cyber Controller. Choose **Normal GUI (Recommended)** for the desktop window or **Web based** for the browser. Windows uses WebView2 for the desktop workspace. Read **Authorized use only** and choose **Accept** if you agree. Open **Settings > Updates** and check the running version.

If a status message names a missing component, close the app after work finishes and run Setup again. Check the whole list each time. Even on an upgrade, Setup starts with Full installation selected. Clear any boxes you want to keep off.

## When a newer version appears

**Check now** looks for an update. For an installer copy, get the new installer and run it after closing the app. If you have the Windows single-file program instead, its own window can offer **Download and check update** and **Restart when safe**. Verify the running version after restart. **Go back to the kept version**, when offered, changes the program. It won't restore earlier data.

Uninstalling through Windows leaves settings and data in `%USERPROFILE%\.cyber-controller`. If you reinstall and see old settings, that's why.

[Installer components](https://github.com/LxveAce/cyber-controller/blob/dev/installer/README.md) | [First board connection](../docs/start-here.md)
