import yapilacaklar


def test_ekle_ve_bitir(tmp_path, monkeypatch):
    monkeypatch.setattr(yapilacaklar, "DOSYA", tmp_path / "gorevler.json")
    yapilacaklar.ekle("Faturayı öde")
    yapilacaklar.bitir(1)
    assert yapilacaklar.yukle()[0]["bitti"] is True
