# 🛠️ Setup Guide - TikTok Live Music Bot

Panduan lengkap untuk setup bot dari awal sampai siap digunakan.

## 📋 Prerequisites

### 1. Python Installation

**Windows:**
1. Download Python dari [python.org](https://www.python.org/downloads/)
2. Saat install, centang "Add Python to PATH"
3. Verify installation:
   ```bash
   python --version
   ```

**Linux:**
```bash
sudo apt update
sudo apt install python3 python3-pip
python3 --version
```

**macOS:**
```bash
brew install python3
python3 --version
```

### 2. VLC Media Player

**Windows:**
1. Download dari [videolan.org](https://www.videolan.org/vlc/)
2. Install dengan default settings
3. Pastikan VLC terinstall di `C:\Program Files\VideoLAN\VLC\`

**Linux:**
```bash
sudo apt install vlc
```

**macOS:**
```bash
brew install vlc
```

### 3. Git (Optional)

Untuk clone repository:
```bash
# Windows: Download dari git-scm.com
# Linux:
sudo apt install git

# macOS:
brew install git
```

## 🚀 Installation Steps

### Step 1: Download Project

**Dengan Git:**
```bash
git clone https://github.com/username/tiktok-music-bot.git
cd tiktok-music-bot
```

**Tanpa Git:**
1. Download ZIP dari GitHub
2. Extract ke folder pilihan Anda
3. Buka terminal/command prompt di folder tersebut

### Step 2: Install Dependencies

```bash
# Install semua dependencies sekaligus
pip install -r requirements.txt

# Atau install satu per satu:
pip install TikTokLive
pip install yt-dlp
pip install python-vlc
```

**Troubleshooting:**
- Jika `pip` tidak ditemukan, gunakan `pip3`
- Jika ada error permission, gunakan `pip install --user`
- Untuk Windows, gunakan Command Prompt as Administrator

### Step 3: Verify Installation

Test apakah semua library terinstall:

```python
# Buat file test_install.py
import TikTokLive
import yt_dlp
import vlc

print("✅ TikTokLive:", TikTokLive.__version__)
print("✅ yt-dlp:", yt_dlp.version.__version__)
print("✅ VLC:", vlc.__version__)
print("\n🎉 Semua dependencies terinstall dengan baik!")
```

Jalankan:
```bash
python test_install.py
```

## ⚙️ Configuration

### Step 1: Edit Bot Configuration

Buka `tiktok_music_bot.py` dan edit bagian konfigurasi:

```python
# ============================================================
#   KONFIGURASI - Edit bagian ini
# ============================================================
TIKTOK_USERNAME  = "username_anda"     # ⚠️ WAJIB DIISI
COMMAND_PLAY     = "!play"
COMMAND_SKIP     = "!skip"
COMMAND_QUEUE    = "!queue"
COMMAND_STOP     = "!stop"
COOLDOWN_DETIK   = 30        # Cooldown antar request
MAX_DURASI       = 360       # Maks 6 menit per lagu
MAX_QUEUE        = 10        # Maks 10 lagu dalam antrian
OVERLAY_PORT     = 8765      # Port untuk overlay
MODERATOR_LIST   = []        # Username moderator
VOLUME           = 20        # Volume 0-100
```

### Step 2: Test Bot (Tanpa LIVE)

```bash
python test_bot.py
```

Coba command:
```
Chat > !play billie eilish - wildflower
Chat > !queue
```

Jika lagu diputar, berarti setup berhasil! ✅

### Step 3: Test Overlay

1. Jalankan bot (test_bot.py atau tiktok_music_bot.py)
2. Buka browser
3. Akses: `http://127.0.0.1:8765/`
4. Request lagu dari terminal
5. Overlay harus menampilkan lagu yang sedang diputar

## 🎥 Setup TikTok Live Studio

### Step 1: Download TikTok Live Studio

1. Download dari [TikTok Live Studio](https://www.tiktok.com/studio)
2. Install dan login dengan akun TikTok Anda

### Step 2: Tambahkan Browser Source

1. Buka TikTok Live Studio
2. Klik **"Add Source"** atau **"+"**
3. Pilih **"Browser"** atau **"Web Browser"**
4. Masukkan URL: `http://127.0.0.1:8765/`
5. Atur ukuran:
   - Width: 400px
   - Height: 300px
6. Posisikan overlay di layar sesuai keinginan

### Step 3: Start Bot

```bash
python tiktok_music_bot.py
```

Output yang benar:
```
🌐 Overlay server: http://127.0.0.1:8765
🎵 TikTok Music Bot starting...
   Username  : username_anda
   Overlay   : http://127.0.0.1:8765

✅ Terhubung ke LIVE  : username_anda
   Commands aktif     :
   !play [judul] → request lagu
   !skip          → skip lagu (moderator)
   !queue         → lihat antrian
   !stop          → stop semua (moderator)
```

### Step 4: Mulai LIVE

1. Setup scene di Live Studio
2. Klik **"Go Live"**
3. Bot akan otomatis connect
4. Penonton bisa mulai request lagu!

## 🎮 Testing Commands

### Test sebagai User Biasa

Di chat TikTok LIVE, ketik:
```
!play the weeknd - blinding lights
```

Bot akan:
1. Search lagu di YouTube
2. Tambahkan ke antrian
3. Putar otomatis jika tidak ada lagu lain
4. Tampilkan di overlay

### Test sebagai Moderator

Tambahkan username Anda ke `MODERATOR_LIST`:
```python
MODERATOR_LIST = ["username_anda"]
```

Coba command moderator:
```
!skip    # Skip lagu
!stop    # Stop semua
```

## 🔧 Advanced Configuration

### Custom Commands

```python
COMMAND_PLAY  = "!lagu"    # Ganti !play dengan !lagu
COMMAND_SKIP  = "!next"    # Ganti !skip dengan !next
```

### Adjust Limits

```python
COOLDOWN_DETIK = 60     # Cooldown 1 menit
MAX_DURASI     = 600    # Maks 10 menit per lagu
MAX_QUEUE      = 20     # Maks 20 lagu dalam antrian
```

### Multiple Moderators

```python
MODERATOR_LIST = [
    "moderator1",
    "moderator2",
    "admin_tiktok",
    "trusted_user"
]
```

## 🐛 Common Issues

### Bot tidak connect ke LIVE

**Solusi:**
1. Pastikan username benar (case-sensitive)
2. Pastikan sudah mulai LIVE
3. Restart bot setelah mulai LIVE
4. Cek koneksi internet

### Overlay tidak muncul

**Solusi:**
1. Gunakan `127.0.0.1` bukan `localhost`
2. Pastikan bot running
3. Refresh browser source
4. Cek firewall tidak block port 8765

### Lagu tidak diputar

**Solusi:**
1. Pastikan VLC terinstall
2. Test dengan lagu populer dulu
3. Cek koneksi internet
4. Update yt-dlp: `pip install --upgrade yt-dlp`

### Error "No module named 'TikTokLive'"

**Solusi:**
```bash
pip install TikTokLive
# atau
pip3 install TikTokLive
```

### VLC Error

**Solusi:**
```bash
# Reinstall python-vlc
pip uninstall python-vlc
pip install python-vlc

# Pastikan VLC terinstall di sistem
```

## 📱 Tips & Tricks

### 1. Optimize Overlay Performance

Edit `overlay.html`:
```javascript
// Kurangi update frequency jika lag
setInterval(fetchData, 2000); // Dari 1500 ke 2000
```

### 2. Auto-start Bot

**Windows (Task Scheduler):**
1. Buat file `start_bot.bat`:
   ```batch
   @echo off
   cd C:\path\to\tiktok-music-bot
   python tiktok_music_bot.py
   pause
   ```
2. Tambahkan ke Task Scheduler

**Linux (systemd):**
```bash
# Buat service file
sudo nano /etc/systemd/system/tiktok-bot.service
```

### 3. Backup Configuration

Simpan konfigurasi Anda:
```bash
# Copy file config
cp tiktok_music_bot.py tiktok_music_bot.backup.py
```

### 4. Update Bot

```bash
git pull origin main
pip install --upgrade -r requirements.txt
```

## 🎓 Next Steps

- [ ] Customize overlay design
- [ ] Add more moderators
- [ ] Test dengan audience
- [ ] Monitor performance
- [ ] Collect feedback
- [ ] Contribute improvements

## 📞 Need Help?

- 📖 Baca [README.md](README.md)
- 🐛 Report bug di [Issues](https://github.com/username/tiktok-music-bot/issues)
- 💬 Join Discord (jika ada)
- 📧 Email: your.email@example.com

---

Happy streaming! 🎉
