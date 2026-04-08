# Week 7 – Session 2: Azure AI Speech

This session covers Azure AI Speech services — Text-to-Speech (TTS), Speech-to-Text (STT / ASR), Speech Translation, and real-time voice using the Azure Cognitive Services Speech SDK and Azure AI models.

---

## Setup

### 1. Clone the repo and navigate to this folder
```bash
git clone https://github.com/TDAI-admin/AI-Engineering-TDAI.git
cd AI-Engineering-TDAI/Week7/Session2
```

### 2. Create and activate a virtual environment
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Mac / Linux
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install azure-cognitiveservices-speech azure-ai-inference python-dotenv playsound3 openai "azure-ai-voicelive[aiohttp]" pyaudio
```

### 4. Configure credentials
Copy the example `.env` file and fill in the keys — **the instructor will share these in class**:
```bash
cp .env.example .env
```

| Variable | Used by | Description |
|---|---|---|
| `FOUNDRY_KEY` | 2, 3, 4, 5 | Key from your Azure AI Foundry resource |
| `FOUNDRY_ENDPOINT` | 4 | Your Foundry project endpoint URL |
| `SPEECH_REGION` | 2, 3, 4, 5 | Azure region e.g. `australiaeast` |
| `FOUNDRY_MODEL` | 4 | Deployed model name e.g. `gpt-4o-mini` |
| `AZURE_OPENAI_SPEECH_ENDPOINT` | 6, 7 | Azure OpenAI Speech resource endpoint |
| `AZURE_OPENAI_SPEECH_KEY` | 6, 7 | Azure OpenAI Speech resource key |
| `VOICELIVE_ENDPOINT` | 8 | Base URL of your Azure AI Services resource |
| `VOICELIVE_KEY` | 8 | Key for the Voice Live resource |
| `VOICELIVE_MODEL` | 8 | e.g. `gpt-5.3-chat` |

> **Script 1 only:** paste your Speech Service key and region directly into the file — no `.env` needed.

---

## Recommended Run Order

Follow this order to build up from simple to complex:

```
1_SpeechSynthesis.py          ← start here, no .env needed
2_SpeechSynthesis_Foundry.py  ← same demo but using Foundry credentials
3_CustomerServiceBot.py       ← first live mic demo
create_demo_audio.py          ← generates the audio file for script 4
4_DoctorConsultationNotes.py  ← ASR + LLM
5_PocketTranslator.py         ← speech translation
6_GenerateSpeech_GPT.py       ← GPT-powered TTS
7_TranscribeAudio_GPT.py      ← run immediately after script 6
8_VoiceLiveAgent.py           ← real-time voice agent (final demo)
```

---

## Scripts

### `1_SpeechSynthesis.py` — Intro to TTS + STT

A voice-mail style app demonstrating both synthesis and recognition.

- **Option 1** — type a message → synthesized to `greeting.wav` (TTS)
- **Option 2** — `.wav` files in the `messages/` folder → transcribed to text (STT)

```bash
python 1_SpeechSynthesis.py
```

> **Self-contained demo loop:** Run option 1 first to generate `greeting.wav`, then copy it into the `messages/` folder and run option 2 to transcribe it back — no external audio files needed.
> ```
> Option 1  →  greeting.wav is created
> Copy greeting.wav into messages/
> Option 2  →  transcribes it back to text
> ```

---

### `2_SpeechSynthesis_Foundry.py` — Same demo via AI Foundry

Identical to script 1 but uses your Azure AI Foundry key via `.env`. Good for showing how the same functionality works across different resource types.

```bash
python 2_SpeechSynthesis_Foundry.py
```

---

### `3_CustomerServiceBot.py` — Voice Bot Demo

A TDAI Bank customer service bot. Listens via microphone, detects your intent, and responds in a synthesised voice — **no LLM involved**, just keyword matching + TTS.

Things to say:
- *"What's my balance?"*
- *"Hello"*
- *"Goodbye"* — exits

```bash
python 3_CustomerServiceBot.py
```

---

### `create_demo_audio.py` — Demo Audio Generator

Generates a realistic doctor-patient consultation recording using two different neural voices before running script 4. Only needs to be run once — the output is already included in the repo at `audio/consultation.wav`.

- **Doctor:** `en-AU-WilliamNeural`
- **Patient:** `en-AU-NatashaNeural`

```bash
python create_demo_audio.py
```

---

### `4_DoctorConsultationNotes.py` — ASR + LLM Demo

Transcribes the consultation recording and uses `gpt-4o-mini` to generate structured **SOAP consultation notes** (Subjective / Objective / Assessment / Plan). Output is printed to the console and saved to `consultation_notes.txt`.

```bash
python 4_DoctorConsultationNotes.py
```

> `audio/consultation.wav` is already included in the repo — you don't need to run `create_demo_audio.py` first unless you want to regenerate it.

---

### `5_PocketTranslator.py` — Speech Translation Demo

Scenario: tourist in a Tokyo pharmacy needs to explain an allergy.

Speak English into the microphone → instantly translated and spoken aloud in the target language. The `TranslationRecognizer` handles recognition **and** translation in a single call.

Supported languages: `ja` Japanese · `fr` French · `es` Spanish · `hi` Hindi · `zh` Chinese

```bash
python 5_PocketTranslator.py
# Select: ja
# Say: "I have an allergy. I need some medicine for my allergy."
```

---

### `6_GenerateSpeech_GPT.py` — GPT TTS with Tone Control

Uses `gpt-4o-mini-tts` to synthesize speech. Unlike the Speech SDK which just reads text aloud, this model accepts **instructions** for how to speak — tone, urgency, pace, emotion.

```bash
python 6_GenerateSpeech_GPT.py
# Saves and plays speech.mp3
```

---

### `7_TranscribeAudio_GPT.py` — GPT Audio Transcription

Uses `gpt-4o-mini-transcribe` to transcribe `speech.mp3` (generated by script 6). Plays the file first so you can hear it, then prints the transcription.

```bash
# Run script 6 first, then:
python 7_TranscribeAudio_GPT.py
```

---

### `FOUNDRY_PORTAL_GUIDE.md` — Demo 1: Portal Voice Agent

Step-by-step walkthrough for testing a voice agent directly in the Azure AI Foundry portal — no code required. Read this before running script 8.

---

### `8_VoiceLiveAgent.py` — Demo 2: Real-Time Voice Agent

The code equivalent of the portal demo. Uses the `azure-ai-voicelive` SDK to open a WebSocket to Azure, stream your microphone in real time, and play back the AI's spoken response through your speakers.

```bash
python 8_VoiceLiveAgent.py
# Press Ctrl+C to end the session
```

> Read `FOUNDRY_PORTAL_GUIDE.md` first to understand the cloud setup behind this script.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `No module named 'azure.cognitiveservices.speech'` | Run `pip install azure-cognitiveservices-speech` |
| `No module named 'pyaudio'` | Run `pip install pyaudio` |
| `playsound3` error on Windows | Run `pip install playsound3` |
| Mic not detected | Check your OS microphone permissions — allow the terminal/VS Code access |
| `Only Azure voice is supported` error | The resource requires `AzureStandardVoice` — already handled in script 8 |
| `Incorrect padding` base64 error | Already fixed in script 8 — make sure you have the latest code (`git pull`) |
| Script 4 says audio file not found | Run `create_demo_audio.py` first, or check that `audio/consultation.wav` exists |
| Script 7 says speech.mp3 not found | Run script 6 first to generate it |
| `.env` values not loading | Make sure you're running the script from inside `Week7/Session2/` |

---

## Key Concepts

| Concept | Script | Azure Service |
|---|---|---|
| Text-to-Speech (TTS) | 1, 2, 3 | `SpeechSynthesizer` |
| Speech-to-Text / ASR | 1, 2, 4 | `SpeechRecognizer` |
| Continuous Recognition | 4 | `start_continuous_recognition_async` |
| Neural Voices | All | Azure Neural TTS |
| LLM + Speech pipeline | 4 | Speech SDK + Azure AI Foundry |
| Speech Translation | 5 | `TranslationRecognizer` + `SpeechSynthesizer` |
| GPT TTS with tone/instructions | 6 | `gpt-4o-mini-tts` via Azure OpenAI |
| GPT Transcription | 7 | `gpt-4o-mini-transcribe` via Azure OpenAI |
| Real-time voice (WebSocket) | 8 | `azure-ai-voicelive` SDK + PyAudio |
