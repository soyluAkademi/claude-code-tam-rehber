"""Haftalık Plan: terminalden yapılacaklar listesi."""
import json
import sys
from pathlib import Path

DOSYA = Path(__file__).with_name("gorevler.json")


def yukle():
    if not DOSYA.exists():
        return []
    return json.loads(DOSYA.read_text(encoding="utf-8"))


def kaydet(gorevler):
    DOSYA.write_text(json.dumps(gorevler, ensure_ascii=False, indent=2), encoding="utf-8")


def ekle(metin):
    gorevler = yukle()
    gorevler.append({"no": len(gorevler) + 1, "metin": metin, "bitti": False})
    kaydet(gorevler)


def listele():
    for gorev in yukle():
        isaret = "x" if gorev["bitti"] else " "
        print(f"[{isaret}] {gorev['no']}. {gorev['metin']}")


def bitir(no):
    gorevler = yukle()
    for gorev in gorevler:
        if gorev["no"] == no:
            gorev["bitti"] = True
    kaydet(gorevler)


if __name__ == "__main__":
    komut = sys.argv[1] if len(sys.argv) > 1 else "listele"
    if komut == "ekle":
        ekle(" ".join(sys.argv[2:]))
    elif komut == "bitir":
        bitir(int(sys.argv[2]))
    else:
        listele()
