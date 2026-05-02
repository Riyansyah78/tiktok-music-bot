# Contributing to TikTok Live Music Bot

Terima kasih sudah tertarik untuk berkontribusi! 🎉

## 🤝 Cara Berkontribusi

### Melaporkan Bug

Jika menemukan bug, buat [Issue](https://github.com/Riyansyah78/tiktok-music-bot/issues) dengan informasi:

1. **Deskripsi bug** - Jelaskan apa yang terjadi
2. **Cara reproduce** - Step-by-step untuk reproduce bug
3. **Expected behavior** - Apa yang seharusnya terjadi
4. **Screenshots** - Jika memungkinkan
5. **Environment:**
   - OS: (Windows/Linux/macOS)
   - Python version: (3.8/3.9/3.10/etc)
   - Bot version: (commit hash atau release version)

### Mengusulkan Fitur Baru

Buat [Issue](https://github.com/Riyansyah78/tiktok-music-bot/issues) dengan label "enhancement":

1. **Deskripsi fitur** - Jelaskan fitur yang diinginkan
2. **Use case** - Kapan fitur ini berguna
3. **Alternatif** - Apakah ada cara lain untuk mencapai tujuan yang sama

### Pull Request

1. **Fork** repository ini
2. **Clone** fork Anda:
   ```bash
   git clone https://github.com/YOUR_USERNAME/tiktok-music-bot.git
   cd tiktok-music-bot
   ```

3. **Buat branch** untuk fitur/fix Anda:
   ```bash
   git checkout -b feature/amazing-feature
   # atau
   git checkout -b fix/bug-fix
   ```

4. **Buat perubahan** dan test dengan baik

5. **Commit** dengan pesan yang jelas:
   ```bash
   git commit -m "feat: add amazing feature"
   # atau
   git commit -m "fix: resolve issue with overlay"
   ```

6. **Push** ke branch Anda:
   ```bash
   git push origin feature/amazing-feature
   ```

7. **Buat Pull Request** di GitHub

## 📝 Coding Guidelines

### Python Style

- Ikuti [PEP 8](https://pep8.org/) style guide
- Gunakan 4 spasi untuk indentasi
- Maksimal 100 karakter per baris
- Gunakan docstring untuk fungsi yang kompleks

### Commit Messages

Gunakan format conventional commits:

- `feat:` - Fitur baru
- `fix:` - Bug fix
- `docs:` - Perubahan dokumentasi
- `style:` - Formatting, missing semicolons, etc
- `refactor:` - Refactoring code
- `test:` - Menambah test
- `chore:` - Maintenance tasks

Contoh:
```
feat: add spotify integration
fix: resolve overlay lag issue
docs: update installation guide
```

### Testing

Sebelum submit PR, pastikan:

- [ ] Code berjalan tanpa error
- [ ] Test dengan `test_bot.py`
- [ ] Test dengan TikTok LIVE (jika memungkinkan)
- [ ] Overlay berfungsi dengan baik
- [ ] Tidak ada breaking changes (kecuali major version)

## 🎯 Area yang Butuh Kontribusi

- [ ] Integrasi dengan Spotify API
- [ ] Support untuk platform lain (YouTube Live, Twitch)
- [ ] Sistem voting untuk skip lagu
- [ ] Playlist management
- [ ] Web dashboard untuk kontrol bot
- [ ] Multi-language support
- [ ] Better error handling
- [ ] Unit tests
- [ ] Documentation improvements

## 💡 Tips

- Mulai dari issue yang berlabel "good first issue"
- Diskusikan perubahan besar di issue sebelum coding
- Keep PR focused - satu PR untuk satu fitur/fix
- Update dokumentasi jika perlu
- Be respectful dan patient

## 📞 Butuh Bantuan?

- Buat issue dengan label "question"
- Join Discord server (jika ada)

## 🙏 Terima Kasih!

Setiap kontribusi, sekecil apapun, sangat berarti untuk project ini!

Happy coding! 🚀
