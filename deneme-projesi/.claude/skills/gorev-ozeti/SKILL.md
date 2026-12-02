---
name: gorev-ozeti
description: gorevler.json'daki görevlerin durumunu biten ve bekleyen olarak iki kısa listeyle özetler. Kullanıcı "görevlerim ne durumda", "görev durumu", "neler bitti", "ne kaldı", "bekleyen görevler", "yapılacaklar", "görev özeti", "listemde ne var" gibi şeyler söylediğinde kullan.
---

# Görev özeti

1. Proje kökündeki `gorevler.json` dosyasını oku. Kayıt biçimi: `{"no": int, "metin": str, "bitti": bool}`.
2. Görevleri `bitti` alanına göre ikiye ayır ve şu biçimde yaz:

```
✅ Biten (N)
- 2. Sunumu bitir

⏳ Bekleyen (N)
- 1. Faturayı öde
```

Kurallar:
- Her satır `no. metin`; JSON'daki sırayı koru.
- Bir liste boşsa altına `- (yok)` yaz.
- Dosya yoksa ya da boş liste ise "Henüz görev yok." de.
- Listelerin dışında yorum ekleme; dosyayı değiştirme.
