# Changelog

All notable changes to **FluentVoice Pro** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Fixed
- Voice & Speech: the help text now lists Polish among the languages Multilingual voices read themselves (true since 1.6.9).

## [1.6.9] - 2026-12-13

### Fixed
- **Offline Piper voices speak in the portable EXE and the Microsoft Store app.** The 1.6.8 build picked up piper-tts 1.9, which moved its pronunciation data (espeak-ng) to a new folder that the build did not include, so Piper voices could not speak there. 1.6.8 was withdrawn before it reached the Store, winget or Scoop. piper-tts is now kept on the tested 1.8 line, and the build stops if the data is missing. Running from source was not affected.

## [1.6.8] - 2026-12-13 [withdrawn]

Withdrawn: its EXE and MSIX lacked Piper's espeak-ng data (fixed in 1.6.9). Its changes ship in 1.6.9.

### Fixed
- **Offline Piper voices download again.** From November 2026 the Piper project retrained many voices and replaced their files, so 19 of the 28 Piper voices (Joe, Alba, Dave, Siwis, Paola, Faber, Denis, Dmitri, Shaul, Kareem and others) failed their SHA-256 check and could not be downloaded. Voices are now fetched from a fixed commit of the voices repository, so they are exactly the files that were checked, and a later change on the server can no longer break them. Voices you already downloaded are not affected.

