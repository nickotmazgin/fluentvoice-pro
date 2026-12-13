# FluentVoice Pro™

[![Release](https://img.shields.io/github/v/release/nickotmazgin/fluentvoice-pro?display_name=tag)](https://github.com/nickotmazgin/fluentvoice-pro/releases/latest)
[![CI](https://img.shields.io/github/actions/workflow/status/nickotmazgin/fluentvoice-pro/validate.yml?branch=main&label=CI)](https://github.com/nickotmazgin/fluentvoice-pro/actions)
[![Downloads](https://img.shields.io/github/downloads/nickotmazgin/fluentvoice-pro/total?label=downloads&color=success)](https://github.com/nickotmazgin/fluentvoice-pro/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Platform: Windows 11 / 10](https://img.shields.io/badge/Windows-11%20%7C%2010-0078D4?logo=windows&logoColor=white)](#compatibility)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](#compatibility)
[![Audio: Zero Collision](https://img.shields.io/badge/Audio-Single--Stream%20Guaranteed-00D2FF)](#architecture)

[![Issues](https://img.shields.io/github/issues/nickotmazgin/fluentvoice-pro)](https://github.com/nickotmazgin/fluentvoice-pro/issues)
[![Discussions](https://img.shields.io/github/discussions/nickotmazgin/fluentvoice-pro?label=discussions&color=8B5CF6)](https://github.com/nickotmazgin/fluentvoice-pro/discussions)
[![Microsoft Store](https://img.shields.io/badge/Microsoft%20Store-Get%20it-0078D4?logo=windows&logoColor=white)](https://apps.microsoft.com/detail/9N293MJ0MD9F)
[![AlternativeTo](https://img.shields.io/badge/AlternativeTo-FluentVoice%20Pro-1A73E8)](https://alternativeto.net/software/fluentvoice-pro/about/)

**FluentVoice Pro™** is a modern, lightweight Native Desktop Application and System Tray Suite for **Windows 11 and Windows 10** that reads aloud any text across your entire operating system.

Equipped with a **Windows 11 Fluent UI Settings & Control Center**, global single-stream playback locking (zero voice collisions), multi-engine neural voice synthesis, and automatic zero-latency offline fallback.

> **Latest: v1.6.9** — **Polish**: Marek and Zofia online voices, auto-routing for Polish text, and three free offline Piper voices (Gosia, Darkman, MC Speech) ([#94](https://github.com/nickotmazgin/fluentvoice-pro/issues/94)). **Offline Piper voices download again**: the Piper project replaced many voice files upstream, so voices now come from a fixed, checked version of its repository (v1.6.8 was withdrawn: its EXE/MSIX lacked Piper's pronunciation data). v1.6.7: safety limits for very long or rapid text: Auto-Read on Copy reads at most 10,000 characters, online requests are protected from bursts, huge pastes no longer freeze the window, and offline downloads check free disk space first. New option: **see Auto-Read's text in the Direct Text Reader**. The Settings window stays tidy when maximized. v1.6.6: FluentVoice **no longer blocks sign-out, shutdown and Store updates**: it now closes cleanly as soon as Windows asks. v1.6.5: **Kokoro voices download again** after the upstream pack was re-uploaded with identical files ([#78](https://github.com/nickotmazgin/fluentvoice-pro/issues/78)). v1.6.4: online voices are **back on Microsoft's original server** (edge-tts 7.3.1 fixed the 2026 "403" outage), with the v1.6.3 switch to Microsoft's newer server kept as a safety net, and a plain-language message when Microsoft briefly limits requests (HTTP 429). v1.6.3 brought the online voices back during the outage. A new **health check** (About & Developer → Components & sources) tests every voice provider, the hotkeys and audio, and says what to do about anything wrong; **Verify / repair** re-checks downloaded offline voices against their SHA-256. Chinese / Japanese / Korean text with English names is detected correctly, and languages without voices of their own (Dutch, Polish, Greek…) are read by a Multilingual voice and shown by name. v1.6.2 added the read-selection hotkey, an optional Stop hotkey and voice fallback that returns to online. FluentVoice Pro is in the **[Microsoft Store](https://apps.microsoft.com/detail/9N293MJ0MD9F)** (free; updates and Start with Windows are handled by the Store and Windows). Still included since v1.5: **offline HD voices** (Piper & Kokoro, 60 voices in 17 languages, SHA-256 verified), the **Voice Providers** tab, **Offline only** privacy mode. Attested ZIPs + `SHA256SUMS.txt` on [Releases](https://github.com/nickotmazgin/fluentvoice-pro/releases); history in [CHANGELOG.md](CHANGELOG.md).

> **Keywords:** Windows 11 Desktop App · System Tray Suite · Text to Speech · Read Aloud · Natural Voice Reader · Fluent Design · CustomTkinter · Edge TTS · SAPI OneCore · Clipboard Reader · Scratchpad · Multi-Language · Accessibility · Open Source

---

## Demo video

*A quick tour in 2 minutes ([also on YouTube](https://youtu.be/7Z4Ffgz6XLY); real app, real voices; turn the sound on): the Direct Text Reader; English, Hebrew, Japanese, Spanish and Hindi each read by their own voice; Voice & Speech; offline HD voices (Piper & Kokoro); Auto-Read on Copy with the new Reader option; the health check; and the tray icon and menus.*

https://github.com/user-attachments/assets/cbb86c6c-89d9-4f65-930a-50c1fb9709cd

Longer and earlier videos: [the full 5-minute tour of v1.6.1](https://youtu.be/jpwKR2xFVRA) (a live Piper download, eight online voices, Preferred Voices, Offline-only mode) and [what's new in v1.6.3](https://youtu.be/z2wI4P4XTtk).

---

## Screenshots

*FluentVoice Pro **v1.6.7** — click any image to view it full size.*

[![FluentVoice Pro v1.6.7 collage](screenshots/v1.6.7/collage-v1.6.7.jpg)](screenshots/v1.6.7/collage-v1.6.7.jpg)

<table>
  <tr>
    <td align="center">
      <a href="screenshots/v1.6.7/01-settings-reader.png"><img src="screenshots/v1.6.7/01-settings-reader.png" width="260" alt="Direct Text Reader"></a><br>
      <b>01</b> — Direct Text Reader
    </td>
    <td align="center">
      <a href="screenshots/v1.6.7/02-settings-voice.png"><img src="screenshots/v1.6.7/02-settings-voice.png" width="260" alt="Voice &amp; Speech"></a><br>
      <b>02</b> — Voice &amp; Speech
    </td>
    <td align="center">
      <a href="screenshots/v1.6.7/03-settings-voice-providers.png"><img src="screenshots/v1.6.7/03-settings-voice-providers.png" width="260" alt="Voice Providers: privacy, rights &amp; offline HD voices"></a><br>
      <b>03</b> — Voice Providers · privacy &amp; rights
    </td>
  </tr>
  <tr>
    <td align="center">
      <a href="screenshots/v1.6.7/04-settings-automation.png"><img src="screenshots/v1.6.7/04-settings-automation.png" width="260" alt="Automation &amp; System: Global Hotkey reads the selection, optional Stop hotkey"></a><br>
      <b>04</b> — Automation · read-selection &amp; Stop hotkeys
    </td>
    <td align="center">
      <a href="screenshots/v1.6.7/05-settings-about-updates.png"><img src="screenshots/v1.6.7/05-settings-about-updates.png" width="260" alt="About, Updates &amp; Factory Reset"></a><br>
      <b>05</b> — About · Updates &amp; Components
    </td>
    <td align="center">
      <a href="screenshots/v1.6.7/06-tray-menu.png"><img src="screenshots/v1.6.7/06-tray-menu.png" width="260" alt="Tray right-click menu"></a><br>
      <b>06</b> — Tray menu · online, offline HD &amp; privacy
    </td>
  </tr>
  <tr>
    <td align="center">
      <a href="screenshots/v1.6.7/07-tray-icon-closeup.png"><img src="screenshots/v1.6.7/07-tray-icon-closeup.png" width="260" alt="Desktop icon and the live tray icon"></a><br>
      <b>07</b> — Desktop &amp; tray icons
    </td>
    <td align="center">
      <a href="screenshots/v1.6.7/08-settings-automation-preferred.png"><img src="screenshots/v1.6.7/08-settings-automation-preferred.png" width="260" alt="Preferred Voices: one compact row"></a><br>
      <b>08</b> — Preferred Voices · one compact row
    </td>
    <td align="center">
      <a href="screenshots/v1.6.7/09-tray-offline-voices.png"><img src="screenshots/v1.6.7/09-tray-offline-voices.png" width="260" alt="Tray: downloaded offline HD voices by language"></a><br>
      <b>09</b> — Tray · offline HD voices (Piper &amp; Kokoro) in two clicks
    </td>
  </tr>
  <tr>
    <td align="center">
      <a href="screenshots/v1.6.7/10-settings-voice-providers-mid.png"><img src="screenshots/v1.6.7/10-settings-voice-providers-mid.png" width="260" alt="Voice Providers: Piper voices, each with its licence"></a><br>
      <b>10</b> — Voice Providers · Piper voices &amp; licences
    </td>
    <td align="center">
      <a href="screenshots/v1.6.7/11-settings-voice-providers-bottom.png"><img src="screenshots/v1.6.7/11-settings-voice-providers-bottom.png" width="260" alt="Voice Providers: Kokoro pack, Windows voices, licences and rights"></a><br>
      <b>11</b> — Voice Providers · Kokoro, Windows &amp; rights
    </td>
    <td align="center">
      <a href="screenshots/v1.6.7/12-settings-automation-bottom.png"><img src="screenshots/v1.6.7/12-settings-automation-bottom.png" width="260" alt="Automation &amp; System: tray, startup, updates and how to trigger FluentVoice"></a><br>
      <b>12</b> — Automation · tray, startup, updates &amp; triggers
    </td>
  </tr>
  <tr>
    <td align="center">
      <a href="screenshots/v1.6.7/13-settings-health-check.png"><img src="screenshots/v1.6.7/13-settings-health-check.png" width="260" alt="Health check: Test providers with diagnosis and fixes"></a><br>
      <b>13</b> — Health check · diagnosis &amp; fixes
    </td>
    <td align="center">
      <a href="screenshots/v1.6.7/14-reader-other-language.png"><img src="screenshots/v1.6.7/14-reader-other-language.png" width="260" alt="Direct Text Reader: Dutch text read by a Multilingual voice"></a><br>
      <b>14</b> — Any language · Dutch read by a Multilingual voice
    </td>
    <td align="center">
      <a href="screenshots/v1.6.7/15-settings-about-bottom.png"><img src="screenshots/v1.6.7/15-settings-about-bottom.png" width="260" alt="About &amp; Developer, bottom: components with versions, licences and sources, factory reset"></a><br>
      <b>15</b> — About · components, licences &amp; sources
    </td>
  </tr>
</table>

Full combined image (download): [collage-v1.6.7.jpg](screenshots/v1.6.7/collage-v1.6.7.jpg)

---

## What Kind of Software Is FluentVoice Pro?

FluentVoice Pro is a **Native Windows 11 Desktop Application & Background System Tray Suite**.

- **Not a browser extension:** It is not restricted to browser tabs. It works everywhere across Windows: Cursor, VS Code, Slack, PDF readers, Notepad, Office, File Explorer, and terminals.
- **Not a bulky screen hog:** It runs quietly as a light (~30–60 MB RAM) background daemon in your notification area next to the clock.
- **Full Graphical Control Center:** When you want to tweak settings, adjust voice speed, or test voices, double-click the **FluentVoice Pro** desktop icon or right-click the tray to open the modern dark-themed Fluent Control Center.

---

## Highlights & Features

- 🛡️ **Guaranteed Single-Stream Playback (Zero Collisions):** An atomic generation tracker ensures that starting or requesting new speech instantly cancels any in-flight download and stops prior playback. No overlapping voices, ever.
- 📋 **Dedicated Direct Text Reader & Scratchpad:** Full-fledged scratchpad window in the Control Center to paste, review, and read long articles, PDFs, OCR texts, or code notes with live word/char counters and language tags.
- 🌐 **Smart Language Auto-Routing:** Detects 23 languages (English, Hebrew, Arabic, Spanish, French, German, Italian, Portuguese, Russian, Japanese, Chinese, Korean, Hindi, Marathi, Bengali, Tamil, Telugu, Gujarati, Kannada, Malayalam, Thai, Icelandic, Polish) and reads text in another language with your **Preferred Voice** for it (Automation & System). Pick them in one compact **Language ▸ Voice** row (online or offline voices). A voice always keeps its own language, **Multilingual** voices also keep English/Spanish/French/German/Italian/Portuguese/Polish, very short snippets keep your voice, and the **Voice & Speech test always plays the voice you picked**. The Reader status shows when a voice was auto-routed.
- ⏳ **Streaming Playback & Live Status:** Long texts are synthesized in small parts, up to three at a time ahead of playback, so speech starts in a few seconds and continues without pauses. Changing the voice, speed or pitch mid-read continues from the current sentence with the new settings. The Reader shows `Connecting… → 🔊 Speaking — voice • part 2/7 • 1:05 / 3:10 → ✔️ Finished`, with automatic offline fallback if the cloud voice stalls.
- ⬆️ **Built-in Update Checker:** Tray menu **Check for Updates…**, Settings → **Automation & System → Updates** and **About & Developer → Updates**, a green header badge and a release-notes popup. Downloads come straight from GitHub Releases and are **SHA-256 verified**; then **🚀 Install Now** (you confirm) installs and restarts FluentVoice. Git clones are told to `git pull` instead. Once-a-day anonymous check, switchable off. The Microsoft Store version gets its updates from the Store instead (no GitHub check).
- 🧹 **Advanced PDF, OCR & Niqqud Text Sanitizer:** Automatically repairs hyphenated line wraps from PDF copy-pastes, normalizes Unicode (NFKC), strips invisible zero-width and bidirectional markers, and cleans code blocks and markdown.
- 🎛️ **Modern Fluent UI Control Center:** Dark Fluent UI with voices, pitch, **volume**, speed, preferred auto-route voices, tray ensure/restart, and automation.
- ⌨️ **Global Hotkey:** Configurable chord (default `Ctrl+Shift+Space`) toggles speak/stop from any app: it reads the selected text (with nothing selected, what you copied). An optional second hotkey only stops. Settings warns when another app already uses the chord.
- 🔔 **Windows Notifications, your level:** *Important only* (default: voice & setting changes, updates, errors), *All* (also every read and auto-route) or *Off*, from Settings or the tray menu. Toasts are titled **FluentVoice Pro** with the app icon, rate-limited and de-duplicated.
- 🗣️ **80 HD Neural Voices in 22 Languages:** Microsoft Neural voices with a male *and* female option for every language — e.g. `Andrew`, `Ava`, `Christopher`, `Jenny`, `Sonia`, `Ryan`, `Avri`, `Hila`, `Hamed`, `Zariyah`, `Alvaro`, `Elvira`, `Henri`, `Denise`, `Conrad`, `Katja`, `Diego`, `Isabella`, `Antonio`, `Francisca`, `Dmitry`, `Svetlana`, `Keita`, `Nanami`, `Yunxi`, `Xiaoxiao`, `InJoon`, `Madhur`, `Swara`, `Pallavi`, `Premwadee`, `Gunnar`, `Gudrun`, `SunHi` — including US, UK, Australian, Canadian, Irish and Indian English. The **Preview & Test Voice** box switches to a sample sentence in the selected voice's language.
- 🖥️ **Offline HD Voices (Piper & Kokoro), on your PC:** Settings → **Voice Providers** downloads natural voices that work without internet; the text never leaves the computer. **Piper**: 32 voices for English, Spanish, French, German, Italian, Portuguese, Russian, Hebrew, Arabic, Korean, Marathi, Bengali, Telugu, Malayalam, Icelandic and Polish (60–115 MB each). **Kokoro**: one 350 MB pack, 28 very natural voices for English, Spanish, French, Italian, Portuguese and Hindi. Every voice was checked by transcribing its speech back to text. Every download comes from the official source and must match a fixed SHA-256 fingerprint. Each voice shows its licence: ✅ *Free to use* or 🏠 *Personal use only* ([full list](docs/VOICE_LICENSES.md)).
- 🛡️ **Privacy mode — Offline only:** one switch (Voice Providers tab or tray) and no text is ever sent online; each language uses an offline HD or Windows voice. If the online voice is unreachable, reading continues with an offline voice **of the same language**.
- ⚡ **Every Offline Windows Voice:** Lists both classic SAPI5 voices and the modern OneCore voices that Windows language packs install (e.g. George, Susan, Hebrew or Russian packs). The *Install Windows Offline Voices…* button opens Windows Speech settings to add more.
- 📋 **Auto-Read on Copy:** Optional mode that reads newly copied text after an adjustable stability buffer (0.3–1.5 s). Copying the same text again reads it again once the previous reading has finished; copies with no letters or digits, duplicate clipboard updates, **passwords marked private** by the copying app and **text that looks like a password or API key** are skipped (also for the tray click, hotkey and `--clip`), so secrets are never read aloud or sent to the cloud voice; texts are read up to 100,000 characters. Plain text only: formatting, images and files on the clipboard are skipped.
- 🎨 **Redesigned Ultra-Crisp Tray Icon & Dark Menus:** Transparent-background high-contrast neon cyan speaker glyph with native Windows 11 dark context menus and escaped Win32 menu accelerators.
- 🖥️ **Single Unified Desktop Shortcut & Tray Revive:** Desktop launcher opens Control Center and **Close to Tray** / **Ensure Tray** bring the icon back after Exit.
- 🚀 **Start with Windows:** Starts silently at sign-in (no console window) — the installer sets it up, the portable EXE asks once on first launch, and **Settings → Automation & System → Startup & Shortcuts** has the switch. In the Microsoft Store version Windows manages it (Settings → Apps → Startup).
- ✅ **Smoke checklist:** See [`docs/SMOKE_TEST.md`](docs/SMOKE_TEST.md) for a 2-minute release verification path.

---

## Compatibility

| Windows OS | Architecture | Status |
| :--- | :---: | :---: |
| **Windows 11 (24H2 / 23H2 / 22H2 / 21H2)** | x64 / ARM64 | **Validated & Recommended** |
| **Windows 10 (22H2 / 21H2)** | x64 | **Supported** |
| **Python Runtime** | 3.10 – 3.14+ | **Supported** |

---

## Installation

### Microsoft Store (easiest)

<a href="https://apps.microsoft.com/detail/9N293MJ0MD9F?mode=direct"><img src="https://get.microsoft.com/images/en-us%20dark.svg" width="200" alt="Get it from Microsoft"></a>

**[Get FluentVoice Pro from the Microsoft Store](https://apps.microsoft.com/detail/9N293MJ0MD9F)** — free, signed by Microsoft, automatic updates, no Python needed. Or from a terminal:

```powershell
winget install 9N293MJ0MD9F --source msstore
```

### Downloads from GitHub

Two attested download options on **[Releases](https://github.com/nickotmazgin/fluentvoice-pro/releases/latest)** (green GitHub verification stamps when published by Actions):

> The `FluentVoicePro-<ver>-x64.msix` on Releases is the package sent to the Microsoft Store (Microsoft signs it there). To get the Store version, install it from the Store link above.

### Option A — Source ZIP + `install.ps1` (Recommended)

1. Download **`fluentvoice-pro-<ver>-windows.zip`**.
2. Extract the folder.
3. If Windows marks it blocked: right-click → **Properties** → **Unblock** → Apply (or `Unblock-File .\install.ps1`).
4. Right-click **`install.ps1`** → **Run with PowerShell**.

Requires **Python 3.10+** on PATH.

### Option B — Portable EXE ZIP (no Python)

1. Download **`FluentVoicePro-<ver>-portable-win64.zip`**.
2. Extract anywhere.
3. Unblock **`FluentVoicePro.exe`** if needed, then double-click to start the tray daemon.
4. On first launch it asks once: **Start with Windows + add Desktop & Start Menu shortcuts?** Choose **Yes** and it comes back after every reboot, like the installed version.
5. Change it any time in **Settings → Automation & System → Startup & Shortcuts** (Start with Windows switch, Create / Remove Shortcuts). If you move the folder, run `FluentVoicePro.exe` once from the new place and the shortcuts follow it.

SmartScreen / App Control / firewall notes: [`docs/WINDOWS_TRUST.md`](docs/WINDOWS_TRUST.md).

### Option C — Scoop

```powershell
scoop bucket add nickotmazgin https://github.com/nickotmazgin/scoop-bucket
scoop install nickotmazgin/fluentvoicepro
```

Installs the same portable EXE ZIP from Releases (SHA-256 checked) with a Start Menu shortcut and the `fluentvoicepro` command. Update with `scoop update fluentvoicepro`. Bucket: [nickotmazgin/scoop-bucket](https://github.com/nickotmazgin/scoop-bucket).

### Option D — winget

```powershell
winget install NickOtmazgin.FluentVoicePro
```

Installs the same portable EXE ZIP from Releases through the Windows Package Manager (SHA-256 checked) and adds the `fluentvoicepro` command. Update with `winget upgrade NickOtmazgin.FluentVoicePro`. For the signed Microsoft Store version instead, use `winget install 9N293MJ0MD9F --source msstore`.

### From Source / Git

```powershell
git clone https://github.com/nickotmazgin/fluentvoice-pro.git
cd fluentvoice-pro
pip install -r requirements.txt
python -m fluentvoice.installer
```

---

## Quick Start & Triggers

1. **System Tray Icon (Next to Clock):**
   - **Left-Click**: Instant Toggle (Read clipboard / Stop speech immediately).
   - **Right-Click**: Open Direct Text Reader, Settings, switch voices (online, offline HD or Windows), toggle Auto-Read or **Offline Only (Privacy Mode)**, or access developer links.
2. **Global Hotkey:** `Ctrl+Shift+Space` (change under Automation & System).
3. **Desktop Shortcut:**
   - Double-click **`FluentVoice Pro`** to open the Control Center (brings an existing window to the front; revives tray if you previously Exit'ed).
4. **Windows Explorer Context Menu:**
   - Right-click any folder or desktop background $\rightarrow$ **`FluentVoice Pro (Read Aloud)`**.
5. **Command Line (CLI):**
   ```powershell
   fluentvoice "Hello world"      # Speak specific text
   fluentvoice --clip             # Speak current clipboard
   fluentvoice --stop             # Stop speech immediately
   fluentvoice --gui              # Open Settings & Control Center
   fluentvoice --reader           # Open Direct Text Reader scratchpad
   fluentvoice --about            # Open About & Credits window
   fluentvoice --check-update     # Check GitHub for a newer release
   fluentvoice --version          # Print installed version
   ```
6. **Updates:** Right-click tray → **Check for Updates…** (or Settings → Automation & System / About & Developer → Updates). When a new version is out you'll see a toast, a green **⬆ vX available** badge, and a popup with **Download & Verify → Install Now / Release Page / Skip This Version**.

---

## Architecture & Concurrency Model

```text
[ Trigger: Click / Shortcut / Auto-Copy / Direct Text Reader ]
                   │
                   ▼
       [ Atomic Generation Token (Gen ID++) ] ────► Invalidate prior downloads
                   │
                   ▼
   [ Cross-process claim + Hard Audio Purge ] ─► Tray & Settings never talk at once
                   │
                   ▼
     [ Voice engine for this text ]
       • Online HD    Microsoft voices, chunked streaming, 15 s timeout
       • Offline HD   Piper / Kokoro, computed on this PC, no network
       • Windows      SAPI / OneCore voices, on this PC, no network
       Fallback: online → offline HD → Windows (same language)
                   │
                   ▼
    [ Generation / Stop-signal Check ] ─► If superseded: DISCARD
                   │
                   ▼
  [ Named MCI Device Playback ] ──────► "FluentVoiceDevice" + stall watchdog
                   │                     (auto-fallback to offline voice)
                   ▼
  [ Live status → UI ] ───────────────► Connecting… → Speaking part i/n → Finished
```

### Troubleshooting speech

- Status stuck or no audio? Check `%USERPROFILE%\.fluentvoice\speech.log` — every synthesis/playback failure is logged there.
- Run the diagnostic from the repo folder: `python scripts\diag_reader_tts.py` (tests neural latency, MCI playback and offline voices).

---

## Links

- **Microsoft Store:** https://apps.microsoft.com/detail/9N293MJ0MD9F (free; `winget install 9N293MJ0MD9F --source msstore`)
- **Releases:** https://github.com/nickotmazgin/fluentvoice-pro/releases
- **Scoop:** https://github.com/nickotmazgin/scoop-bucket
- **winget:** `winget install NickOtmazgin.FluentVoicePro` ([manifest](https://github.com/microsoft/winget-pkgs/tree/master/manifests/n/NickOtmazgin/FluentVoicePro))
- **Issues:** https://github.com/nickotmazgin/fluentvoice-pro/issues
- **Discussions:** https://github.com/nickotmazgin/fluentvoice-pro/discussions
- **AlternativeTo:** https://alternativeto.net/software/fluentvoice-pro/about/ (reviews and alternatives)
- **Write-up on DEV:** [FluentVoice Pro 1.6.7: limits that protect you from accidents, and a window that stays tidy](https://dev.to/nickotmazgin/fluentvoice-pro-167-limits-that-protect-you-from-accidents-and-a-window-that-stays-tidy-584j)
- **Security:** [`SECURITY.md`](SECURITY.md) · [Report a vulnerability](https://github.com/nickotmazgin/fluentvoice-pro/security/advisories/new)
- **Privacy:** [`PRIVACY.md`](PRIVACY.md)
- **Contributing:** [`CONTRIBUTING.md`](CONTRIBUTING.md)
- **Windows trust / SmartScreen:** [`docs/WINDOWS_TRUST.md`](docs/WINDOWS_TRUST.md)
- **Smoke checklist:** [`docs/SMOKE_TEST.md`](docs/SMOKE_TEST.md)

<a href="https://alternativeto.net/software/fluentvoice-pro/about/?utm_source=badge&utm_medium=referral" target="_blank"><img src="https://alternativeto.net/static/badges/badge-compact-color.svg" alt="FluentVoice Pro | AlternativeTo" width="244" height="79" /></a>

## Other Open-Source Projects by Nick Otmazgin

- [ClipFlow Pro](https://github.com/nickotmazgin/clipflow-pro) — Advanced privacy-safe clipboard history manager for GNOME Shell 45–50 with pin, star, and export features.
- [Comfort Control (EaseHub)](https://github.com/nickotmazgin/comfort-control-easehub) — GNOME Shell panel menu for power, screenshots, updates & utilities.
- [Numeric Clock](https://github.com/nickotmazgin/Linux-Numeric-Date-And-Clock) — DD/MM/YYYY 24-hour top-bar clock with seconds.

---

## Credits & Acknowledgements

FluentVoice Pro is created, designed, maintained, and released by **[Nick Otmazgin](https://github.com/nickotmazgin)** — project administrator and solo maintainer.

- **Developer Email:** `nickotmazgin.dev@gmail.com`
- **Location:** Israel

[![AI assisted — Google Antigravity](https://img.shields.io/badge/AI%20assisted-Google%20Antigravity-4285F4)](https://github.com/google-antigravity)
[![AI assisted — Claude Code](https://img.shields.io/badge/AI%20assisted-Claude%20Code-D97757)](https://claude.com/claude-code)

<table>
  <tbody>
    <tr>
      <td align="center" valign="top" width="25%">
        <a href="https://github.com/nickotmazgin">
          <img src="https://avatars.githubusercontent.com/u/227995249?v=4" width="80px" height="80px" style="border-radius: 50%;" alt="Nick Otmazgin"/>
          <br />
          <sub><b>Nick Otmazgin</b></sub>
        </a>
        <br />
        <sub>Project Creator &amp; Solo Maintainer</sub>
        <br />
        <sub>💻 🎨 📦 🚀 📖</sub>
      </td>
      <td align="center" valign="top" width="25%">
        <a href="https://github.com/google-antigravity">
          <img src="https://avatars.githubusercontent.com/u/242056456?v=4" width="80px" height="80px" style="border-radius: 50%;" alt="Google Antigravity"/>
          <br />
          <sub><b>Google Antigravity</b></sub>
        </a>
        <br />
        <sub>AI Autonomous Engineering Agent</sub>
        <br />
        <sub>🧪 🤖 🔄 🛡️</sub>
      </td>
      <td align="center" valign="top" width="25%">
        <a href="https://github.com/claude">
          <img src="https://avatars.githubusercontent.com/u/81847?v=4" width="80px" height="80px" style="border-radius: 50%;" alt="Claude"/>
          <br />
          <sub><b>Claude (Anthropic)</b></sub>
        </a>
        <br />
        <sub>AI Coding Agent · Claude Code</sub>
        <br />
        <sub>💻 🐛 🚀 🎨</sub>
      </td>
    </tr>
  </tbody>
</table>

Built with pair-programming assistance from AI co-pilots operated under the maintainer's direction, verification, and code review:

- **Cursor Agent** — Audio engine architecture, concurrency design, UI automation, and packaging
- **Google Antigravity** ([@google-antigravity](https://github.com/google-antigravity)) — System integration, Windows desktop testing, and performance profiling
- **Claude** by Anthropic ([@claude](https://github.com/claude), via [Claude Code](https://claude.com/claude-code)) — Streaming Reader + live status, cross-process Stop, update checker, release pipeline, UI fixes, and screenshots / collage (v1.4.17–v1.4.18)

---

## Legal & Trademarks Disclaimer

> **FluentVoice Pro™** is an unregistered trademark claim of **Nick Otmazgin**. The source code is free and open-source under the MIT License; the trademark claim covers the product name/brand only. The portable EXE also bundles open-source components under their own licences (including GPL-3.0 parts of the Piper engine), listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
>
> **Voices and rights, in plain words:**
> - **Microsoft online HD voices** are the voices Microsoft Edge's Read Aloud uses, reached through the open-source [edge-tts](https://github.com/rany2/edge-tts) library. This is **not an official Microsoft service for other apps**: Microsoft may change or stop it at any time (FluentVoice then continues with offline voices). Use it for personal reading. To publish or sell audio, use Microsoft's official paid service, [Azure AI Speech](https://azure.microsoft.com/products/ai-services/text-to-speech).
> - **Windows offline voices** come with Windows and are licensed with it for use on your PC.
> - **Piper and Kokoro offline HD voices** are downloaded by you from their official sources; each keeps the licence of its recordings, shown next to the voice and in [docs/VOICE_LICENSES.md](docs/VOICE_LICENSES.md) (✅ free to use, or 🏠 personal use only).
> - You are responsible for the rights to the text you have read aloud and for how you use any audio you make.
>
> Microsoft, Windows, Windows 11 and Microsoft Edge are trademarks of Microsoft Corporation. FluentVoice Pro™ is an independent open-source project and is **not** affiliated with, sponsored or endorsed by Microsoft Corporation, the Open Home Foundation (Piper), k2-fsa (sherpa-onnx) or the Kokoro authors.

---

## Support & Donations

If you find FluentVoice Pro™ useful, consider supporting continued development and maintenance:

[![PayPal](https://img.shields.io/badge/Donate-PayPal-0070BA?logo=paypal&logoColor=white)](https://www.paypal.com/donate/?hosted_button_id=4HM44VH47LSMW)

---

## License

Released under the **[MIT License](LICENSE)**. Copyright © 2026 Nick Otmazgin.  
**FluentVoice Pro™** — name/brand claim; MIT license applies to the software.

---

**GitHub topics:** `text-to-speech` · `tts` · `windows-11` · `windows-10` · `system-tray` · `read-aloud` · `edge-tts` · `customtkinter` · `accessibility` · `speech-synthesis` · `clipboard-reader` · `open-source`

**Search for:** Windows 11 text to speech tray app, FluentVoice Pro, Edge TTS reader, clipboard read aloud, offline SAPI voices, Fluent Control Center TTS
