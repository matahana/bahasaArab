import json, re, sys, os, time, base64, subprocess, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from content import LEVELS
PUNCT = re.compile(r"[،؟?.!؛:\"'()]")
def norm(s): return re.sub(r"\s+", " ", PUNCT.sub(" ", s)).strip()
cache = "./build/mp3"; os.makedirs(cache, exist_ok=True)
order = []  # (level, key)
seen = set()
for lv in LEVELS:
    for u in lv["units"]:
        for it in u["items"]:
            for txt in [it[0]] + ([it[4]] if len(it) > 4 and it[4] else []):
                k = norm(txt)
                for key in [k] + k.split(" "):
                    if key and key not in seen:
                        seen.add(key); order.append((lv["n"], key))
print("clips", len(order))
import hashlib
def fetch(key):
    h = hashlib.md5(key.encode()).hexdigest()
    out = f"{cache}/{h}.mp3"
    if os.path.exists(out) and os.path.getsize(out) > 500: return out
    url = "https://translate.googleapis.com/translate_tts?ie=UTF-8&client=gtx&tl=ar&q=" + urllib.parse.quote(key)
    for a in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=20).read()
            if len(data) < 500: raise Exception("short")
            raw = out + ".raw.mp3"; open(raw, "wb").write(data)
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,apad=pad_dur=0.08", "-ac", "1", "-ar", "24000", "-b:a", "32k", out], check=True)
            os.remove(raw); time.sleep(0.15); return out
        except Exception as e:
            print("retry", key, e); time.sleep(2 + a * 3)
    raise SystemExit("gagal: " + key)
bundles = {1: {}, 2: {}, 3: {}}
for i, (n, key) in enumerate(order):
    p = fetch(key)
    bundles[n][key] = base64.b64encode(open(p, "rb").read()).decode()
    if i % 50 == 0: print(i, key, flush=True)
os.makedirs("./build/audio", exist_ok=True)
for n, b in bundles.items():
    json.dump(b, open(f"./build/audio/l{n}.json", "w", encoding="utf-8"), ensure_ascii=False)
    print("level", n, len(b), os.path.getsize(f"./build/audio/l{n}.json"))