### Added
- **Polish** ([#94](https://github.com/nickotmazgin/fluentvoice-pro/issues/94), thanks @dopaminka): Marek (male) and Zofia (female) Microsoft online voices, auto-routing for Polish text, and three free offline Piper voices: Gosia (female), Darkman and MC Speech (male), all trained on CC0 recordings. Their speech was transcribed back with Whisper and matches the text. Now 82 online voices in 23 languages and 32 Piper voices. Multilingual voices keep Polish text, as they do for the other Latin-script languages.
- **FluentVoice Pro is in winget.** `winget install NickOtmazgin.FluentVoicePro` installs the portable EXE ZIP (accepted into the Windows Package Manager on 25 November 2026, version 1.6.7). README: new Option D.

## [1.6.7] - 2026-11-08

### Fixed
- **"Speaking…" is readable.** While reading, the Read Aloud and Speak Test Text buttons showed grey text on bright cyan.

### Added
- **Optional: see Auto-Read's text in the Direct Text Reader.** A new switch under Auto-Read on Copy (off by default) shows the copied text in the Reader while the Settings window is open. It only replaces an empty box, the starter text or its own earlier text, so it never overwrites what you typed; private and password-like copies never appear, and the text is not written to disk.
- **Free-space check before downloading an offline voice.** If the drive is too full, FluentVoice says how much is needed and how much is free, and downloads nothing.

### Changed
- **Online voices are protected from request bursts.** All online requests now share one limit (10 every 10 seconds), so copying many texts in a row with Auto-Read on can't trigger Microsoft's "too many requests" (HTTP 429) answer. Normal reading never reaches it; offline voices don't need it.
- **Auto-Read on Copy reads at most 10,000 characters** (about 9 minutes), so an accidental Ctrl+A, Ctrl+C on a long document doesn't start a very long reading. The Reader, tray and hotkey keep the 100,000-character limit.
- **Very large text is handled quickly.** Text far beyond the limit is dropped before cleaning, and the Reader's language label looks at the start of the text, so a 5 MB paste no longer freezes the window for seconds (2.1 s → 0.07 s). The Reader says when it will read only the first 100,000 characters.
- **The Settings window no longer stretches when maximized.** On a wide screen, the header, all five tabs and the footer now stay at a comfortable width (about 1,100 points), centred, instead of spreading the voice picker, sliders, voice rows, Download buttons and settings from one screen edge to the other. Read Aloud and Speak Test Text keep a fixed width (Read Aloud sits next to Stop; Speak Test Text next to Stop Speech), and Check for Updates sits next to its "Updates" title, as plain text without the symbol that was drawn small and out of line. The Speed, Pitch, Volume and Stability buffer sliders keep a fixed width (about 560 points) with their title and value right above the ends, instead of running across the whole card. At the normal window size the layout is unchanged.

## [1.6.6] - 2026-11-07

### Fixed
- **FluentVoice no longer blocks sign-out, shutdown and Store updates.** The tray answered Windows' "may I close you?" question (`WM_QUERYENDSESSION`) with "no", so Windows had to wait and then force it closed. The Microsoft Store counted this as the app hanging (`HANG_QUIESCE`, about 13% of sessions). FluentVoice now says yes, stops speaking and exits cleanly within a fraction of a second when Windows ends the session, closes the app for an update, or asks its window to close.

## [1.6.5] - 2026-10-30

### Fixed
- **Kokoro voices download again** ([#78](https://github.com/nickotmazgin/fluentvoice-pro/issues/78)). On 26 October 2026 sherpa-onnx re-uploaded the Kokoro pack (rebuilt with [sherpa-onnx #4087](https://github.com/k2-fsa/sherpa-onnx/pull/4087)), so its size and SHA-256 changed and FluentVoice refused it ("unexpected size 349886476"). All 377 files inside are byte-for-byte the same as before, including the model, voices and tokens, so FluentVoice now pins the new archive. Kokoro packs you already downloaded keep working.

## [1.6.4] - 2026-10-15

### Fixed
- **Online voices back on Microsoft's original server (edge-tts 7.3.1).** edge-tts 7.3.0 fixed the 2026 "403" outage on Microsoft's classic voice server ([edge-tts #490](https://github.com/rany2/edge-tts/issues/490), closed), so FluentVoice now requires edge-tts 7.3.1 or newer and reads from the classic server again. The 1.6.3 switch to Microsoft's newer server stays as a safety net: it only kicks in if the classic server refuses again.

### Changed
- **Clear message when Microsoft limits requests (HTTP 429).** If Microsoft briefly limits requests after many readings in a few seconds, Test providers now says so in plain language ("Nothing is wrong on this PC; wait a minute, then test again") and lists the offline alternatives, instead of a generic "The online voices failed" error.

## [1.6.3] - 2026-10-12

### Fixed
- **The Microsoft online voices work again.** In 2026 Microsoft's classic voice server started refusing connections (HTTP 403) for many users, for every app built on edge-tts ([edge-tts #490](https://github.com/rany2/edge-tts/issues/490)), and FluentVoice fell back to offline voices. When the classic server refuses, FluentVoice now switches by itself to Microsoft's newer server for the same voices (`api.msedgeservices.com`) and keeps using it for the session. All 80 online voices were tested on it.
- **Chinese, Japanese and Korean text with English names is detected correctly.** A product name like "FluentVoice Pro" in a Chinese sentence made it count as English, because one Chinese character was weighed like one Latin letter; each CJK character now counts like a short word. A test checks that every language's sample sentence is detected as that language.
- **Languages FluentVoice has no voices of its own for** (Dutch, Polish, Turkish, Swedish, Vietnamese, Finnish, Greek and more) are read by a Multilingual voice instead of the selected single-language voice, and Settings (Lang: …) and notifications show the real language name instead of "English". Short snippets (under 6 words) keep the current voice, and text the detector isn't sure about is still treated as English.

### Added
- **Settings → About & Developer → Components & sources:**
  - **Test providers:** a live check of the Microsoft online voices, offline HD voices, Windows voices, tray and hotkeys, audio output and the errors in the tray log from the last 24 hours. Each problem comes with a plain-language diagnosis, what to do, and the alternatives (e.g. no internet vs. a firewall blocking the voice server vs. an outage on Microsoft's side; a hotkey owned by another app; no offline voice for your language).
  - **Verify / repair offline voices:** checks every downloaded Piper / Kokoro file against its pinned SHA-256 and offers to download damaged ones again, only from the official sources.
  - **Components:** the version, licence and source of each component FluentVoice is built from, and **Open log folder**.

## [1.6.2] - 2026-10-10

### Fixed
- **No more silent "reading".** When the online voices failed, Hebrew, Thai, Japanese… text was handed to the English Windows voice (Zira), which says nothing for those scripts, while FluentVoice reported that it had read the text. Now the reading continues only with a voice that can read the text: an offline HD voice of that language, else a Windows voice of that language, else the English Windows voice for Latin-script text. When no voice on the PC can read it, FluentVoice stops and says exactly what to install (Settings → Voice Providers, or Windows Settings → Speech → Add voices).
- **The hotkey reads the selected text, as the README says.** It now copies the selection first (Ctrl+Insert, which is safe in terminals, then Ctrl+C outside terminals); with nothing selected it reads what you copied. Auto-Read on Copy doesn't read that copy a second time. Settings → Global Hotkey has a switch to turn this off.
- **Direct Text Reader: the Change Voice button shows at the default window size.** A long voice name pushed it off the right edge until the window was enlarged; the voice line now wraps instead.
- **Hotkeys without Ctrl / Alt / Shift / Win are refused** (a lone `space` or `r` stopped that key from working in every other app); F1–F24 may still be used alone. Settings says why a chord is refused and suggests one with a modifier.
- **A hotkey taken by another app is reported** with a notification and in Settings (it used to fail silently, only in `tray.log`).
- Notification and Settings messages name the voice that takes over and the reason (online service not responding, voice returned no audio, audio playback problem, offline HD voice failed).

### Added
- **When a voice fails, FluentVoice keeps reading and tells you why:**
  - A part that fails online is tried once more before switching voice (a dropped request is common).
  - When one online voice returns no audio while the service works, another online voice of the same language takes over.
  - When the online service fails, it is paused for 1 minute (then 5, then 15 if it keeps failing), so the next readings start at once with the offline voice instead of waiting for a dead service.
  - The reading switches back to the online voice by itself as soon as the service responds again ("🌐 Online voice is back").
- **Stop hotkey (optional):** a second hotkey that only stops speech (Settings → Global Hotkey → Stop only).
- More hotkey keys: Insert, Delete, Home, End, Page Up / Down, Pause, Backspace and F13–F24.
- The tray's **Local Windows Voices** menu updates when you add a Windows voice (no tray restart needed) and has an **Add Windows voices…** item that opens Windows Settings → Speech.
- 39 new tests.

### Changed
- **Faster start with offline HD voices:** the selected Piper / Kokoro voice is loaded in the background when the tray starts or the voice changes, so the first words don't wait for the model to load (Kokoro: first words after 1.1 s instead of 3.8 s). Their parts now grow gradually (each at most 2.5× the one before), so each part is ready before the previous one ends: a long part right after two short sentences used to leave a 4–5 s pause.
- A connection that opens but sends nothing now fails after 7 seconds instead of 15, so the offline voice takes over sooner.
- Shorter pause between parts: playback checks more often near the end of each part.
- The tray's **Offline HD Voices** menu lists only voices that can speak on this PC (a voice whose speech engine is missing is left out).
- README and the GitHub release notes show the official **Get it from Microsoft** badge and a Microsoft Store link at the top.

## [1.6.1] - 2026-10-09

### Added
- **FluentVoice Pro is in the Microsoft Store:** https://apps.microsoft.com/detail/9N293MJ0MD9F (or `winget install 9N293MJ0MD9F --source msstore`). The README has a Store badge and install option.

### Fixed
- **Store version: Settings no longer shows options it doesn't use.** Found by running the Store package on a real PC:
  - The greyed-out "Start with Windows" switch looked off although Windows starts the app; it is gone (the Open Windows Startup Settings button and the note stay).
  - The "Check for updates automatically (anonymous GitHub request)" switch is gone: the Store version never contacts GitHub.
  - Check for Updates no longer flashes "Checking GitHub…" before opening the Store page.
  - The Updates hint and the "How to Trigger" tips describe the Store version (no desktop or Explorer shortcuts there).
- **Release ZIPs use forward slashes in their file paths, as the ZIP format requires.** `Compress-Archive` in Windows PowerShell 5.1 wrote backslashes, which made winget's local archive scan report a false "malware" result when testing the manifest with `winget install --manifest`. Both ZIPs are now built by `scripts/make_zip.py`.
- 3 new tests (1 for the Store version, 2 for the release ZIPs).

## [1.6.0] - 2026-10-08

### Added
- **Microsoft Store package (MSIX).** Each release now also builds `FluentVoicePro-<version>-x64.msix`, the package submitted to the Microsoft Store (the Store signs it). It is attested and listed in `SHA256SUMS.txt` like the ZIPs.
- In the Store version:
  - **Updates come from the Microsoft Store.** Check for Updates opens the Store page instead of downloading from GitHub.
  - **Start with Windows is managed by Windows.** It is on after the first launch, and you turn it on or off in Settings → Apps → Startup (Settings → Automation & System has a button that opens it).
  - The app appears in the Start menu, so no Desktop / Start Menu shortcuts are created.
  - Clicking FluentVoice Pro in the Start menu while the tray is already running opens Settings.
- `scripts/build_msix.ps1` and `scripts/make_msix_layout.py` build the package from the portable EXE folder; a new **MSIX Build** workflow checks packaging changes on pull requests.

### Notes
- The source ZIP and the portable EXE work exactly as before.

## [1.5.2] - 2026-10-02

### Fixed
- **"Tray restart failed" although the tray restarted.** Restart Tray, Ensure Tray Running, Close to Tray and `fluentvoice --restart-tray` waited only 1.2–2 s for the new tray; right after sign-in or an Explorer restart it can need a few seconds more, so they reported a failure while the tray came up a moment later. They now wait up to 12 s and finish as soon as the tray is up.
- **Ensure Tray Running** no longer freezes the Settings window while the tray starts.
- 1 new test.

## [1.5.1] - 2026-10-02

### Fixed
- **Blurry tray menu at 125% / 150% display scaling.** The tray process was not DPI-aware, so Windows drew its right-click menu at 100% and stretched it like a picture: soft text and icons. The tray is now per-monitor DPI-aware, so the menu (and its submenus) is drawn sharp at your scaling.
- 1 new test.

## [1.5.0] - 2026-10-02

### Added
- **Offline HD voices that run on your PC: Piper and Kokoro.** A new **Settings → Voice Providers** tab lets you download natural voices that work without internet; the text never leaves the computer.
  - **Piper:** 29 voices for English (US / UK), Spanish, French, German, Italian, Portuguese, Russian, Hebrew, Arabic, Korean, Marathi, Bengali, Telugu, Malayalam and Icelandic, 60–115 MB each, downloaded only when you pick one.
  - **Kokoro:** one 350 MB pack with 28 very natural voices for US / UK English, Spanish, French, Italian, Portuguese and Hindi.
  - **Every voice was checked:** its speech was transcribed back to text with an offline speech recogniser (Whisper) and compared with the input. English and the European voices come back word for word; Hebrew, Arabic, Korean, Icelandic and the Indian-language voices are clear but more basic than the Microsoft voices. Kokoro's Japanese voices were left out: they skip kanji.
  - **Licences checked voice by voice** and shown next to each voice: ✅ *Free to use* (public domain, CC0, CC BY, CC BY-SA, Apache-2.0) or 🏠 *Personal use only* (non-commercial recordings, e.g. the Hebrew voice; FluentVoice asks you to confirm before downloading those). Voices from research-only recordings and Kokoro voices named after other companies' voices are left out. Full list: `docs/VOICE_LICENSES.md`.
  - **Verified downloads:** only from the official Piper voice library (Hugging Face) and the official sherpa-onnx release (GitHub), over HTTPS, and every file must match a fixed SHA-256 fingerprint and size, or it is deleted and never used. The Kokoro archive is unpacked with strict checks (nothing outside its folder, no links).
  - Downloaded voices appear in Voice & Speech (in their language), in Preferred Voices, and in a new tray submenu **Offline HD Voices (Piper / Kokoro)**, which updates as soon as a voice is added or removed. **▶ Try** plays a sample; **Remove** frees the space.
- **Privacy mode: "Offline only".** One switch (Voice Providers tab or tray menu) and no text is ever sent to the internet: each language is read by its Preferred Voice if that is offline, else a downloaded offline HD voice, else an installed Windows voice.
- **Smarter fallback:** when the online voice is unreachable, reading continues with an offline HD voice **of the same language** if you downloaded one, then a Windows voice of the same language (before, always Zira, even for Hebrew text). An offline HD voice that fails never falls back to an online voice.
- **Voice Providers tab** explains each provider in plain words: where the text goes, quality, size, and the rights / licence of each one, with links to the voice licences and third-party notices.
- **Licences shipped with the app:** `THIRD_PARTY_NOTICES.md`, the full GPL / LGPL / Apache licence texts in `licenses/`, and `VOICE_LICENSES.md` are in both release ZIPs.

### Changed
- **Preferred Voices** (Automation & System) is one compact row, Language ▸ Voice, with a summary of what you changed and a **↺ Defaults** button, instead of a list of 22 rows.
- Tray menu: the Microsoft voices are labelled **☁ Online HD Voices (Microsoft)**, so it is clear which voices send text online.
- The README's legal section is rewritten in plain words: the online voices are not an official Microsoft service for other apps; for publishing or selling audio use Microsoft's official Azure AI Speech; no "fair use" claim.

### Security
- **Updater:** downloads are accepted only from this repository's GitHub releases; a release without a published SHA-256 is discarded instead of being offered unverified; the ZIP is hashed again right before it is installed; asset and version names are validated; the portable restart command escapes the install path safely (folders with an apostrophe).
- **Single instance per Windows session:** with two people signed in on one PC, the second one's tray could not start. Older trays are still detected during an update.
- `tray.log` now rotates at 256 KB (it grew without limit).
- 23 new tests (offline voices, downloads, archive safety, privacy mode, fallback, updater hardening).

### Notes
- The portable EXE now contains GPL-3.0 components (the Piper engine and eSpeak NG), so the EXE as a whole is distributed under the GPL v3; FluentVoice Pro's own code stays MIT. Details in `THIRD_PARTY_NOTICES.md`.
- Pitch applies to the online voices only; speed and volume work with every voice.
- No offline HD voice yet for Chinese, Japanese, Thai, Tamil, Gujarati or Kannada (they need extra language tools); these keep the online and Windows voices.

## [1.4.28] - 2026-10-01

### Privacy
- **Passwords and keys on the clipboard are never read aloud, and never sent to the cloud voice service.** The HD voices are Microsoft's online voices, so any text they read leaves the PC; secrets must not.
  - **Every way of reading the clipboard is guarded:** the tray click, the global hotkey, the command line (`--clip`) and Auto-Read on Copy. Before, only Auto-Read was.
  - **Marked as private:** skipped when the copying app marks the clipboard as private (password managers that support it, e.g. KeePass, KeePassXC; the same marks Windows clipboard history honours).
  - **Looks like a secret:** also skipped when the text *looks* like one, even if it is not marked: a single string without spaces mixing letters with digits and symbols or case (typical passwords), or a known key / token shape (GitHub, OpenAI-style, Slack, AWS, Google API keys, JWTs, long hex / random tokens). Words, sentences, URLs, e-mail addresses and file paths are never treated as secrets.
  - The tray click and hotkey show "🔒 Skipped private text"; Auto-Read skips silently. To read such text on purpose, paste it into the Direct Text Reader.
- Corrected the v1.4.25 notes: not every password manager marks copied passwords; which ones do varies.

### Added
- **Icelandic:** Gunnar (male) and Gudrun (female) HD voices, auto-route by the Icelandic letters þ and ð (the language detector does not know Icelandic). 80 voices in 22 languages.
- Scottish (English or Gaelic) has no Microsoft voice yet, so it cannot be added.
- 29 new tests.

## [1.4.27] - 2026-10-01

### Fixed
- **Hebrew / Arabic in the Preview & Test box still read backwards in v1.4.26.** The box used CTk's default Roboto font, which has no Hebrew or Arabic letters, so Tk drew each word separately in a fallback font, left to right, and no direction marks could reorder them. The box now uses Segoe UI (like the Direct Text Reader), which has both scripts, so the whole line is laid out right-to-left. Measured on the real window against Windows' own right-to-left layout, Hebrew and Arabic, Preview box and Reader: words now in correct reading order (v1.4.26 was reversed in the Preview box).
- **Direct Text Reader:** Tk draws the line holding the text cursor in two parts, which breaks right-to-left order on that one line while you type. The cursor now moves to the end when the Reader loses focus, so every line displays correctly whenever you are not typing in it.

## [1.4.26] - 2026-10-01

### Fixed
- **Hebrew / Arabic lines that mix in English showed their words in the wrong order** in the Preview & Test box and the Direct Text Reader (e.g. the Hebrew sample with "FluentVoice Pro" in the middle). Tk text boxes always lay text out left-to-right, so right-aligning was not enough; each right-to-left line is now wrapped in invisible Unicode direction marks (RLE … PDF), which are removed before speaking and from the word/character counts. Verified by comparing the Settings window against Windows' own right-to-left text layout.
- Known Tk limitation: in the Direct Text Reader, the one line that holds the blinking text cursor is drawn in two parts around the cursor; it shows correctly again once the cursor leaves that line.

### Notes
- Hebrew **niqqud** is passed to the voice unchanged, and the Hebrew voices use it: pointed words are pronounced as pointed (e.g. סֵפֶר vs סַפָּר). Unpointed text gets the most common reading.
- 4 new tests.

## [1.4.25] - 2026-10-01

### Fixed
- **Auto-Read (and every long reading) went silent after the first few sentences**, then carried on by itself 20–40 s later. After a short first part, the next part was up to 1,800 characters, which the voice service needs ~50 s to prepare while the first part played for only ~18 s. Parts are now smaller (200 → 450 → 700 characters) and up to three are prepared in parallel ahead of playback. Measured on a 4,000-character text: 0.2–0.3 s between parts (was ~30 s).
- **Changing the voice did nothing until FluentVoice was restarted.** Copying the same text again was ignored for good, so the new voice was never heard. Now the same text is read again once the previous reading has finished (and is not restarted while it is still being read).
- **Changing voice, speed or pitch mid-read now applies at once**: the reading continues from the current sentence with the new settings. Volume changes apply to the audio that is playing.
- **Picking a voice in the tray could undo changes made in Settings** (e.g. switch Auto-Read back off): the tray saved an old copy of all settings. The tray and Settings now save only what they changed.
- **Offline voices from Windows language packs (e.g. George, Susan) were sent to the cloud service**, failed, and the offline fallback read with Zira instead. Every offline voice is now recognised as offline.
- **Offline voices reported "finished" instantly** while still talking, so Stop, the speaking state and the tray click did not see them. Fixed.
- **Volume was applied twice** (in the audio and at playback): 50% sounded like 25%.
- The text cleaner no longer removes `_`, `*` and `#` inside words and maths (`snake_case`, `C#`, `2*3` are read as written); Markdown headings, lists, bold/italic and hashtags are still cleaned.

### Added
- **9 more languages, 18 voices (78 voices in 21 languages):** Hindi, Marathi, Bengali, Tamil, Telugu, Gujarati, Kannada, Malayalam and Thai, each with a male and a female HD voice, auto-routing by script, sample sentences and Preferred Voices. Hindi and Marathi (both Devanagari) are told apart by language detection.
- **Flood guard:** very long texts are read up to 100,000 characters (~1.5 h); Auto-Read ignores clipboard copies with no letters or digits and duplicate clipboard updates.
- **Copied passwords are never read aloud:** Auto-Read skips clipboard content that password managers mark as private (where supported, e.g. KeePass, KeePassXC), the same marks Windows clipboard history honours.
- English accent voices are labelled clearly in Settings and the tray: "Indian English", "Irish English", "Australian English", "Canadian English".
- 38 new tests.

## [1.4.24] - 2026-09-28

### Fixed
- **Settings smeared while scrolling.** With a fast mouse wheel or touchpad, the Settings tabs left trails, duplicated headings and half-drawn rows behind. Wheel steps are now combined and applied once per frame, followed by an immediate repaint. Measured on the Automation & System tab: from 2-5% of the page wrong on average (up to 12%) to about 0.1%.
- **Hint text cut off on both sides.** Long hints (Notifications, Preferred Voices, Active Voice) had a fixed 860 px width, which Windows scaling enlarges (1075 px at 125%); they now wrap to their card.
- **Tray icon looked small and soft.** It is now drawn at the exact tray size for your display (16 / 20 / 24 px...) and fills its slot, instead of a 32 px image Windows had to squeeze.
- **The tray icon was forced to "always show" on every start, for every Python tray app.** Now FluentVoice shows its own icon next to the clock once, on first run; after that your choice wins (drag it into the ^ overflow, or Settings > Personalization > Taskbar > Other system tray icons).

### Changed
- **Notifications** have their own card in Automation & System (they were inside Language & Text Cleaning).
- 13 new tests (tray icon size, exact-size icon handle, only-our-entry and first-run-only promotion).

## [1.4.23] - 2026-09-28

### Fixed
- **Toasts could still say "Python" after installing v1.4.22.** The installer created the Start Menu shortcut **FluentVoice Pro** but could not write the app identity into it (the shortcut was opened read-only), and the error was silently ignored. It is now written correctly, and a failure is reported instead of hidden. Run the installer again (or use the portable EXE's setup) to fix an existing install.
- New test: writes the identity onto a real shortcut and reads it back.

## [1.4.22] - 2026-09-28

### Fixed
- **Notifications said "Python".** Windows titled every toast after the Python process. FluentVoice now has its own app identity: the Start Menu shortcut **FluentVoice Pro** carries it, so toasts show "FluentVoice Pro" with the app icon, and Settings groups under its own taskbar icon. The portable EXE also gets version info ("FluentVoice Pro", version, author), so Windows never shows a bare file name.
- **Offline voices from Windows language packs were invisible.** Only the two classic SAPI voices (Zira, Hazel Desktop) were listed, but *Install Windows Offline Voices…* installs modern OneCore voices (e.g. George, Susan, or Hebrew / Russian packs). Both kinds are now listed and speak, labelled like "Windows George (English UK)", and each voice's language is recognised for auto-route.
- **Double-clicking the tray icon started and immediately stopped speech.** A double-click delivers two clicks; clicks within 0.6 s now count once.
- **A second click while the voice was being prepared restarted the reading instead of stopping it.** A read now counts as "speaking" from the moment it starts, across the tray, the hotkey and Settings.

### Changed
- **Notification levels:** *Important only* (new default), *All* and *Off*, in Settings → Automation & System and in the tray menu → **Notifications**. "Important only" keeps voice and setting changes, updates and errors, and drops the per-read "Speaking…", auto-route and "stopped" toasts that could pile up with Auto-Read on Copy. Existing settings carry over: if notifications were off, they stay off.
- **Clearer toasts:** the title names the event (🗣 Voice selected, ⚡ Auto-Read on Copy, ✅ Up to date, 🌐 Offline voice in use…), since the header already shows FluentVoice Pro.
- Start Menu: "FluentVoice Settings" is now **FluentVoice Pro** (opens Settings; also the notification identity).
- 14 new tests (notification levels + migration, offline voice labels and languages, request-in-flight, tray double-click).

## [1.4.21] - 2026-09-26

### Changed
- **Voice picker is now Language ▸ Voice.** The single 60-item dropdown only had tiny scroll arrows. Voice & Speech now has a Language menu (12 languages, plus your offline Windows voices) and a Voice menu listing only that language's voices; the longest, English, has 22 and fits on screen without scrolling. Switching language selects that language's Preferred Voice.

### Fixed
- **Hebrew and Arabic display right-to-left.** The test sentence for Hebrew/Arabic voices is right-aligned, and its wording now keeps punctuation where it displays correctly. The Direct Text Reader right-aligns text it detects as Hebrew or Arabic.

New installs still start with **Andrew Multilingual** and the English test sentence. The test box follows the voice you choose.

## [1.4.20] - 2026-09-26

### Fixed
- **"The test voice is always Andrew."** With a non-English voice selected (e.g. Avri) and English text, auto-route switched to the preferred English voice, so a non-English voice could never be heard in the test box. **Voice & Speech → Speak Test Text now always plays the voice you selected**, and the test sentence switches to that voice's language (Hebrew, Arabic, Russian, Japanese, …) unless you typed your own.
- **Two voices Microsoft retired no longer fail silently.** *Davis* (US) and *William* (Australia) now fell back to the offline voice; saved settings move to *Christopher* and *William Multilingual* automatically.
- **Korean text was treated as English** and **Chinese as Japanese**; both are now detected and routed correctly.
- **Preferred Voices was missing languages** that the voice list and tray already had (Russian, Portuguese).

### Changed
- **Smarter auto-route:**
  - A voice keeps its own language.
  - **Multilingual** voices (Ava, Andrew, Brian, Emma, Vivienne, Remy, Florian, Seraphina, Giuseppe, Thalita, …) also keep English, Spanish, French, German, Italian and Portuguese.
  - Latin-script snippets under 6 words keep your voice, because a language guess on a few words is unreliable.
- **Routing is now visible:**
  - The Reader status says `auto-routed for English text (your voice: Avri)`.
  - The notification names both voices.
  - `speech.log` records `routed_from=`.
- **60 HD neural voices in 12 languages** (was 23 in 10), with a male and a female voice for every language. New: Christopher, Eric, Michelle, Thomas, Libby, Canadian, Irish and Indian English, Zariyah, Shakir, Salma, Elvira, Jorge, Denise, Remy, Vivienne, Antoine, Sylvie, Katja, Florian, Seraphina, Elsa, Giuseppe, Isabella, Francisca, Thalita, Duarte, Raquel, Svetlana, Nanami, Chinese (Yunxi, Xiaoxiao) and Korean (InJoon, Hyunsu, SunHi). All were verified to synthesize.
- **Tray menu:** World HD voices are grouped per language.
- **Preferred Voices card:** covers all 12 languages, with a clear explanation instead of the old "Avri vs Hila" tip.
- **One voice catalog:** `fluentvoice/voices.py` is shared by Settings, the tray, auto-route and the voice test, so they can't drift apart again.
- **Wording fixes:**
  - "Markdown & PDF Text Cleaner" (it was labelled "AI"; the cleaner is rule-based).
  - Factory Reset explains that Startup & Shortcuts aren't touched.
  - "Ensure Tray Running" is named correctly in the tray status.
  - The Explorer right-click entry is marked "installed version".
  - "Local Windows Voices (Offline)" (was "Offline 0ms").
  - The About projects list now matches the real repos.
- **README:** RAM figure measured (~30–60 MB), and the "VBS launcher" and "0ms" wording removed.
- Tests: 10 new (voice catalog, retired-voice migration, East-Asian detection, routing rules).

## [1.4.19] - 2026-09-24

### Added
- **Start with Windows + shortcuts for the portable EXE.** Before, the portable ZIP created nothing, so after a reboot users had to find the EXE again and there was no desktop icon.
  - **First launch** of `FluentVoicePro.exe` asks once: *Start with Windows and add Desktop + Start Menu shortcuts?*
  - **Settings → Automation & System → Startup & Shortcuts** (both editions): *Start FluentVoice Pro with Windows* switch, **Create / Recreate Desktop & Start Menu Shortcuts** and **Remove Shortcuts** buttons, with a status line showing where this copy runs from.
  - **Moved or updated the portable folder?** On the next launch, shortcuts that point at an older `FluentVoicePro.exe` are re-pointed at the current one.
- `fluentvoice/shortcuts.py`: one shared module for Startup, Desktop and Start Menu shortcuts (source install and portable EXE). `install.ps1` now uses it too.
- 7 new unit tests (`tests/test_shortcuts.py`).

### Fixed
- **Uninstall left "FluentVoice Pro Settings" on the desktop right-click menu.** The installer adds three entries but `uninstall.ps1` removed only two.
- **Shortcuts on OneDrive-synced Desktops.** Installer and uninstaller assumed `%USERPROFILE%\Desktop`; both now ask Windows for the real Desktop folder.
- Start with Windows no longer needs the generated `start_fluentvoice_silent.vbs`: the Startup shortcut runs `pythonw` / `FluentVoicePro.exe` directly (no console window either way).

### Changed
- Portable `README-PORTABLE.txt` explains the first-launch prompt, moving the folder, and clean removal.
- README screenshots: 08 retaken on v1.4.19 and new **09 · Portable first launch**; collage is now 3×3 (01–09).

## [1.4.18] - 2026-09-24

### Fixed
- **Read Aloud / Clear buttons showed a wide blank gap after the icon** — the ▶️ / 🗑️ emoji carried an invisible variation selector (U+FE0F) that Tk draws as a wide blank. Removed from every Settings label; icons now sit next to their text at any window size.
- **Settings jumped back to "Voice & Speech" after maximize / restore / resize** — the startup tab was re-applied on every window map event. It is now honoured once; after that the tab you clicked stays selected. Programmatic switches (Change Voice →, tray "About", update popup) go through one helper.
- **Stray "US" / "IL" letters** next to "Lang: English" in the Reader, before "Neural Voices (Hebrew HD)" in the tray menu, and in auto-route toasts — Windows has no flag-emoji glyphs, so regional-indicator pairs rendered as tiny letters. Replaced with plain text / 🎙 / 🌐.

### Changed
- README: new v1.4.18 screenshot gallery (01–08) and 4K collage; Claude (Anthropic, via Claude Code) added to Credits & CONTRIBUTORS.
- `scripts/build_collage.py` — rebuilds the README collage (3840 wide), 1080×1080 social image and 1280×640 GitHub preview from `screenshots/v<version>/`.
- `tests/conftest.py` — tests run against a temporary home folder and never touch the real `~/.fluentvoice`.

## [1.4.17] - 2026-09-24

### Added
- **Check for Updates** — in three places: Settings → **Automation & System → Updates**, Settings → **About & Developer → Updates**, and the tray menu item (turns into **⬆️ Update Available: vX…** when a release is out), Settings → About & Developer → **Updates** card, green header badge, and a popup with release notes and **Download & Verify / Release Page / Skip This Version / Later**. Downloads come from GitHub Releases and are **SHA-256 verified** against GitHub's published asset digest (or `SHA256SUMS.txt`); a mismatch is discarded. After a verified download, **🚀 Install Now** (with confirmation) extracts the ZIP next to your current copy (zip-slip safe) and runs `install.ps1` — or relaunches the new portable EXE. Git checkouts are detected and told to `git pull` instead. Once-a-day anonymous check, toggle in Settings (documented in `PRIVACY.md`).
- CLI: `fluentvoice --check-update`, `fluentvoice --version`.
- **Live speech status** in Direct Text Reader and the Voice test box: `Connecting… Ns` → `🔊 Speaking — <voice> • part i/n • m:ss / m:ss` → `✔️ Finished` (or fallback / error with the reason). Read Aloud shows `Working… / Speaking…` while active.
- `~/.fluentvoice/speech.log` (rotating) — synthesis/playback errors are logged instead of swallowed.
- `scripts/diag_reader_tts.py` — one-command diagnostic for edge-tts latency, MCI playback and offline voices.
- Release pipeline: `SHA256SUMS.txt` asset (attested), tag↔version guard, `gh attestation verify` gate before publishing; CI matrix on Python 3.10 / 3.12 / 3.14 with compile + version-consistency checks.
- 29 new unit tests (streaming, fallback, timeouts, cross-process stop, toggle, updater, checksum verification).

### Fixed
- **Direct Text Reader stuck on "Synthesizing voice… Connecting to neural engine…"** — status only changed after the whole text finished playing, and long texts were synthesized in one piece before any audio. Speech now streams in chunks (first audio ≈ 1–2 s).
- **No more silent hangs** — 15 s no-response timeout on neural synthesis and an MCI stall watchdog; both fall back to the offline voice for the *remaining* text.
- **Tray ↔ Settings audio collisions** — both processes wrote `speech_gen_1.mp3` into the same cache and could lock/overwrite/delete each other's audio. Files are now unique per process + request, written atomically, and stale leftovers are cleaned.
- **Stop now works across processes** — Settings Stop / Emergency Stop silence tray Auto-Read; Read Aloud cuts any other FluentVoice voice; Start Menu **Emergency Stop** (`--stop`) finally stops the tray's speech.
- **Start Menu / taskbar "Toggle Speak Stop" was silent** — the short-lived CLI process exited immediately and killed its own speech thread. `--toggle` now speaks in the foreground, or stops if any FluentVoice process is talking.
- **Portable EXE: Settings / Reader / About never opened** — relaunch arguments (`-m fluentvoice.cli --gui`) were ignored by the frozen launcher, which started a second tray and exited. Arguments are now dispatched.
- **Reader showed "Lang: Universal" for English** and other Latin languages — language label map now covers English, Spanish, French, German, Italian, Portuguese, Russian.
- Reader typing lag on long texts (language detection on every keystroke) — debounced.
- Voice labels/checkmarks could match the wrong voice via substring matching — exact match first.
- Tray single-instance check read `GetLastError` unreliably (possible duplicate tray) — now uses `use_last_error`.
- Re-enabling Auto-Read on Copy immediately read whatever was already on the clipboard.
- Auto-Read thread captured the clipboard text by late-binding lambda (could speak the wrong text).
- Hotkey thread re-read `config.json` ~20×/second — throttled to every 2 s; failed hotkey registration is now logged.
- Tray toasts ignored the Settings notification switch until restart.
- **config.json could be read half-written** (tray and Settings both write it; sliders save on every tick) and silently fall back to defaults — saves are now atomic (temp file + replace, with Windows lock retry).
- Invalid global hotkeys were saved silently and never registered — now validated with an inline error.
- `uninstall.ps1` killed **every** `pythonw.exe` on the machine — now only FluentVoice processes; also removes Start Menu folder and taskbar shortcut.
- `install.ps1`: runs from its own folder, checks Python 3.10+, stops an old FluentVoice tray before upgrading, prints installed version.

### Changed
- README (streaming status, updates, troubleshooting, architecture), `SECURITY.md` (how to verify downloads), `PRIVACY.md` (update check), `docs/SMOKE_TEST.md` (v1.4.17 checks), `.gitignore` (local captures, generated VBS, dist).

---

## [1.4.16] - 2026-09-11

### Changed
- **Active Voice Profile layout**: Clear hierarchy — title → full-width dropdown → one readable tip → secondary Offline Voices action (no competing header/button row).

---

## [1.4.15] - 2026-09-11

### Fixed
- **Stop / Emergency Stop**: Hard-stop now bumps the speech generation counter and purges the live shared SAPI voice, so Direct Text Reader Stop and Settings Emergency Stop actually halt neural MCI playback and offline speech mid-utterance.
- **Settings tab contrast**: Unselected tabs use light readable text (no more near-black dormant labels on dark pills).

### Changed
- **Notifications tact**: Rate-limit / dedupe toasts; drop the redundant “Synthesizing…” toast (UI status already covers it).
- **Offline Voices button**: Renamed/clarified — opens Windows Speech settings so installed OneCore/SAPI packs appear under Local Windows Voices (does not add Edge neural voices).

### Added
- Extra neural voices: Aria, Davis, Australian William/Natasha, Portuguese Antonio, Russian Dmitry; auto-route prefers Portuguese and Cyrillic/Russian when detected.

---

## [1.4.14] - 2026-09-10

### Fixed
- **Speech modulation reset**: Also clears the legacy `rate` config string to `+0%` so reset is fully consistent with defaults.

### Added
- **Restore Factory Settings**: About & Developer → Advanced button (with confirmation) restores all settings to factory defaults and reloads the Control Center. Not added to the tray menu.

---

## [1.4.13] - 2026-09-10

### Fixed
- **Settings footer collision**: Emergency Stop / Close to Tray sit on their own row above a clear horizontal divider; status + auto-save stack on the left underneath so text never sits beside or under the buttons.

---

## [1.4.12] - 2026-09-10

### Fixed
- **Settings footer collision**: Moved Emergency Stop / Close to Tray onto their own row above a horizontal divider; status + auto-save sit on a separate line underneath so text can never crowd the buttons.

---

## [1.4.11] - 2026-09-10

### Fixed
- **Settings footer layout**: Status + auto-save now stack on the left with a clear vertical divider before Emergency Stop / Close to Tray, so long status strings never collide with the buttons.

---

## [1.4.10] - 2026-09-10

### Fixed
- **Settings footer spacing**: Separated status/auto-save text from Emergency Stop with a vertical divider and dedicated left/right layout so messages never crowd the action buttons.

---

## [1.4.9] - 2026-09-10

### Changed
- **One desktop icon only**: Removed the separate Desktop "Emergency Stop" shortcut. Stop controls belong in the Settings UI (and optional Start Menu failsafes), not as a second app icon on the desktop.

### Added
- **Settings footer Emergency Stop**: Always-visible **Emergency Stop** button on every Settings tab for instant speech halt without the tray icon.

---

## [1.4.8] - 2026-09-10

### Fixed
- **System tray visibility**: Stopped `EnumWindows`/`SetWindowTheme` from mutating pystray notification HWNDs (caused silent tray disappearance under `pythonw`).
- **Honest tray diagnostics**: Startup now logs HWND + visibility, promotes notify-icon entries to always-show, and opens Settings as a failsafe if registration cannot be confirmed.
- **Multi-resolution tray icon**: Packaged crisp 16/24/32/48/64 RGBA frames for Windows 11 DPI scaling.

### Added
- **Emergency failsafe shortcuts**: Desktop + Start Menu entries for Settings, Emergency Stop Speech, Direct Text Reader, Toggle Speak/Stop, and Restart Tray (`fluentvoice --restart-tray`).
- **CLI `--restart-tray`**: Restarts the tray daemon cleanly when the icon is missing or stuck.

---

## [1.4.7] - 2026-09-10

### Fixed
- **Setuptools Flat-Layout Package Discovery**: Added `[tool.setuptools.packages.find]` to `pyproject.toml` so `pip install -e .` and `pip install .` succeed without flat-layout package ambiguity errors.
- **Global CLI Entry Point Registration**: Updated `install.ps1` to register `fluentvoice` in Python `Scripts` automatically via `pip install -e . --no-deps`.
- **Complete Clipboard Immunity**: Inherits the critical clipboard lock fix, zero-lock Win32 sequence monitoring (`GetClipboardSequenceNumber`), and SAPI `CoInitialize` COM threading safety from v1.4.6.

---

## [1.4.6] - 2026-09-10

### Fixed
- **Critical Clipboard Lock Bug**: Fixed unhandled format exceptions in `core.get_clipboard_text()` when non-text data (screenshots, images, files, or binary) was copied. Added format pre-checks (`CF_UNICODETEXT` / `CF_TEXT`), 5-stage retry backoff, and guaranteed unlock via a `try ... finally: CloseClipboard()` block. This permanently resolves system-wide clipboard lockups and empty Windows Clipboard History (`Win + V`) issues.
- **Zero-Lock Clipboard Sequence Monitoring**: Replaced aggressive polling in `tray.clipboard_monitor_loop()` with native Win32 `user32.GetClipboardSequenceNumber()`. The daemon now checks a lightweight kernel counter without acquiring clipboard locks or causing contention with user copy operations.
- **Config Disk I/O Throttling**: Cached configuration in tray monitoring loop with a 2-second heartbeat instead of reading `config.json` from disk every 500ms.
- **COM Apartment Threading**: Added `pythoncom.CoInitialize()` before SAPI `SpVoice` initialization and playback in worker threads, preventing `0x800401F0` (`CO_E_NOTINITIALIZED`) exceptions.

### Added
- **Clipboard Safety Unit Tests**: Added `tests/test_clipboard.py` covering Unicode text readback, empty clipboard handling, non-text safety, and verifying zero lock leaks across threads.

---

## [1.4.5] - 2026-09-09

### Fixed
- **Source ZIP packaging**: include `SECURITY.md`, `PRIVACY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, and `SUPPORT.md` in `scripts/create-release-zips.ps1` (missed in v1.4.4).

---

## [1.4.4] - 2026-09-09

### Docs / Packaging
- **Release ZIP includes** community & trust docs (`SECURITY.md`, `PRIVACY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, SUPPORT — fully wired in **1.4.5** packager).
- **Contain-fit social preview** (1280×640) so the collage is fully visible in GitHub OG / link cards (no side crop).
- **Repo hardening**: release immutability, CodeQL default setup, Dependabot malware + grouped updates, branch/tag rulesets, Actions bumps (`checkout`/`setup-python`/`attest-build-provenance`).

### Note
- No intentional app/runtime behavior changes vs **1.4.3** — this is a packaging + trust/docs release. Portable EXE is rebuilt + re-attested for the new tag.

---

## [1.4.3] - 2026-09-09

### Docs
- **HD screenshots + collage** under `screenshots/v1.4.3/` (Settings tabs, Automation bottom, dark tray menu, tray/desktop icons) with a peer-style README Screenshots gallery.
- **Windows trust guide** (`docs/WINDOWS_TRUST.md`) — SmartScreen Unblock, App Control, firewall (outbound HTTPS only), attestation vs Authenticode.
- **Release packaging**: attested source ZIP + portable PyInstaller ZIP (`scripts/create-release-zips.ps1`, Actions `release-publish.yml`).
- **Community / trust parity** with sibling repos: `SECURITY.md`, `PRIVACY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `.github/FUNDING.yml`, issue/PR templates, SUPPORT, CODEOWNERS, Dependabot (pip + Actions).

### Fixed
- **Blank Settings tabs**: CustomTkinter `CTkTabview.set()` races a delayed `grid_forget`; Settings now re-grids the active tab after map (Voice/Automation content no longer empty on first open).
- **Close to Tray after Exit**: Desktop/Settings no longer leaves you without a tray icon. Opening Settings (or clicking **Close to Tray**) now **ensures the tray daemon is running**.
- **Tray dark menus (session flake)**: Re-applies ForceDark + FlushMenuThemes periodically and sets immersive dark mode on process windows for stronger hover contrast.

### Added
- **Ensure Tray / Restart Tray** controls on Automation & System (plus tray status indicator).
- **Global hotkey** (default `Ctrl+Shift+Space`; configurable; Win+Shift+S avoided — reserved by Snipping Tool).
- **Volume slider** in Voice & Speech (wired to neural MCI + edge-tts + offline SAPI).
- **Spanish / French / German / Italian auto-route** (langdetect + heuristic fallback) — no longer dumps all Latin text to English voice.
- **Per-language preferred voices** (e.g. Avri vs Hila, Alvaro vs Dalia).
- **Unit tests** for text cleaner + language detect (`tests/`).
- **PyInstaller script** (`scripts/build_exe.ps1`) for a single packaged app folder.
- **Smoke-test checklist** (`docs/SMOKE_TEST.md`) for release verification.
- **CI validate workflow** + **release attestations** (Sigstore / green GitHub Release stamps).

---

## [1.4.2] - 2026-09-09

### Fixed
- **Tray menu dark theme & hover contrast**: Restored real `uxtheme` ordinal dark-mode APIs (`SetPreferredAppMode` / `FlushMenuThemes`). Fixes white menus with barely-visible khaki/beige hover highlights.
- **Voice dropdown proportions**: Active Voice Profile control uses a fixed coherent width with a cyan chevron accent (no more full-bleed cyan bar + narrower popup mismatch).
- **Offline Voices button responsiveness**: Opens `ms-settings:speech` asynchronously with instant "Opening…" feedback (no more stuck `os.system` feel).

### Added
- **Direct Text Reader voice awareness**: Shows the active reading voice + Smart auto-route state, with a **Change Voice →** button that jumps to Voice & Speech.

---

## [1.4.1] - 2026-09-09

### Fixed
- **Markdown Cleaner Toggle Actually Applied**: `clean_markdown` setting is now respected in `speak_text()` (was saved in Settings but previously ignored during speech).
- **Offline Speak Toggle Reliability**: Offline SAPI now uses synchronous speak so `_is_speaking` stays accurate; tray click-to-stop works during offline playback.
- **Smart Auto-Route + Offline Engine Conflict**: Language auto-routing now forces neural engine when switching to Hebrew/Arabic/Japanese voices (no longer tries to feed neural voice IDs into offline SAPI).
- **Language Mismatch Notices**: When auto-routing is off, mismatch toasts cover Hebrew, Arabic, and CJK (not only Hebrew).
- **GUI Thread Safety**: Direct Text Reader and Test Voice status labels update via `after(0, ...)` from worker threads (avoids intermittent CustomTkinter/Tk crashes).
- **Tray Tab Switching**: Opening Direct Text Reader / Settings / About while the Control Center is already open now switches to the requested tab instead of only focusing the window.
- **README Stale Installer References**: Removed outdated `v1.1.0` ZIP name and dual-desktop-shortcut instructions; documented `--reader`.

---

## [1.4.0] - 2026-09-08

### Added
- **Dedicated Direct Text Reader & Scratchpad Window**:
  - Full-featured multi-line text scratchpad integrated directly into the Control Center with a dedicated **Direct Text Reader** tab.
  - Quick action toolbar: **📋 Paste Clipboard**, **🗑️ Clear**, **▶️ Read Aloud**, and **⏹️ Stop**.
  - Real-time text analytics: displays live word count, character count, and automatically detects text language (Hebrew 🇮🇱, Arabic 🇸🇦, Japanese/CJK 🇯🇵, English/Latin 🌐).
  - 1-Click System Tray shortcut: **📋 Direct Text Reader...** opens directly to the scratchpad.
  - CLI flag `--reader` / `-r` for direct shell and script access.
- **Immediate Synthesis Queue & Preparation Feedback**:
  - Solved user waiting ambiguity during neural audio synthesis (~2–6s remote generation):
  - Sends immediate notification `⏳ Synthesizing speech: "<snippet>"` the instant speech is requested so users know processing has started.
  - Transitions to `🔊 Speaking: "<snippet>"` as soon as playback commences.
  - Real-time status in GUI: shows `⏳ Synthesizing voice... Connecting to neural engine...` followed by `✔️ Speech playback active (Zero Collisions)`.
- **Smart Language Detection & Voice Auto-Routing**:
  - Automatic character script analysis detects when copied or pasted text is Hebrew, Arabic, Japanese/CJK, or English/Latin.
  - When enabled, automatically routes Hebrew text to `Avri (Hebrew HD)` (`he-IL-AvriNeural`) or other native models without requiring manual voice switching.
  - Displays language routing notifications (e.g. `🇮🇱 Hebrew detected: Auto-routed to Avri (Hebrew HD)`).
  - Can be toggled on/off in **Settings -> Automation & System** (`Smart Language Auto-Routing`).
  - Provides language mismatch warning toasts when auto-routing is disabled.
- **Advanced Text & Character Sanitizer (PDF, OCR, Hebrew Niqqud, Unicodes, Code)**:
  - Unicode NFKC normalization: cleans composite glyphs, full-width characters, and ligatures.
  - Strips invisible zero-width characters (`\u200B-\u200D`, `\uFEFF`, soft hyphens `\u00AD`) and bidirectional markers (`\u200E`, `\u200F`, `\u202A-\u202E`).
  - Strips non-printable control characters that could crash SAPI COM objects or cause silent audio gaps.
  - Heuristic repair for broken PDF and OCR hyphenated line breaks (`inter-\nnational` -> `international`).
  - Merges soft line wraps from PDFs into smooth conversational sentences.
  - Replaces raw web links (`https://...`) with spoken domain names (`link to domain.com`).
  - Translates bullet points and unicode symbols into natural conversational pauses.
  - Safely handles Hebrew Niqqud (vowels) without corrupting text stream.
- **Configurable Auto-Read Stability Buffer Slider**:
  - Added user control over clipboard debounce delay (0.3s to 1.5s, default 0.6s) in **Settings -> Automation & System**.

### Fixed
- **Win32 Menu Mnemonic Escaping (Double-Space Glitch)**:
  - Fixed Win32 menu accelerator ampersand stripping: replaced single `&` with escaped `&&` in `pystray` menu definitions, restoring crisp literal ampersands and eliminating double-space gaps (`⚙️ Settings && Control Center...`, `ℹ️ About && Credits...`, `💖 Donate && Support...`, `🌐 GitHub Repository && Docs...`).
- **Universal Welcoming Preview Greeting**:
  - Replaced personalized `"Hello Nick"` placeholder with universal friendly greeting: `"Welcome to FluentVoice Pro! High-definition natural speech synthesis is active."`
- **Repository Asset Cleanup**:
  - Removed outdated screenshot images from the repository and cleaned `README.md` image references.

---

## [1.3.1] - 2026-09-08

### Added
- **Single-Instance Settings Window Focus (Duplicate Stacking Prevention)**:
  - Fixed duplicate window bug: clicking the desktop icon or tray menu when Settings is already open now restores and brings the existing window to the foreground instantly with zero duplicate windows.
- **Voice Pitch & Tone Modulation Slider (`-40Hz` to `+40Hz`)**:
  - Fine-tune vocal pitch between deeper and higher tones in real-time.
  - Added a 1-click **↺ Reset Speed & Pitch to Defaults** button (Speed: 1.0x, Pitch: +0Hz).
- **Instant Auto-Save Visual Indicator**:
  - Live feedback in the Settings footer: shows `✓ Settings Saved` on any change, confirming immediate persistence to `config.json`.
- **Integrated Bug Reporting & Feedback Channels**:
  - Added direct **🐛 Report Bug / Feedback** button in the Settings window and **🐛 Report an Issue / Feedback...** in the tray menu.
  - Added GitHub Issue templates (`bug_report.md`, `feature_request.md`, `config.yml`).
- **Multi-Resolution Icon Layers (16px to 256px)**:
  - Re-encoded `icon.ico` and `tray_icon.ico` with full 8-layer embedded resolutions (16, 20, 24, 32, 48, 64, 128, 256) for crisp rendering across all Windows DPI scaling factors.

---

## [1.3.0] - 2026-09-08

### Added
- **Native Windows Toast & Popup Notification System**:
  - Live toast / balloon alerts for key actions: Auto-Read on Copy (Enabled/Disabled), voice switching with voice name, active speech playback with text snippet preview, and instant playback stop.
  - Full user toggle switch in **Settings -> Automation & System**: easily turn Windows notifications on or off.
  - **1-Click System Tray Toggle**: Added `🔔 Windows Notifications` directly into the tray context menu for instant access.
- **Intelligent Speech Synthesis Error Handling & Network Notices**:
  - Automatically notifies the user if cloud neural speech is unreachable, gracefully falling back to local Windows offline voices.
  - Informs the user with an actionable alert if no local offline voices are installed on the system.
  - Added live synthesis status indicators (`Ready`, `Synthesizing...`, `Playback Active`, `Fallback Active`, `Error`) directly in the Settings GUI preview sandbox.
- **Dynamic Local Offline Voice Detection**:
  - Automatically queries and enumerates all installed Windows SAPI5 / OneCore speech voices directly from the OS.
  - Automatically adapts if the user installs new voice packs without requiring code edits or app updates.
  - Added direct quick-access button: **"Add / Download More Offline Voices (Windows Settings)"** which opens `ms-settings:speech` directly.
- **Expanded World Languages HD Neural Catalog**:
  - Added top international languages: Spanish (`Alvaro`, `Dalia`), French (`Henri`), German (`Conrad`), Italian (`Diego`), Arabic (`Hamed`), and Japanese (`Keita`), alongside US/UK English and Hebrew.
- **Refined Windows 11 Fluent UI Styling & Mica Hover Effects**:
  - Polished `CTkTabview` segmented buttons with custom deep-slate background and bright cyan active highlights.
  - Updated developer profile bio to feature Windows 11 & Win32 systems engineering alongside Linux Kernel & GNOME development.
- **Single Desktop Shortcut Enforcement & Shell Cache Flush**:
  - Purged all redundant shortcuts (`Read Aloud.lnk`, `FluentVoice Settings.lnk`).
  - Added automated Windows Shell change notification (`SHChangeNotify`) to instantly flush Explorer's desktop icon cache.
- **Automated Security & Dependabot Integration**:
  - Added `.github/dependabot.yml` for automated weekly pip dependency monitoring and security alerts.
  - Enabled GitHub Dependabot vulnerability alerts on the repository.

---

## [1.2.0] - 2026-09-08

### Added
- **Native Windows 11 Dark Mode Menus (`uxtheme[135]` ForceDark)**:
  - Enabled immersive dark mode across all Win32 context menus and popups.
  - Replaced the low-contrast khaki/beige hover highlight with clean dark slate backgrounds and crisp high-contrast selection.
- **Subprocess Settings & About Dispatcher**:
  - Tray menu options now spawn the Settings GUI and Developer Profile via an isolated `subprocess.Popen` call.
  - Eliminates Tkinter thread lockups and guarantees the Control Center opens instantly on top.
- **Single Unified Desktop Icon**:
  - Consolidated desktop shortcuts into a single official **`FluentVoice Pro`** shortcut.
  - Double-clicking opens the full Voice & Speech Control Center.
- **Expanded Multilingual Voice Library (English, Hebrew & Offline)**:
  - Added studio-grade English neural voices (`Jenny`, `Guy`, `Ryan`, `Sonia`).
  - Added native Hebrew neural voices (`Avri`, `Hila`) for fluent Hebrew speech synthesis.
  - Preserved instant 0ms offline local Windows voices (`Zira`, `Hazel`) for network fail-safe operation.
- **Windows 11 Immersive Dark Title Bar**:
  - Injected `DWMWA_USE_IMMERSIVE_DARK_MODE` and caption color (`#101622`) to eliminate the bright green system title bar accent.
- **Real-Time Speech Speed Synchronization**:
  - GUI speed slider dynamically calculates `rate="+X%"` / `rate="-X%"` and binds directly into the Edge TTS engine.

---

## [1.1.0] - 2026-09-08

### Added
- **Windows 11 Fluent Settings & Control Center GUI (`fluentvoice.gui`)**:
  - Dark-mode interface built with CustomTkinter.
  - Interactive voice profile dropdown selector.
  - Speech speed / pace slider (0.6x to 1.6x) with real-time feedback.
  - Voice test sandbox with live synthesis testing and stop controls.
  - Automation toggles for "Auto-Read on Copy" and "AI Markdown Cleaner".
  - Dedicated "About & Developer" tab with maintainer credits, email, open-source portfolio, and direct PayPal support button.
- **Redesigned Ultra-Crisp Tray Icon**:
  - Re-engineered system tray icon (`tray_icon.png` / `tray_icon.ico`) with transparent background and high-contrast neon cyan glyph.
  - Completely eliminates the clamped/wrinkled margins at 16x16, 20x20, 24x24, and 32x32 system tray scales.
- **Dedicated Desktop Shortcuts**:
  - `FluentVoice Pro.lnk`: 1-Click Speak / Stop toggle.
  - `FluentVoice Settings.lnk`: Instant launch of the Fluent Control Center GUI.
- **Enhanced System Tray Context Menu**:
  - Added direct links to Settings & Control Center, About & Developer Credits, PayPal Donation, and GitHub Repository.
  - Re-organized submenus for Neural voices and Offline local voices.
- **Dual CLI Dispatcher**:
  - `fluentvoice --gui` opens the Control Center directly.
  - `fluentvoice --about` opens the developer profile and credits directly.

---

## [1.0.0] - 2026-09-08

### Added
- **Single-Stream Audio Engine**: Atomic generation tracking (`current_generation_id`) to completely eliminate overlapping or colliding voices during rapid triggers.
- **Ultra HD Neural Voice Engine**: High-definition cloud neural voices (`Andrew`, `Ava`, `Brian`, `Emma`) with lifelike pacing and cadence.
- **Instant Offline Windows SAPI/OneCore Engine**: Automatic fallback to local native voices (`Zira`, `Hazel`) for 0ms response latency without internet connection.
- **AI & Markdown Cleaner**: Intelligent filter stripping code blocks (` ``` `), backticks, links, headers, and asterisks for smooth reading.
- **Windows 11 Fluent Tray Suite**: Modern system tray daemon with single-instance mutex (`NickOtmazgin_FluentVoicePro_SingleInstance_Mutex`), left-click toggle, voice switcher, and auto-read on copy.
- **Debounced Clipboard Watcher**: Smart 0.8s debounce monitor to prevent duplicate triggers while copying.
- **One-Click Installation**: Automated installer script (`install.ps1`) for desktop shortcuts, taskbar pinning, startup persistence, and explorer context menus.
- **Modern 2026 Visual Identity**: Custom Fluent squircle icon in cyber cyan and dark mica gradient.
