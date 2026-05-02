# 🎵 TikTok Live Music Bot

Bot musik interaktif untuk TikTok LIVE yang memungkinkan penonton request lagu langsung dari chat dengan overlay visual yang keren!

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## ✨ Fitur

- 🎤 **Request Lagu dari Chat** - Penonton bisa request lagu dengan command `!play`
- 🎨 **Overlay Visual** - Tampilan Now Playing yang stylish ala Spotify
- 📋 **Antrian Lagu** - Sistem queue otomatis dengan tampilan real-time
- ⏱️ **Progress Bar Sync** - Progress bar yang sync dengan durasi lagu sebenarnya
- 👥 **Sistem Moderator** - Kontrol khusus untuk moderator (skip, stop, bypass cooldown)
- ⏳ **Cooldown System** - Mencegah spam request dari user
- 🎯 **Auto-Search YouTube** - Otomatis cari dan putar lagu dari YouTube
- 🔊 **Volume Control** - Atur volume sesuai kebutuhan

## 📸 Preview

```
┌─────────────────────────────────────┐
│ 🟢 Now Playing                      │
│                                     │
│ 🎵 Wildflower                       │
│    Billie Eilish                    │
│    Requested by @username           │
│                                     │
│ ▓▓▓▓▓▓▓▓▓▓░░░░░░░░░░  1:23 / 3:45  │
│                                     │
│ Next Up - Queue                     │
│ 1. Song Title — @user1              │
│ 2. Another Song — @user2            │
│ 3. Cool Track — @user3              │
└─────────────────────────────────────┘
```

## 📖 Dokumentasi

- 📘 [Setup Guide](SETUP.md) - Panduan lengkap instalasi dan konfigurasi
- ❓ [FAQ](FAQ.md) - Pertanyaan yang sering ditanyakan
- 📝 [Changelog](CHANGELOG.md) - Riwayat perubahan dan update
- 🤝 [Contributing](CONTRIBUTING.md) - Panduan untuk kontributor
- ⚖️ [License](LICENSE) - MIT License

## 🚀 Quick Start

### Instalasi

### 1. Requirements

- Python 3.8 atau lebih baru
- VLC Media Player
- pip (Python package manager)

### 2. Install Dependencies

```bash
# Clone repository
git clone https://github.com/Riyansyah78/tiktok-music-bot.git
cd tiktok-music-bot

# Install Python packages
pip install TikTokLive yt-dlp python-vlc

# Install VLC Media Player
# Windows: Download dari https://www.videolan.org/vlc/
# Linux: sudo apt install vlc
# macOS: brew install vlc
```

### 3. Konfigurasi

Edit file `tiktok_music_bot.py` bagian konfigurasi:

```python
TIKTOK_USERNAME  = "username_anda"     # Username TikTok Anda
COOLDOWN_DETIK   = 30                  # Cooldown antar request (detik)
MAX_DURASI       = 360                 # Maksimal durasi lagu (detik)
MAX_QUEUE        = 10                  # Maksimal lagu dalam antrian
OVERLAY_PORT     = 8765                # Port untuk overlay
MODERATOR_LIST   = ["mod1", "mod2"]    # Username moderator
VOLUME           = 20                  # Volume (0-100)
```

## 📖 Cara Menggunakan

### Mode Production (TikTok LIVE)

1. **Jalankan Bot:**
   ```bash
   python tiktok_music_bot.py
   ```

2. **Buka Overlay di Browser:**
   ```
   http://127.0.0.1:8765/
   ```

3. **Tambahkan ke TikTok Live Studio:**
   - Buka TikTok Live Studio
   - Tambahkan Browser Source
   - Masukkan URL: `http://127.0.0.1:8765/`
   - Atur ukuran dan posisi sesuai keinginan

4. **Mulai LIVE:**
   - Bot akan otomatis connect saat Anda mulai LIVE
   - Penonton bisa langsung request lagu!

### Mode Test (Tanpa LIVE)

Untuk testing tanpa harus LIVE:

```bash
python test_bot.py
```

Ketik command langsung di terminal seperti penonton di chat:
```
Chat > !play billie eilish - wildflower
Chat > !queue
Chat > !skip
```

## 🎮 Commands

### Untuk Semua User:

