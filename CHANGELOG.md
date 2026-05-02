# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-05-03

### Added
- 🎵 Request lagu dari TikTok LIVE chat dengan command `!play`
- 🎨 Overlay visual dengan design ala Spotify
- 📋 Sistem antrian lagu otomatis
- ⏱️ Progress bar yang sync dengan durasi lagu real-time
- 👥 Sistem moderator dengan privilege khusus
- ⏳ Cooldown system untuk mencegah spam
- 🎯 Auto-search dan download dari YouTube
- 🔊 Volume control
- 🧪 Test mode untuk testing tanpa LIVE
- 📱 Responsive overlay design
- ⚡ Optimasi performa untuk TikTok Live Studio

### Features Detail

#### Commands
- `!play [judul]` - Request lagu
- `!play [artis - judul]` - Request dengan format artis
- `!skip` - Skip lagu (moderator only)
- `!queue` - Lihat antrian
- `!stop` - Stop semua (moderator only)

#### Overlay
- Now Playing card dengan album art placeholder
- Real-time progress bar dengan timestamp
- Queue panel menampilkan 5 lagu berikutnya
- Smooth animations dan transitions
- Auto-update setiap 1.5 detik

#### Configuration
- Customizable cooldown duration
- Maximum song duration limit
- Maximum queue size
- Moderator list
- Volume control
- Custom commands

### Technical
- Python 3.8+ support
- TikTokLive integration
- yt-dlp for YouTube search and download
- VLC for audio playback
- HTTP server for overlay
- Multi-threading for concurrent operations
- Real-time sync with timestamp tracking

### Documentation
- Comprehensive README.md
- Installation guide
- Configuration guide
- Troubleshooting section
- Contributing guidelines
- MIT License

---

## [Unreleased]

### Planned Features
- [ ] Spotify integration
- [ ] Voting system for skip
- [ ] Playlist management
- [ ] Web dashboard
- [ ] Multi-language support
- [ ] Song history
- [ ] User statistics
- [ ] Custom themes for overlay
- [ ] Sound effects
- [ ] Chat notifications

### Known Issues
- None reported yet

---

## How to Update

```bash
# Pull latest changes
git pull origin main

# Update dependencies
pip install --upgrade -r requirements.txt

# Update yt-dlp
pip install --upgrade yt-dlp
```

---

[1.0.0]: https://github.com/Riyansyah78/tiktok-music-bot/releases/tag/v1.0.0
