"""Envía cada incidencia en una sesión nueva de Ollama y guarda la respuesta íntegra."""

import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen

URL = "http://127.0.0.1:11434/api/chat"
MODELO = "qwen3.5:4b"
OPCIONES = {"temperature": 0, "seed": 42, "num_predict": 1024, "num_ctx": 4096}


def consultar(prompt):
    peticion = {
        "model": MODELO,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,
        "think": False,
        "options": OPCIONES,
    }
    solicitud = Request(URL, json.dumps(peticion).encode(), {"Content-Type": "application/json"})
    with urlopen(solicitud, timeout=180) as respuesta:
        return json.load(respuesta)["message"]["content"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt", type=Path)
    parser.add_argument("casos", type=Path)
    parser.add_argument("salida", type=Path)
    args = parser.parse_args()

    plantilla = args.prompt.read_text(encoding="utf-8")
    if plantilla.count("{incidencia}") != 1:
        parser.error("El prompt debe contener exactamente un marcador {incidencia}")
    with args.casos.open(encoding="utf-8") as origen, args.salida.open("x", encoding="utf-8") as destino:
        for linea in origen:
            if not linea.strip():
                continue
            caso = json.loads(linea)
            prompt = plantilla.replace("{incidencia}", caso["texto"])
            resultado = {"id": caso["id"], "respuesta": consultar(prompt)}
            destino.write(json.dumps(resultado, ensure_ascii=False) + "\n")
            destino.flush()
            print(f"Respuesta registrada: {caso['id']}", flush=True)


if __name__ == "__main__":
    main()
