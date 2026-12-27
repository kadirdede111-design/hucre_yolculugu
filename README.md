# Video nasıl kurgulandı?

| Dosya | Görevi |
|---|---|
| `klipler/` | Google Flow ile üretilen 9 ham klip (8 saniye, 1280×720) |
| `anlatim.wav` | Google AI Studio (Gemini TTS) ile üretilen Türkçe anlatım |
| `cfg.py` | Sahne süreleri, altyazılar ve yapı adları |
| `goruntu.py` | Geçişler, yavaşlatma, altyazı ve etiketler |
| `ses.py` | Müzik, efektler ve anlatımın yerleştirilmesi |

Siteyi açmak için bunlara gerek yoktur. Videoyu yeniden üretmek istersen:

1. Python 3 ve ffmpeg kur, sonra: `pip install opencv-python numpy scipy soundfile pillow`
2. Google Fonts'tan **Poppins** yazı tipini indir, `Poppins-Bold.ttf` ve `Poppins-Medium.ttf` dosyalarını `video-yapimi/fontlar/` klasörüne koy.
3. `video-yapimi` klasöründe sırayla çalıştır:

```bash
python ses.py
python goruntu.py full
ffmpeg -i v.mp4 -i a.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 160k -movflags +faststart gorev-hucrenin-ici.mp4
```
