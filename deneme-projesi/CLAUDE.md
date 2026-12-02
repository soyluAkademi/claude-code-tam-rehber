# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Proje

"Haftalık Plan": terminalden kullanılan küçük bir yapılacaklar uygulaması (Python, harici bağımlılık yok).
Tek modül `yapilacaklar.py`; veriler aynı klasördeki `gorevler.json`'da tutulur.

## Komutlar

```bash
python yapilacaklar.py ekle "Faturayı öde"   # görev ekle
python yapilacaklar.py listele               # listele (komut verilmezse de listeler)
python yapilacaklar.py bitir 1               # 1 numaralı görevi bitti işaretle

pytest                                               # tüm testler
pytest test_yapilacaklar.py::test_ekle_ve_bitir      # tek test
```

## Yapı

- `yukle()` / `kaydet()` JSON dosyasını her işlemde baştan okuyup yazar; bellekte durum tutulmaz.
- Dosya yolu modül düzeyindeki `DOSYA` sabitindedir. Testler gerçek `gorevler.json`'a dokunmamak için
  `monkeypatch.setattr(yapilacaklar, "DOSYA", tmp_path / ...)` ile bunu değiştirir; yeni testler de aynı yolu izlemeli.
- Görev kaydı: `{"no": int, "metin": str, "bitti": bool}`. JSON `ensure_ascii=False` ile yazılır (Türkçe karakterler korunur).
- `no` değeri `len(gorevler) + 1` ile verilir; görev silme eklenirse numaralar çakışır, bu hesap değişmeli.
- Komut ayrıştırma `__main__` bloğunda elle yapılır (argparse yok); bilinmeyen komut `listele`'ye düşer.

## Notlar

- `.env` içinde `API_ANAHTARI` var ama kod şu an kullanmıyor; içeriğini ekrana yazma.
- Tanımlayıcılar ve README Türkçe; bu adlandırmayı sürdür.
