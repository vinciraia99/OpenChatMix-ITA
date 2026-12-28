<p align="center">
  <img src="../assets/OpenChatMix-256.png" width="112" alt="OpenChatMix icon">
</p>

<h1 align="center">OpenChatMix ITA</h1>

<p align="center">
  Lightweight ChatMix for any headset on Windows: balance game and chat, process your microphone
  and use the ChatMix dial of SteelSeries Arctis headsets without SteelSeries GG or Sonar.
</p>

<p align="center">
  <a href="https://github.com/vinciraia99/OpenChatMix-ITA/actions/workflows/build.yml"><img src="https://github.com/vinciraia99/OpenChatMix-ITA/actions/workflows/build.yml/badge.svg" alt="Build"></a>
  <a href="https://github.com/vinciraia99/OpenChatMix-ITA/releases/latest"><img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fvinciraia99%2FOpenChatMix-ITA%2Fbadge%2Fantivirus.json" alt="Antivirus: result for the latest release"></a>
</p>

<p align="center">
  <a href="README.md">Italiano</a> · English · <a href="README.uk.md">Українська</a>
</p>

> [!IMPORTANT]
> **This is an unofficial fork of [Swiftlyx/OpenChatMix](https://github.com/Swiftlyx/OpenChatMix), translated into
> Italian.** The program is the work of [Swiftlyx](https://github.com/Swiftlyx), who is not involved in this version.
> Compared with the original, the fork:
>
> - uses **Italian** as the default language, with its own translation of the app;
> - adds a **setup** to install and uninstall the program;
> - adds a GitHub Actions **pipeline** that builds the executable and the setup, and follows the original's releases;
> - looks for **updates** in this repository, because the original's would replace the Italian version.
>
> Please report translation or setup problems [here](https://github.com/vinciraia99/OpenChatMix-ITA/issues). To support the project, donate to the original
> author: [Ko-fi](https://ko-fi.com/swiftlyx).

ChatMix balances game audio and voice chat with one control: turn it one way and the game gets louder while chat gets
quieter, turn it the other way for the opposite. OpenChatMix brings that to any headset or speakers, with hotkeys, the
mouse wheel, a tray panel or a window of its own.

<p align="center">
  <img src="images/mixer-en.png" width="260" alt="Mixer panel">
  &nbsp;
  <img src="images/headset-en.png" width="260" alt="Headset settings">
  &nbsp;
  <img src="images/settings-en.png" width="260" alt="Settings">
</p>
<p align="center"><sub>The pictures show the simulated headset of the app's preview.</sub></p>

## Main features

- **Game, Chat, Media and Aux**: apps are sorted into groups; ChatMix balances Game and Chat, while Media and Aux have a
  volume of their own.
- **Native SteelSeries Arctis settings**: equalizer, microphone, sidetone, gain, lights, display, battery, auto
  power-off, wireless and Bluetooth, depending on the model.
- **Microphone**: noise suppression, compressor, equalizer and VST 2 and VST 3 plugins (needs a virtual audio cable).
- **Virtual device mode**: as in Sonar, with a 10-band parametric equalizer per channel.
- **App profiles**: balance and equalizers that apply while a game runs.
- **GameDAC screen**: screensaver, visualizer, and the Info Screen and GameSense add-ons.

The supported models and their status are listed under [Supported headsets](../README.md#supported-headsets).

## Installation

> [!NOTE]
> **Antivirus check:** every new release is scanned with Microsoft Defender and VirusTotal **before** it is published, and does
> not come out if it fails. The badge shows the latest release's result and the most detections on one file: a few
> statistical suspicions are common on unsigned executables. Full results are in the
> [release](https://github.com/vinciraia99/OpenChatMix-ITA/releases/latest) notes. No antivirus can guarantee that a file is safe.

You need 64-bit Windows 10 or 11. Download one of these files from the [Releases](https://github.com/vinciraia99/OpenChatMix-ITA/releases/latest) page:

| File | What it is for |
| --- | --- |
| `OpenChatMix-<version>-Setup.exe` | **Recommended.** Installs the program, without administrator rights, with the optional add-ons and an uninstaller |
| `OpenChatMix.exe` | Portable version: runs without installation |
| `OpenChatMix-<version>-win-x64.zip` | Portable version with the READMEs and licenses |

The setup is available in **English, Italian and Ukrainian**: you choose the language when it starts.

<p align="center">
  <img src="images/setup-components-en.png" width="32%" alt="Setup: choice of components">
  <img src="images/setup-options-en.png" width="32%" alt="Setup: optional removal of SteelSeries GG">
  <img src="images/setup-done-en.png" width="32%" alt="Setup: installation completed">
</p>

If SteelSeries GG is installed, the setup also offers to **remove it**: the box is optional and off by default. If you tick
it, SteelSeries's own uninstaller opens at the end and you confirm there. Keep GG if you need it for other SteelSeries
devices or for firmware updates.

The **equalizer** is already in the app. The Game and Chat ones use virtual device mode, which needs two
[virtual audio cables](../README.md#virtual-device-mode); processing the microphone needs one. VB-CABLE's license does not
allow another setup to install it, so the last page can open the [official website](https://vb-audio.com/Cable/) instead.

Then:

1. Quit SteelSeries GG completely (tray icon → Exit) and disable it in *Task Manager → Startup apps*: GG and OpenChatMix
   cannot control the headset at the same time.
2. In *Settings → System → Sound*, choose the headset itself as the output, not *SteelSeries Sonar – Gaming*.
3. Start OpenChatMix and click the icon with two bars in the tray.

The app starts in Italian: to switch to English, go to *Impostazioni → Generale → Lingua*.

The files are not code-signed, so SmartScreen may ask for confirmation (*More info → Run anyway*). You can compare
`Get-FileHash` with `SHA256SUMS.txt` from the same release.

The setup can install for you only or for all users, in `C:\Program Files`. In the second case Windows asks for
administrator rights once, during the installation; the setup then lets your account write to the OpenChatMix folder, so
updates from the app no longer ask for them.

If you already used OpenChatMix, your settings stay, language included. Uninstalling does not delete the settings in
`%APPDATA%`.

## Quick guide

- **Balance game and chat**: the ChatMix dial on Arctis headsets, `Ctrl + Alt + ←` / `→` (`↓` evens it out), the slider on
  the *Mixer* tab or the mouse wheel (*Settings → Hotkeys → Mouse wheel*).
- **Choose the chat apps**: *Mixer → Groups → Chat → Add*. Everything else follows Game.
- **Music and videos**: turn on the Media group in *Settings → Audio*.
- **Clean up the microphone**: install [VB-CABLE](https://vb-audio.com/Cable/), turn on *Settings → Microphone → Process
  the microphone* and choose *CABLE Output* as the microphone in Discord.
- **AI noise suppression**: download the `DeepFilterNet-OpenChatMix.dll` plugin from the
  [original releases](https://github.com/Swiftlyx/OpenChatMix/releases/latest).

The full guides are in the [original README](../README.md): [virtual device mode](../README.md#virtual-device-mode),
[equalizer](../README.md#equalizer), [microphone](../README.md#microphone),
[Info Screen](../README.md#info-screen-add-on-arctis-nova-pro), [MQTT](../README.md#mqtt-add-on-home-assistant) and
[troubleshooting](../README.md#troubleshooting).

## Building

You need Visual Studio 2022 or later (or the Build Tools) with the C++ workload and, for the setup,
[Inno Setup 6](https://jrsoftware.org/isinfo.php).

```bat
build.bat                               :: builds build\OpenChatMix.exe
powershell -File installer\build.ps1    :: builds everything and puts the exe, zip, setup and checksums in dist\
```

## Syncing with the original

Every 6 hours [`sync.yml`](workflows/sync.yml) checks whether the original has published a new release. If so:

1. an automatic check reviews the changes: if it finds suspicious code, nothing is merged; if it is unavailable, the
   antivirus scans of step 3 remain;
2. the changes are merged; the new texts are translated automatically and the setup is updated;
3. the executables and the setup are built and scanned on a test branch; if the build fails, the pipeline tries to fix it;
4. only if everything passes do the changes reach `main` and a new release comes out.

The app offers it on its own, because it checks this repository's releases once a day. If something goes wrong, an issue is
opened.

Before every release the files go through Microsoft Defender and, when configured, VirusTotal: the result is in the release
notes. These are automatic checks: they lower the risk but do not guarantee that a file is safe.

On every push to `main`, GitHub's **Sync fork** button included, the [`build.yml`](workflows/build.yml) pipeline rebuilds
everything, tries installing and uninstalling the setup, and publishes a new release. The version is the
original's with the `-itafork` suffix, for example `4.2.2-itafork`; if that version already has a release, its files are replaced.

- To avoid conflicts, almost all of the fork's changes are in files of their own: `src/i18n_it.h` (Italian texts),
  `installer/`, the pipelines and the READMEs in `.github/`.
- Since 4.2.0 the original has Italian too (`src/i18n_it.cpp`): texts missing from `src/i18n_it.h`, new ones included, use
  its translation.
- If GitHub reports conflicts, do **not** choose *Discard commits*: it would delete the translation. Run
  [`sync.yml`](workflows/sync.yml) instead: it resolves them by itself and puts the fork's changes back.

## License and disclaimer

[MIT](../LICENSE) © 2026 Swiftlyx. The licenses of third-party code are in
[THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md); the author's acknowledgements are in the
[original README](../README.md#acknowledgements).

Neither the original project nor this fork is affiliated with or endorsed by SteelSeries. SteelSeries, Arctis, GameDAC,
Sonar and ChatMix are trademarks of SteelSeries ApS. The software is provided as is, without warranty: use it at your own
risk.
