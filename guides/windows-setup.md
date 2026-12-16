# Choose what to install on Windows

The component choices below are in development for 2.1. You won't find them in 2.0.1.

Use Setup if you want Cyber Controller to appear in **Settings > Apps > Installed apps**. Keep the program and its dependencies together in the folder Setup creates. The portable download is a single file and updates differently.

## Before you run Setup

On an x64-compatible Windows system, get the installer from the project's [release page](https://github.com/LxveAce/cyber-controller/releases). In PowerShell, run `Get-FileHash` followed by the path to the installer in quotes. Compare the filename and SHA-256 with `SHA256SUMS.txt` from that same release. Stop if either one differs. If Windows warns about an unsigned download, review the [project's Windows checks](https://github.com/LxveAce/cyber-controller/blob/dev/docs/WINDOWS-SECURITY.md) before proceeding.

Let any board or drive work finish, then close Cyber Controller. Setup can ask you to close a running copy. Keep personal files outside the installation folder. An upgrade replaces the contents of `_internal`.

## Pick the components

By default, Setup installs Cyber Controller just for you, usually under `%LOCALAPPDATA%\Programs\CyberController`. You may also see an option to install it for everyone on the computer. When you upgrade, choose the same option you used last time.

**Full installation (recommended)** includes all the optional packages. If you want a smaller install, use **Select Components** and clear what you don't need. The main application stays selected.

- **Bluetooth LE (Bleak and Windows Runtime)** supplies the Windows libraries for the Bluetooth LE scanner. You still need a compatible adapter.
- **USB radio support (PyUSB)** includes the Python USB library. You still need a compatible USB backend and driver. USB LoRa radio discovery in this app is limited to Linux.
- **Wi-Fi audit tools** includes the bundled packs and their manifests. The list can show tool names and versions. The app waits until a tool is enabled to unpack it. Use only on systems you own or have explicit permission to test.

Choose whether to create a desktop shortcut. If you use the installer's `/NOICONS` option, Setup omits Start menu shortcuts. That option has no separate page in the wizard.

## Check the installed copy

Launch Cyber Controller. Choose **Normal GUI (Recommended)** for the desktop window or **Web based** for the browser. Windows uses WebView2 for the desktop workspace. Read **Authorized use only** and choose **Accept** if you agree. Open **Settings > Updates** and check the running version.

If a component is missing, let work finish, close the app and rerun Setup. Even upgrades default to Full installation. Check the list and clear what you don't need.

## When a newer version appears

**Check now** looks for an update. If you used Setup, get the new installer and close the app before running it. If you have the Windows single-file program instead, its own window can offer **Download and check update** and **Restart when safe**. Verify the running version after restart. If you see **Go back to the kept version**, it restores the previous program version. Your data won't roll back with it.

Uninstalling through Windows leaves settings and data in `%USERPROFILE%\.cyber-controller`. If you reinstall and see old settings, that's why.

[Installer components](https://github.com/LxveAce/cyber-controller/blob/dev/installer/README.md) | [First board connection](../docs/start-here.md)
