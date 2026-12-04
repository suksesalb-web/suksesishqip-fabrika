"""One-off: Riko voice-over for the Medical & Beauty Fair TV spot (not part of the posting pipeline)."""
import base64, json, os, time, wave
from pathlib import Path
import requests

D = Path(__file__).parent
cfg = json.loads((D / "lines.json").read_text())
KEY = os.environ["GEMINI_API_KEY"]
MODELS = ["gemini-3.8-flash-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"]


def tts(text, out, VOICE):
    style = cfg["style"]
    bodies = [
        {"contents": [{"role": "user", "parts": [{"text": text, "speech_metadata": {"style": style}}]}],
         "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"voice": VOICE}}}},
        {"contents": [{"role": "user", "parts": [{"text": f"{style}\n{text}"}]}],
         "generationConfig": {"responseModalities": ["AUDIO"],
                              "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}},
    ]
    errs = []
    for attempt in range(3):
        for model in MODELS:
            for body in bodies:
                r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                  headers={"x-goog-api-key": KEY}, json=body, timeout=180)
                if r.status_code == 200:
                    part = r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]
                    raw = base64.b64decode(part["data"])
                    if raw[:4] == b"RIFF":
                        out.write_bytes(raw)
                    else:  # 16-bit PCM, 24 kHz mono
                        with wave.open(str(out), "wb") as w:
                            w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(raw)
                    print("OK", out.name, model)
                    return
                errs.append(f"{model} {r.status_code} {r.text[:160]}")
                if r.status_code == 429:
                    time.sleep(30)
        time.sleep(60)
    raise SystemExit("FAILED " + out.name + "\n" + "\n".join(errs[-6:]))


out = D / "out"; out.mkdir(exist_ok=True)
for f in out.glob("*.wav"): f.unlink()
main = cfg["voices"][0]
tts("\n\n".join(cfg["lines"]), out / f"{main}-full.wav", main)
for i, line in enumerate(cfg["lines"], 1):
    time.sleep(8)
    tts(line, out / f"{main}-line{i:02d}.wav", main)
for v in cfg["voices"][1:]:
    time.sleep(8)
    tts("\n\n".join(cfg["lines"]), out / f"{v}-full.wav", v)
