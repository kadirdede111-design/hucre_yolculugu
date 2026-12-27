# Hücreye Yolculuk

5\. sınıf Fen Bilimleri için bitki ve hayvan hücresini tanıtan etkileşimli ders sitesi.

![Araştırma aracı hücre duvarından geçiyor](gorev-kapak.jpg)

**Öğrenme çıktısı:** FB.5.3.1. Bitki ve hayvan hücrelerini temel kısımları ve özellikleri açısından karşılaştırabilme.

## Dört aşama

1. **Video – Görev: Hücrenin İçi:** 1 dakika 21 saniyelik sesli macera. Video iki yerde durup öğrenciye soru sorar.
2. **Keşif:** Üç boyutlu hücre dışarıdan incelenir ya da içine girilip gezilir. Öğrenci istenen yapıları bulur.
3. **Laboratuvar:** Dört deneyle bitki ve hayvan hücresinin farkı denenir.
4. **Kaçış Odası:** Öğrenci öğrendikleriyle kapıları açıp hücreden çıkar.

## Nasıl açılır?

Site GitHub Pages üzerinden açılır. Kurulum gerekmez, güncel bir tarayıcı ve internet yeterlidir.

Bilgisayarda gezinti: `W A S D` ilerle, fareyle sürükle, `← →` dön, `R / F` yüksel ve alçal, `Q` hücreden çık.

## Dosyalar

| Dosya | İçinde ne var? |
|---|---|
| `index.html` | Sitenin bütün kodu (HTML, CSS, JavaScript) |
| `gorev-hucrenin-ici.mp4` | 1. aşamadaki video |
| `gorev-kapak.jpg` | Video kapağı |
| `video-senaryosu.md` | Sahneler ve anlatım metni |
| `flow-promptlari.md` | Klipler için kullanılan promptlar |
| `sahne1.mp4` … `sahne9.mp4` | Google Flow ile üretilen ham klipler |
| `anlatim.wav` | Türkçe anlatım sesi |
| `cfg.py` | Videonun sahne süreleri, altyazıları ve yapı adları |
| `goruntu.py` | Videonun geçişleri, altyazı ve etiketleri |
| `ses.py` | Videonun müziği ve efektleri |

## Kullanılan araçlar

- **Claude (Anthropic):** site kodu, senaryo ve video kurgusu
- **Google Flow:** video klipleri
- **Google AI Studio (Gemini TTS):** Türkçe anlatım
- **three.js r128:** üç boyutlu sahneler (MIT lisansı)
- **Google Fonts:** yazı tipleri

## Videoyu yeniden üretmek

Siteyi açmak için gerekmez.

1. Python 3 ve ffmpeg kur, sonra: `pip install opencv-python numpy scipy soundfile pillow`
2. Google Fonts'tan **Poppins** yazı tipini indir, `Poppins-Bold.ttf` ve `Poppins-Medium.ttf` dosyalarını `fontlar/` klasörüne koy.
3. Proje klasöründe sırayla çalıştır:

```bash
python ses.py
python goruntu.py full
ffmpeg -i v.mp4 -i a.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 160k -movflags +faststart yeni-video.mp4
```

---

Modeller temsilidir, büyüklükler ve renkler gerçek oranda değildir.
