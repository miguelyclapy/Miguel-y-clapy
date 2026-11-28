"""Audios del video zombi (Migue vs 100 dias).
  descargar <history_id> <salida.mp3>  -> baja un audio YA generado (no gasta creditos)
  generar   <parteNN>                  -> genera zombi/partes/parteNN.txt con la voz de Edgardo (si gasta)"""
import os, sys, requests
KEY = os.environ["ELEVENLABS_API_KEY"]
H = {"xi-api-key": KEY}
VOZ = "4Y9UUigvJkfz1nT3iTlC"  # Edgardo Narracion Profesional
os.makedirs("zombi/audio", exist_ok=True)
modo = sys.argv[1]
if modo == "descargar":
    r = requests.get(f"https://api.elevenlabs.io/v1/history/{sys.argv[2]}/audio", headers=H, timeout=120)
    out = sys.argv[3]
elif modo == "url":
    r = requests.get(sys.argv[2], timeout=120)
    out = sys.argv[3]
elif modo == "generar":
    parte = sys.argv[2]
    out = f"zombi/audio/{parte}.mp3"
    if os.path.exists(out):
        sys.exit(f"{out} ya existe: no lo vuelvo a generar para no gastar creditos.")
    texto = open(f"zombi/partes/{parte}.txt", encoding="utf-8").read().strip()
    print(f"Generando {parte}: {len(texto)} caracteres")
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOZ}?output_format=mp3_44100_128",
                      headers={**H, "Content-Type": "application/json"},
                      json={"text": texto, "model_id": "eleven_multilingual_v2", "language_code": "es"}, timeout=300)
else:
    sys.exit("modo desconocido")
if r.status_code != 200:
    sys.exit(f"ElevenLabs {r.status_code}: {r.text[:300]}")
open(out, "wb").write(r.content)
print("OK", out, len(r.content), "bytes")
