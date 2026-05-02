# ❓ Frequently Asked Questions (FAQ)

## 📱 General

### Q: Apakah bot ini gratis?
**A:** Ya, bot ini 100% gratis dan open source dengan MIT License.

### Q: Apakah aman digunakan?
**A:** Ya, bot ini tidak menyimpan data pribadi Anda. Semua berjalan di komputer Anda sendiri.

### Q: Apakah melanggar TOS TikTok?
**A:** Bot ini menggunakan library resmi TikTokLive. Namun, gunakan dengan bijak dan patuhi Terms of Service TikTok.

### Q: Bisa digunakan untuk platform lain?
**A:** Saat ini hanya support TikTok LIVE. Support untuk platform lain (YouTube Live, Twitch) sedang dipertimbangkan.

## 🔧 Installation & Setup

### Q: Python version berapa yang didukung?
**A:** Python 3.8 atau lebih baru. Direkomendasikan Python 3.10+.

### Q: Apakah harus install VLC?
**A:** Ya, VLC diperlukan untuk memutar audio. Download dari [videolan.org](https://www.videolan.org/vlc/).

### Q: Error "No module named 'TikTokLive'"
**A:** Install dependencies dengan:
```bash
pip install -r requirements.txt
```

### Q: VLC tidak terdeteksi
**A:** Pastikan VLC terinstall di sistem Anda:
- Windows: `C:\Program Files\VideoLAN\VLC\`
- Linux: `sudo apt install vlc`
- macOS: `brew install vlc`

## 🎵 Music & Playback

### Q: Dari mana lagu diambil?
**A:** Bot otomatis search dan download dari YouTube menggunakan yt-dlp.

### Q: Apakah lagu di-download?
**A:** Lagu di-stream langsung, tidak disimpan di komputer Anda.

### Q: Kenapa lagu tidak diputar?
**A:** Kemungkinan:
1. Lagu tidak ditemukan di YouTube
2. Durasi lagu melebihi batas (default 6 menit)
3. Koneksi internet bermasalah
4. VLC tidak terinstall dengan benar

### Q: Bisa request lagu dari Spotify?
**A:** Saat ini hanya support YouTube. Integrasi Spotify sedang dipertimbangkan untuk versi mendatang.

### Q: Maksimal durasi lagu berapa?
**A:** Default 6 menit (360 detik). Bisa diubah di konfigurasi `MAX_DURASI`.

### Q: Maksimal antrian berapa lagu?
**A:** Default 10 lagu. Bisa diubah di konfigurasi `MAX_QUEUE`.

## 🎨 Overlay

### Q: Overlay tidak muncul di TikTok Live Studio
**A:** Pastikan:
1. Gunakan `http://127.0.0.1:8765/` bukan `localhost`
2. Bot sudah running
3. Refresh browser source
4. Firewall tidak block port 8765

### Q: Overlay lag/patah-patah
**A:** Solusi:
1. Kurangi update interval di `overlay.html`
2. Matikan animasi yang tidak perlu
3. Gunakan hardware acceleration di browser
4. Tutup aplikasi lain yang berat

### Q: Bisa customize tampilan overlay?
**A:** Ya! Edit file `overlay.html`:
- Ubah warna di CSS variables
- Ubah posisi dan ukuran
- Tambah/kurangi elemen
- Ganti font

### Q: Overlay tidak update real-time
**A:** Cek:
1. Bot masih running
2. Koneksi ke `http://127.0.0.1:8765/data` berfungsi
3. Browser console untuk error
4. Update interval di JavaScript

## 👥 Moderator & Permissions

### Q: Apa itu moderator?
**A:** User dengan privilege khusus yang bisa skip lagu, stop bot, dan bypass cooldown.

### Q: Bagaimana menambah moderator?
**A:** Edit `MODERATOR_LIST` di `tiktok_music_bot.py`:
```python
MODERATOR_LIST = ["moderator1", "moderator2"]
```

### Q: Username yang digunakan apa?
**A:** Gunakan **nickname** TikTok (yang muncul di chat), bukan unique_id.

### Q: Moderator bisa apa saja?
**A:**
- ✅ Request lagu tanpa cooldown
- ✅ Skip lagu dengan `!skip`
- ✅ Stop semua dengan `!stop`

## 🎮 Commands

### Q: Bisa ganti command?
**A:** Ya, edit di konfigurasi:
```python
COMMAND_PLAY  = "!lagu"   # Ganti !play
COMMAND_SKIP  = "!next"   # Ganti !skip
```

### Q: Format request lagu bagaimana?
**A:** Ada 2 format:
```
!play judul lagu
!play artis - judul lagu
```

### Q: User biasa bisa skip lagu?
**A:** Tidak, hanya moderator yang bisa skip.

### Q: Bisa request playlist?
**A:** Saat ini belum support playlist. Harus request satu per satu.

## ⚙️ Configuration

### Q: Bagaimana mengubah cooldown?
**A:** Edit `COOLDOWN_DETIK` di konfigurasi:
```python
COOLDOWN_DETIK = 60  # 1 menit
```

### Q: Bagaimana mengubah volume?
**A:** Edit `VOLUME` di konfigurasi:
```python
VOLUME = 50  # 0-100
```

### Q: Bisa matikan cooldown?
**A:** Set ke 0:
```python
COOLDOWN_DETIK = 0
```

### Q: Port 8765 sudah dipakai
**A:** Ganti port di konfigurasi:
```python
OVERLAY_PORT = 9000  # Port lain
```
Jangan lupa update URL overlay juga!

## 🐛 Troubleshooting

### Q: Bot tidak connect ke LIVE
**A:** Cek:
1. Username TikTok sudah benar
2. Sudah mulai LIVE
3. Koneksi internet stabil
4. Restart bot setelah mulai LIVE

### Q: Error "Connection refused"
**A:** Kemungkinan:
1. TikTok server sedang down
2. IP Anda di-block (terlalu banyak request)
3. Koneksi internet bermasalah

### Q: Lagu tiba-tiba stop
**A:** Kemungkinan:
1. Koneksi internet terputus
2. YouTube URL expired
3. VLC crash
4. Bot di-stop manual

### Q: Memory usage tinggi
**A:** Solusi:
1. Restart bot secara berkala
2. Kurangi `MAX_QUEUE`
3. Tutup aplikasi lain
4. Upgrade RAM

## 🔄 Updates

### Q: Bagaimana update bot?
**A:**
```bash
git pull origin main
pip install --upgrade -r requirements.txt
```

### Q: Apakah update akan hapus konfigurasi?
**A:** Tidak, tapi backup dulu file konfigurasi Anda sebelum update.

### Q: Bagaimana tahu ada update baru?
**A:** 
1. Watch repository di GitHub
2. Check [Releases](https://github.com/username/tiktok-music-bot/releases)
3. Follow developer di social media

## 💡 Tips & Tricks

### Q: Bagaimana agar bot auto-start?
**A:** Lihat panduan di [SETUP.md](SETUP.md#tips--tricks) untuk setup auto-start.

### Q: Bisa run di server/VPS?
**A:** Ya, tapi perlu setup X server untuk VLC di Linux headless.

### Q: Bisa run multiple bot sekaligus?
**A:** Ya, tapi gunakan port berbeda untuk setiap bot.

### Q: Bagaimana backup data?
**A:** Backup file:
- `tiktok_music_bot.py` (konfigurasi Anda)
- `overlay.html` (jika sudah customize)

## 🤝 Contributing

### Q: Bagaimana cara contribute?
**A:** Baca [CONTRIBUTING.md](CONTRIBUTING.md) untuk panduan lengkap.

### Q: Saya tidak bisa coding, bisa bantu?
**A:** Ya! Anda bisa:
- Report bug
- Suggest fitur
- Improve dokumentasi
- Share ke teman
- Kasih star di GitHub ⭐

### Q: Ide fitur saya akan diimplementasi?
**A:** Buat feature request di Issues. Jika banyak yang tertarik, akan dipertimbangkan!

## 📞 Support

### Q: Dimana bisa minta bantuan?
**A:**
1. Baca dokumentasi lengkap
2. Search di [Issues](https://github.com/Riyansyah78/tiktok-music-bot/issues)
3. Buat issue baru jika belum ada
4. Join Discord (jika ada)

### Q: Berapa lama response time?
**A:** Tergantung availability maintainer. Biasanya 1-3 hari kerja.

### Q: Bisa request custom feature?
**A:** Untuk custom feature berbayar, hubungi via email.

---

**Tidak menemukan jawaban?**

Buat pertanyaan di [Issues](https://github.com/Riyansyah78/tiktok-music-bot/issues) dengan label "question"!
