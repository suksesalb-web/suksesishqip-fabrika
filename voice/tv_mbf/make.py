"""One-off: Riko voice-over for the Medical & Beauty Fair TV spot (not part of the posting pipeline)."""
import base64, json, os, subprocess, time
from pathlib import Path
import requests

D = Path(__file__).parent
cfg = json.loads((D / "lines.json").read_text())
KEY = os.environ["GEMINI_API_KEY"]
MODELS = ["gemini-3.8-flash-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"]
VOICE = "Riko"


def tts(text, out):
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
                    raw = base64.b64decode(part["data"]); src = out.with_suffix(".raw"); src.write_bytes(raw)
                    inp = ["-i", str(src)] if raw[:4] == b"RIFF" else ["-f", "s16le", "-ar", "24000", "-ac", "1", "-i", str(src)]
                    subprocess.run(["ffmpeg", "-y", "-v", "error", *inp, "-ar", "48000", "-ac", "1", str(out)], check=True)
                    src.unlink()
                    print("OK", out.name, model)
                    return
                errs.append(f"{model} {r.status_code} {r.text[:160]}")
                if r.status_code == 429:
                    time.sleep(30)
        time.sleep(60)
    raise SystemExit("FAILED " + out.name + "\n" + "\n".join(errs[-6:]))


out = D / "out"; out.mkdir(exist_ok=True)
tts("\n\n".join(cfg["lines"]), out / "full.wav")
for i, line in enumerate(cfg["lines"], 1):
    time.sleep(8)
    tts(line, out / f"line{i:02d}.wav")