| Command | Deskripsi | Contoh |
|---------|-----------|--------|
| `!play [judul]` | Request lagu | `!play billie eilish - wildflower` |
| `!play [artis - judul]` | Request dengan format artis | `!play The Weeknd - Blinding Lights` |
| `!queue` | Lihat antrian lagu | `!queue` |

### Khusus Moderator:

| Command | Deskripsi |
|---------|-----------|
| `!skip` | Skip lagu yang sedang diputar |
| `!stop` | Stop semua lagu dan clear antrian |
| `!play` | Request tanpa cooldown |

## ⚙️ Konfigurasi Lanjutan

### Mengubah Commands

```python
COMMAND_PLAY  = "!play"   # Ganti dengan command lain, misal: "!lagu"
COMMAND_SKIP  = "!skip"   # Ganti dengan: "!next"
COMMAND_QUEUE = "!queue"  # Ganti dengan: "!list"
COMMAND_STOP  = "!stop"   # Ganti dengan: "!berhenti"
```

### Mengatur Batasan

```python
COOLDOWN_DETIK = 30    # Cooldown per user (detik)
MAX_DURASI     = 360   # Maksimal durasi lagu (detik) - 6 menit
MAX_QUEUE      = 10    # Maksimal lagu dalam antrian
```

### Menambahkan Moderator

```python
MODERATOR_LIST = [
    "moderator1",
    "moderator2", 
    "admin_tiktok"
]
```

**Note:** Gunakan **nickname** TikTok (yang muncul di chat), bukan unique_id!

## 🎨 Kustomisasi Overlay

Edit file `overlay.html` untuk mengubah tampilan:

### Mengubah Warna

```css
:root{
  --bg:#121212;           /* Background */
  --card:#181818;         /* Card background */
  --text:#ffffff;         /* Text color */
  --accent:#1db954;       /* Accent color (hijau Spotify) */
}
```

### Mengubah Posisi

```css
#wrap{
  position:fixed;
  top:32px;    /* Jarak dari atas */
  left:32px;   /* Jarak dari kiri */
  width:360px; /* Lebar overlay */
}
```

### Mengubah Update Interval

```javascript
setInterval(fetchData, 1500); // Update setiap 1.5 detik
```

## 🔧 Troubleshooting

### Bot tidak connect ke LIVE

- Pastikan username TikTok sudah benar
- Pastikan Anda sudah mulai LIVE
- Cek koneksi internet

### Overlay tidak muncul di TikTok Live Studio

- Gunakan `http://127.0.0.1:8765/` bukan `localhost`
- Pastikan bot sudah running
- Refresh browser source di Live Studio

### Lagu tidak diputar

- Pastikan VLC sudah terinstall
- Cek koneksi internet (untuk download dari YouTube)
- Coba lagu dengan durasi lebih pendek

### Overlay lag di TikTok Live

- Kurangi update interval di `overlay.html`
- Matikan animasi yang tidak perlu
- Gunakan browser source dengan hardware acceleration

### Error yt-dlp

```bash
# Update yt-dlp ke versi terbaru
pip install --upgrade yt-dlp
```

## 📁 Struktur File

```
tiktok-music-bot/
├── tiktok_music_bot.py    # Bot utama untuk TikTok LIVE
├── test_bot.py            # Bot untuk testing tanpa LIVE
├── overlay.html           # Overlay visual untuk browser
└── README.md              # Dokumentasi
```

## 🤝 Contributing

Contributions, issues, dan feature requests sangat diterima!

1. Fork repository ini
2. Buat branch baru (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buat Pull Request

## 📝 License

Project ini menggunakan MIT License - lihat file [LICENSE](LICENSE) untuk detail.

## ⚠️ Disclaimer

- Bot ini untuk tujuan edukasi dan hiburan
- Gunakan dengan bijak dan patuhi Terms of Service TikTok
- Pastikan Anda memiliki hak untuk memutar musik di LIVE Anda
- Developer tidak bertanggung jawab atas penyalahgunaan bot ini

## 🙏 Credits

- [TikTokLive](https://github.com/isaackogan/TikTokLive) - TikTok LIVE connection library
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - YouTube downloader
- [python-vlc](https://github.com/oaubert/python-vlc) - VLC Python bindings

## 📧 Support

Jika ada pertanyaan atau butuh bantuan:
- Buat [Issue](https://github.com/Riyansyah78/tiktok-music-bot/issues)

---

⭐ Jangan lupa kasih star jika project ini membantu!

Made with ❤️ for TikTok LIVE streamers
