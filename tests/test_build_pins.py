"""requirements-build.txt (exact versions for release builds) and the EXE self-test."""
import re
from pathlib import Path

from packaging.requirements import Requirement

from fluentvoice import cli, localtts

ROOT = Path(__file__).resolve().parents[1]


def _pins():
    pins = {}
    for line in (ROOT / "requirements-build.txt").read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            name, ver = line.split("==")
            pins[re.sub(r"[-_.]+", "-", name).lower()] = ver
    return pins


def test_every_requirement_is_pinned_within_its_range():
    pins = _pins()
    for line in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        req = Requirement(line)
        key = re.sub(r"[-_.]+", "-", req.name).lower()
        assert key in pins, f"{req.name} is not pinned in requirements-build.txt"
        assert req.specifier.contains(pins[key], prereleases=True), f"{req.name}=={pins[key]} is outside {req.specifier}"
    assert "pyinstaller" in pins


def test_builds_install_the_pinned_list():
    for wf in ("release-publish.yml", "msix-build.yml"):
        text = (ROOT / ".github" / "workflows" / wf).read_text(encoding="utf-8")
        assert "-r requirements-build.txt" in text
        assert "smoke_test_exe.ps1" in text


def test_self_test_needs_an_installed_offline_voice(tmp_path, monkeypatch):
    monkeypatch.setattr(localtts, "is_installed", lambda v: False)
    assert cli.self_test(str(tmp_path / "x.wav"), "piper:en_US-joe-medium", "hi") == 2
    assert cli.self_test(str(tmp_path / "x.wav"), "en-US-AndrewMultilingualNeural", "hi") == 2


def test_self_test_reports_a_failed_synthesis(tmp_path, monkeypatch):
    monkeypatch.setattr(localtts, "is_installed", lambda v: True)

    def boom(*a, **k):
        raise RuntimeError("no espeak data")
    monkeypatch.setattr(localtts, "synthesize_to_wav", boom)
    out = tmp_path / "x.wav"
    assert cli.self_test(str(out), "piper:en_US-joe-medium", "hi") == 1
    assert "no espeak data" in (tmp_path / "x.wav.err").read_text(encoding="utf-8")
