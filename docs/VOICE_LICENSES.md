# Offline HD Voice Licences

Generated from `fluentvoice/local_catalog.py` by `scripts/gen_voice_licenses.py`.

Offline HD voices are **not bundled** with FluentVoice Pro. You download the ones you want in
**Settings → Voice Providers**, from the official Piper voice library (Hugging Face) or the official
sherpa-onnx release (GitHub). Every file is checked against the SHA-256 fingerprint listed in
`fluentvoice/local_catalog.py` before it is used.

- ✅ **Free to use**: public domain, CC0, CC BY, CC BY-SA, Apache-2.0 or the Unlicense. CC BY and
  CC BY-SA ask that you credit the source (the link below) if you share audio made with the voice.
- 🏠 **Personal use only**: non-commercial licences, or recordings whose licence the author did not
  state. Fine for reading text to yourself; not for publishing, broadcasting or selling the audio.

Left out on purpose: voices trained on research-only recordings (for example Ryan, Lessac,
HiFi-Captain, L2-ARCTIC, SEMAINE) and Kokoro voices named after other companies' voices
(OpenAI, Google, Microsoft).

## Piper voices

Engine: [Piper](https://github.com/OHF-Voice/piper1-gpl) · Voices: [rhasspy/piper-voices](https://huggingface.co/rhasspy/piper-voices)

| Voice | Language | Use | Licence of the recordings | Source |
| :--- | :--- | :---: | :--- | :--- |
| Joe · Male | English (US) | ✅ Free | CC0 1.0 (public domain dedication) | <https://github.com/OHF-Voice/voice-datasets> |
| Kristin · Female | English (US) | ✅ Free | Public domain (LibriVox recordings) | <https://librivox.org> |
| Norman · Male | English (US) | ✅ Free | Public domain (LibriVox recordings) | <https://librivox.org> |
| LJ · Female | English (US) | ✅ Free | Public domain (LJ Speech dataset) | <https://keithito.com/LJ-Speech-Dataset/> |
| Cori · Female | English (UK) | ✅ Free | Public domain (LibriVox recordings) | <https://librivox.org> |
| Alba · Female | English (UK) | ✅ Free | CC BY 4.0 | <https://datashare.ed.ac.uk/handle/10283/3270> |
| Northern English · Male | English (UK) | ✅ Free | CC BY-SA 4.0 | <https://www.openslr.org/83/> |
| Dave · Male | Spanish (Spain) | ✅ Free | CC0 1.0 (public domain dedication) | <https://github.com/OHF-Voice/voice-datasets> |
| Ald · Male | Spanish (Mexico) | ✅ Free | The Unlicense (public domain) | <https://huggingface.co/datasets/rmcpantoja/Ald_Mexican_Spanish_speech_dataset> |
| Siwis · Female | French (France) | ✅ Free | CC BY 4.0 | <https://datashare.ed.ac.uk/handle/10283/2353> |
| Jessica · Female | French (France) | ✅ Free | CC BY-SA 4.0 | <https://github.com/marytts/upmc-pierre-data> |
| Pierre · Male | French (France) | ✅ Free | CC BY-SA 4.0 | <https://github.com/marytts/upmc-pierre-data> |
| Thorsten · Male | German | ✅ Free | CC0 1.0 (public domain dedication) | <https://github.com/thorstenMueller/Thorsten-Voice> |
| Paola · Female | Italian | ✅ Free | CC0 1.0 (public domain dedication) | <https://huggingface.co/datasets/paolapersico1/Voice-Dataset-Italian> |
| Faber · Male | Portuguese (Brazil) | ✅ Free | CC0 1.0 (public domain dedication) | <https://github.com/OHF-Voice/voice-datasets> |
| Cadu · Male | Portuguese (Brazil) | ✅ Free | CC0 1.0 (public domain dedication) | <https://github.com/OHF-Voice/voice-datasets> |
| Denis · Male | Russian | ✅ Free | CC0 1.0 (public domain dedication) | <https://github.com/OHF-Voice/voice-datasets> |
| Dmitri · Male | Russian | ✅ Free | CC0 1.0 (public domain dedication) | <https://github.com/OHF-Voice/voice-datasets> |
| Crowdsourced  | Marathi | ✅ Free | CC BY-SA 4.0 | <https://www.openslr.org/64/> |
| Crowdsourced  | Bengali (Bangladesh) | ✅ Free | CC BY-SA 4.0 | <https://www.openslr.org/37/> |
| Padmavathi · Female | Telugu | ✅ Free | CC BY 4.0 | <https://huggingface.co/datasets/ai4bharat/indicvoices_r> |
| Venkatesh · Male | Telugu | ✅ Free | CC BY 4.0 | <https://huggingface.co/datasets/ai4bharat/indicvoices_r> |
| Ugla · Female | Icelandic | ✅ Free | CC BY 4.0 (Talrómur) | <http://hdl.handle.net/20.500.12537/104> |
| Búi · Male | Icelandic | ✅ Free | CC BY 4.0 (Talrómur) | <http://hdl.handle.net/20.500.12537/104> |
| Gosia · Female | Polish | ✅ Free | CC0 1.0 (public domain dedication) | <https://github.com/OHF-Voice/voice-datasets> |
| Darkman · Male | Polish | ✅ Free | CC0 1.0 (public domain dedication) | <https://github.com/OHF-Voice/voice-datasets> |
| MC Speech · Male | Polish | ✅ Free | CC0 1.0 (public domain dedication) | <https://www.kaggle.com/datasets/czyzi0/the-mc-speech-dataset> |
| Shaul · Male | Hebrew | 🏠 Personal | Non-commercial use only (SASPEECH, Israeli Public Broadcasting Corporation) | <https://www.openslr.org/134/> |
| Kareem · Male | Arabic (Jordan) | 🏠 Personal | Recordings' licence not stated by the author: personal use only | <https://github.com/AliMokhammad/arabicttstrain> |
| KSS · Female | Korean | 🏠 Personal | CC BY-NC-SA 4.0 (non-commercial) | <https://www.kaggle.com/datasets/bryanpark/korean-single-speaker-speech-dataset> |
| Meera · Female | Malayalam | 🏠 Personal | IIT Madras Indic TTS licence: personal / non-commercial use | <https://www.iitm.ac.in/donlab/indictts> |
| Arjun · Male | Malayalam | 🏠 Personal | IIT Madras Indic TTS licence: personal / non-commercial use | <https://www.iitm.ac.in/donlab/indictts> |

## Kokoro voices

Model: [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) v1.0, **Apache-2.0** (✅ free to use) · Pack: `kokoro-multi-lang-v1_0` from the official sherpa-onnx release (350 MB, one download for all).

| Voice | Language |
| :--- | :--- |
| Heart · Female | English (US) |
| Bella · Female | English (US) |
| Nicole · Female | English (US) |
| Sarah · Female | English (US) |
| Jessica · Female | English (US) |
| River · Female | English (US) |
| Adam · Male | English (US) |
| Michael · Male | English (US) |
| Eric · Male | English (US) |
| Liam · Male | English (US) |
| Alice · Female | English (UK) |
| Emma · Female | English (UK) |
| Isabella · Female | English (UK) |
| Lily · Female | English (UK) |
| Daniel · Male | English (UK) |
| George · Male | English (UK) |
| Lewis · Male | English (UK) |
| Dora · Female | Spanish (Spain) |
| Alex · Male | Spanish (Spain) |
| Siwis · Female | French (France) |
| Alpha · Female | Hindi |
| Beta · Female | Hindi |
| Omega · Male | Hindi |
| Psi · Male | Hindi |
| Sara · Female | Italian |
| Nicola · Male | Italian |
| Dora · Female | Portuguese (Brazil) |
| Alex · Male | Portuguese (Brazil) |

Licence information was checked on each voice's model card in October 2026. If you believe a
listing is wrong, please open an issue and the voice will be corrected or removed.
