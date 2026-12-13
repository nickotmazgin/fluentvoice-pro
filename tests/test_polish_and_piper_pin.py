"""Polish voices (issue #94) and Piper downloads pinned to a commit of the voices repo."""
from fluentvoice import core, local_catalog as cat, localtts, voices


def test_polish_online_voices_and_detection():
    assert [v for v, _ in voices.voices_for("polish")] == ["pl-PL-MarekNeural", "pl-PL-ZofiaNeural"]
    assert voices.DEFAULT_PREFERRED["polish"] == "pl-PL-MarekNeural"
    assert voices.family_of("pl-PL-ZofiaNeural") == "polish"
    assert voices.language_name("polish") == "Polish"
    assert "pl" not in voices.OTHER_LANGUAGE_NAMES
    assert core.detect_language(voices.SAMPLE_TEXT["polish"]) == "polish"
    assert core.detect_language(
        "To jest krótkie zdanie po polsku, które sprawdza wykrywanie języka w programie.") == "polish"


def test_polish_offline_voices_are_free_and_pinned():
    polish = [v for v in cat.PIPER_VOICES if v[2] == "polish"]
    assert [v[0] for v in polish] == ["piper:pl_PL-gosia-medium", "piper:pl_PL-darkman-medium",
                                      "piper:pl_PL-mc_speech-medium"]
    assert all(v[5] == "free" for v in polish)
    for vid, *_ in polish:
        assert vid.split(":", 1)[1] in cat.PIPER_MODELS


def test_piper_files_come_from_a_fixed_commit_not_main():
    for model in cat.PIPER_MODELS:
        for url, sha, size, _dest in localtts._piper_files(model):
            assert "/resolve/main/" not in url
            rev = url.split("/resolve/", 1)[1].split("/", 1)[0]
            assert len(rev) == 40 and all(c in "0123456789abcdef" for c in rev)
            assert len(sha) == 64 and size > 0
    assert cat.piper_url("en_US-joe-medium", "x").startswith(cat.PIPER_REPO_URL + cat.PIPER_REVISION + "/")
    assert set(cat.PIPER_MODEL_REVISION) <= set(cat.PIPER_MODELS)
