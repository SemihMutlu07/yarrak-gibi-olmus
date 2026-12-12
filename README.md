# yarrak-gibi-olmus

Çalıştığınız iş yerinde bunu yapan birisi olmayabilir, ama en azından kuyruğunuzu kovalamak yerine birinin size gerçekleri hatırlatmasını sağlayabilirsiniz, geliştirmeye açıktır, bir elin nesi var 50 agentın sesi var.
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

## Kökeni

> koca koca firmalar, bazıları milyar dolarlık.. milyonlarca dolar harcayıp yıllarca ürün geliştiriyorlar. eşşek bin tane departmanları var. vizyon departmanları, ürün müdürleri, akıl fikir komiteleri.. toplantılarda "benchmark!, pappen curve!, tüketici alışkanlıkları!, beyin fırtınası!, fiyat performans, piyasa market bombastik.." diye atıp tutan gayretkeşler var. ama olmuyor. aralarından bi tane adam çıkıp örneğin turkcell'in "400 tl mi?? hani 500 tl demiştiniz? (...) onun dıt dıt dırıt dııt! ı var" reklamını seyrettikten sonra "..ya korkut bey çok yarak gibi olmuş reklam" dememiş. "..hayatımda seyrettiğim en siktiriboktan reklamdı.. ayrıca.. alt dudak altından bıraktığınız sakalınız da yarak gibi olmuş.." diye dikkatleri çekmemiş. bilakis, "ouuvv" demiş "waou.." demiş "çok çarpıcı! işte bizlerii vizyonumuza bir adım daha yaklaştıran bir reklam olmuş korkut bey, sizi sadece kutlayabilirim" demiş..
>
> — putperest, Ekşi Sözlük (05.10.2009), "şirketlerdeki yarak gibi olmuş diyen adam eksikliği"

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

Seviyeler: **3 — Hasikome** tam küfür (varsayılan) · **2** sert · **1 — İk** kibar ama direkt. Seviye sadece küfrü değiştirir, formatı ve hükmü değil. (`hasikome` de, `ik` de, `seviye 1` de.)

## Kullanım alanları

PR/merge kontrolü, launch öncesi onay, UI/landing, reklam metni, pitch, CV, teklif taslağı, süreç denetimi, mimari seçimi, fiyat/isim, yazı işleri, postmortem, başka agent'ın çıktısını yargılama, kişisel planlar.

## Lisans

MIT
