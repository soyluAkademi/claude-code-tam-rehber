# Claude Code Tam Rehber · örnek dosyalar

ZekAI Abi kanalındaki **"Claude Code Tam Rehber: Kurulum, Hafıza, MCP, Ajanlar"** videosunda kullanılan dosyalar.
Video: https://www.youtube.com/watch?v=OHcb0OWRk1g · Kanal: https://www.youtube.com/@ZekaiAbi

Video Aralık 2026'da, Claude Code **2.1.334** ile hazırlandı. Bu depo Anthropic ile bağlantılı değildir.

## İçindekiler

| Dosya | Videoda | Ne işe yarar |
|---|---|---|
| `deneme-projesi/` | Deneme projesi | Terminalden kullanılan küçük bir yapılacaklar uygulaması (Python, bağımlılık yok). Videodaki bütün denemeler burada yapıldı. |
| `deneme-projesi/CLAUDE.md` | 4 · Hafıza | `/init` komutunun bu proje için oluşturduğu hafıza dosyası. |
| `deneme-projesi/.claude/settings.json` | 11 · Hook'lar | Claude bir dosya yazınca ya da düzenleyince `hook_kaydi.txt` dosyasına saat ekleyen hook (PowerShell). |
| `deneme-projesi/.claude/skills/gorev-ozeti/SKILL.md` | 8 · Skill'ler | "Görevlerim ne durumda?" deyince biten ve bekleyen görevleri iki liste hâlinde veren skill. |
| `deneme-projesi/.claude/agents/kod-inceleyici.md` | 10 · Alt ajanlar | Python dosyalarını okuyup öneri veren, dosya değiştirmeyen kod inceleyici alt ajan. |
| `ornekler/izin-kurali-env.json` | 3 · İzinler | `.env` dosyasını Claude'un dosya araçlarına kapatan `deny` kuralı. |
| `ornekler/bildirim-hook-windows.json` | 11 · Hook'lar | Claude seni beklediğinde Windows'ta uyarı penceresi açan hook (resmî belgedeki örnek). |

## Kullanım

1. Depoyu indir (Code → Download ZIP) ya da `git clone` ile kopyala.
2. PowerShell'de `deneme-projesi` klasörüne geç ve `claude` yaz.
3. Denemeler:
   - "Görevlerim ne durumda?" → skill kendiliğinden çalışır.
   - "kod-inceleyici ile yapilacaklar.py'yi incele" → alt ajan çalışır.
   - Claude'dan yeni bir not dosyası yazmasını iste → `hook_kaydi.txt` içinde yeni bir satır belirir.

Uygulamanın kendisi:

    python yapilacaklar.py ekle "Faturayı öde"
    python yapilacaklar.py listele
    python yapilacaklar.py bitir 1

## `ornekler/` dosyaları nereye konur?

- Yalnız bir proje için: o projenin `.claude/settings.json` dosyası.
- Bütün projelerin için: kullanıcı klasöründeki `~/.claude/settings.json` (Windows'ta `C:\Users\<kullanıcı>\.claude\settings.json`).

Dosyada zaten `"hooks"` ya da `"permissions"` varsa yenisini yanına ekle, dosyanın üstüne yazma. Ekledikten sonra Claude Code'da
`/hooks` ile hook'u, `/permissions` ile kuralı görürsün.

## Güvenlik

- Hook senin yetkinle çalışır. İnternetten kopyaladığın bir hook'u satır satır okumadan ekleme (bu depodakiler dahil).
- `deny` kuralı Claude'un dosya araçlarını durdurur. Dosyanın adını anmayan komutlar ve dosyayı kendisi açan betikler bu kuralın
  dışında kalır; tam kilit için belgedeki sandbox önerisine bak.

## Kaynaklar

Claude Code resmî belgeleri: https://code.claude.com/docs/en/overview
(hooks-guide, permissions, memory, skills, sub-agents sayfaları)

Abin anlatsın, sen yap.
