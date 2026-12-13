"""FluentVoice Pro - Command Line & GUI Dispatcher Interface
Author: Nick Otmazgin
"""

import sys
import argparse
from . import core

SELF_TEST_VOICE = "piper:en_US-joe-medium"


def self_test(out_wav: str, voice: str, text: str) -> int:
    """Speak `text` with an installed offline voice into `out_wav` (no audio device needed).
    Exit code: 0 = audio written, 1 = synthesis failed (details in `out_wav`.err),
    2 = the voice is not an installed offline voice. The packaged EXE has no console,
    so the result is reported only through the exit code and the .err file."""
    import traceback
    import wave
    from . import localtts
    try:
        if not localtts.is_local(voice) or not localtts.is_installed(voice):
            return 2
        localtts.synthesize_to_wav(text, voice, out_wav)
        with wave.open(out_wav, "rb") as w:
            seconds = w.getnframes() / float(w.getframerate() or 1)
        if seconds < 0.3:
            raise RuntimeError(f"audio too short: {seconds:.2f} s")
        return 0
    except Exception:
        with open(out_wav + ".err", "w", encoding="utf-8") as f:
            f.write(traceback.format_exc())
        return 1


def main():
    parser = argparse.ArgumentParser(
        prog="fluentvoice",
        description="FluentVoice Pro: Modern Text-to-Speech & Voice Reader for Windows 11/10"
    )
    parser.add_argument("text", nargs="*", help="Text to speak aloud or tab name for GUI")
    parser.add_argument("--clip", "-c", action="store_true", help="Read current clipboard text")
    parser.add_argument("--stop", "-s", action="store_true", help="Stop any active speech immediately")
    parser.add_argument("--toggle", "-t", action="store_true", help="Toggle speak or stop (Default)")
    parser.add_argument("--gui", "-g", action="store_true", help="Open FluentVoice Pro Settings & Control Center")
    parser.add_argument("--reader", "-r", action="store_true", help="Open Direct Text Reader scratchpad window")
    parser.add_argument("--about", "-a", action="store_true", help="Open About & Developer Credits window")
    parser.add_argument(
        "--restart-tray",
        action="store_true",
        help="Restart the FluentVoice system tray daemon (failsafe if icon disappears)",
    )

    parser.add_argument("--check-update", action="store_true", help="Check GitHub for a newer FluentVoice Pro release")
    parser.add_argument("--version", "-V", action="store_true", help="Print the installed version")
    # Build check (CI): synthesize with an installed offline voice into a WAV, no playback.
    parser.add_argument("--self-test", metavar="WAV", help=argparse.SUPPRESS)
    parser.add_argument("--voice", help=argparse.SUPPRESS)

    args = parser.parse_args()

    if args.self_test:
        sys.exit(self_test(args.self_test, args.voice or SELF_TEST_VOICE,
                           " ".join(args.text) or "FluentVoice Pro self test."))

    if args.restart_tray:
        from .lifecycle import request_tray_restart
        ok = request_tray_restart()
        print("FluentVoice tray restarted." if ok else "FluentVoice tray restart failed.")
        sys.exit(0 if ok else 1)

    if args.reader or args.gui or args.about:
        # Desktop / Settings must resurrect the tray if user previously Exit'ed it.
        try:
            from .lifecycle import ensure_tray_running
            ensure_tray_running()
        except Exception:
            pass

    if args.reader:
        from .gui import open_settings_window
        open_settings_window(tab="Direct Text Reader")
        return

    if args.gui:
        tab_name = " ".join(args.text) if args.text else "Voice & Speech"
        from .gui import open_settings_window
        open_settings_window(tab=tab_name)
        return

    if args.about:
        from .gui import open_settings_window
        open_settings_window(tab="About & Developer")
        return

    if args.stop:
        core.stop_all_playback()
        return

    if args.clip:
        text, private = core.clipboard_text_or_private()
        if private:
            print(core.PRIVATE_SKIP_MESSAGE)
            return
        core.speak_text(text)
        return

    if args.text:
        text = " ".join(args.text)
        core.speak_text(text)
        return

    if args.check_update:
        from . import updater
        res = updater.check_for_update(force=True)
        st = res.get("status")
        if st == "update":
            print(f"Update available: v{res['latest']} (you have v{res['current']})\n{res['url']}")
        elif st == "current":
            print(f"FluentVoice Pro v{res['current']} is up to date.")
        elif st == "store":
            print(f"FluentVoice Pro v{res['current']} (Microsoft Store): updates come from the Store.\n{res['url']}")
        else:
            print(f"Update check failed: {res.get('message', st)}")
        return

    if args.version:
        from . import __version__
        print(f"FluentVoice Pro v{__version__}")
        return

    # Default: Toggle speak or stop. Blocking: this CLI process must stay alive while
    # speaking (Start Menu / taskbar shortcuts used to exit instantly = silence).
    core.toggle_speak_or_stop(blocking=True)

if __name__ == "__main__":
    main()
