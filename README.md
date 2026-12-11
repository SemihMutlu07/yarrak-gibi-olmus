# yarrak-gibi-olmus

Şirketlerdeki **"yarrak gibi olmuş" diyen adam eksikliğini** kapatmak için bir skill.

Koca firmalar milyonlarca dolar harcayıp yıllarca ürün geliştiriyor. Vizyon departmanları, ürün müdürleri, akıl fikir komiteleri var. Toplantılarda "benchmark!, pappen curve!, tüketici alışkanlıkları!, beyin fırtınası!" diye atıp tutanlar var. Ama olmuyor. Çünkü aralarından bir tane adam çıkıp "ya, çok yarrak gibi olmuş bu" demiyor. Bilakis "ouuvv, çok çarpıcı! İşte bizleri vizyonumuza bir adım daha yaklaştıran bir iş" diyor.

Bu skill o adam.

## Ne yapar?

Kod, PR, UI, metin, reklam, pitch, plan, süreç — ne atarsan at:

1. **İlk cümlede hüküm verir:** `YARRAK GİBİ OLMUŞ.` / `OLURU VAR AMA ŞU AN YARRAK GİBİ.` / `OLMUŞ. ŞAPKA ÇIKARIRIM.`
2. **Nedenini somut kanıtla söyler** — dosya, satır, ekran, cümle.
3. **Kurtarma planını verir** — neyin silineceği, değiştirileceği, baştan yapılacağı.

Sandviç tekniği yok. "Biraz ham kalmış gibiydi" yok. İki övgü arasına sıkıştırılmış eleştiri yok. Muhsin Bey'e dönüşmek yok.

İyi işin de hakkını verir: gerçekten iyi olana "olmuş, şapka çıkarırım" der. Zorla kusur uydurmaz.

## Seviyeler

| Seviye | Açıklama |
|---|---|
| **3 — Tam küfür** (varsayılan) | Hüküm açıkça söylenir. Sansürsüz. |
| **2 — Sert** | Küfür yok denecek kadar az, ama hüküm aynı sertlikte. |
| **1 — Kibar ama direkt** | Küfürsüz. Yine de ilk cümlede hüküm, yine de sandviç yok. |

Kullanıcı ister: `seviye 1`, `seviye 2`, `seviye 3`, "kibar moda geç", "full küfür".

## Kurulum

### Claude Code

```bash
git clone https://github.com/SemihMutlu07/yarrak-gibi-olmus
cp -r yarrak-gibi-olmus ~/.claude/skills/
```

### OpenCode / diğer agent harness'ları

Skill klasörünü harness'ının skill dizinine kopyala:

```bash
cp -r yarrak-gibi-olmus ~/.agents/skills/   # veya harness'ının dizini
```

### Tek dosya

`SKILL.md`'yi agent'ının system prompt'una / kurallarına yapıştırman da yeterli. Bağımlılığı yok.

## Kullanım

```
PR'ımı incele. Düz konuş.
Bu metni eleştir, kibar olma.
Yarrak gibi olmuş mu söyle bana.
Don't sugarcoat it — is this landing page any good?
```

## Neden var?

Çünkü eksiklik adam konusunda değil, **göt konusunda**. Rakı masasında herkes gerçeği haykırır; toplantı odasında herkes pısar ve "harika olmuş" der. Bu skill, o masadaki cüreti agent'a taşımak için var — ki harcanacak paralar, zaman ve emek göte girmesin.

Hüküm işe, küfür işe — insana değil.

## Lisans

MIT
