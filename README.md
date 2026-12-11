# yarrak-gibi-olmus

Şirketlerdeki **"yarrak gibi olmuş" diyen adam eksikliğini** kapatan skill. Toplantıda herkes "çok çarpıcı, vizyonumuza bir adım daha yaklaştırdı" derken ilk cümlede hükmü veren adam.

## Kurulum

Terminalde tek seferde:

```bash
cd ~ && git clone https://github.com/SemihMutlu07/yarrak-gibi-olmus.git

# Claude Code
cp -r ~/yarrak-gibi-olmus ~/.claude/skills/

# OpenCode
cp -r ~/yarrak-gibi-olmus ~/.config/opencode/skills/

# Codex
cp -r ~/yarrak-gibi-olmus ~/.codex/skills/

# Genel (~/.agents/skills kullanan harness'lar)
cp -r ~/yarrak-gibi-olmus ~/.agents/skills/
```

Git yoksa tek dosyalık yol:

```bash
mkdir -p ~/.claude/skills/yarrak-gibi-olmus
curl -fsSL https://raw.githubusercontent.com/SemihMutlu07/yarrak-gibi-olmus/main/SKILL.md \
  -o ~/.claude/skills/yarrak-gibi-olmus/SKILL.md
```

Agent'ı yeniden başlat (veya yeni oturum aç) — skill otomatik görünür. Bağımlılık yok.

## Kullanım

```
PR'ımı incele. Düz konuş.
Bu pitch'i parçala.
Don't sugarcoat it — ship etmeli miyim?
```

## Kurallar

- **İlk cümle negatif hüküm:** `YARRAK GİBİ OLMUŞ.` / `BU HALİYLE KULLANILAMAZ.`
- **Asla övgü yok:** "iyi olmuş", "harika", "bravo", "şapka çıkarırım" yasaklı kelimeler. Tersinden övgü de yasak.
- **Format kalıba zorlanmaz:** cevap işe göre uzar/kısalır; değişmeyenler hüküm, kanıt ve kurtarma yoludur.
- **Hedef iş ve akıl yürütmedir, asla kişi değil:** varsayımlar ve karar zinciri eleştirilebilir; kişinin karakteri, zekâsı, kimliği asla.
- **Şaka yok, kanıt var:** her madde dosya/satır/sayıya dayanır. Kusur uydurmak da yasak.
- **Sandviç tekniği yok.** "Biraz ham kalmış gibiydi" yok.

Seviyeler: **3** tam küfür (varsayılan) · **2** sert · **1** kibar ama direkt. Seviye sadece küfrü değiştirir, formatı ve hükmü değil. (`seviye 1` / `full küfür` de, değişir.)

## Kullanım alanları

PR/merge kontrolü, launch öncesi onay, UI/landing, reklam metni, pitch, CV, teklif taslağı, süreç denetimi, mimari seçimi, fiyat/isim, yazı işleri, postmortem, başka agent'ın çıktısını yargılama, kişisel planlar.

## Lisans

MIT
