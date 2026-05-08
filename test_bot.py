"""
TikTok Music Bot — MODE TEST
Jalankan ini untuk test tanpa harus LIVE.
Ketik command langsung di terminal seperti penonton di chat.
"""

import time
import threading
import json
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse

import yt_dlp
import vlc

# Auto-detect deno for yt-dlp JS runtime
try:
    from deno import find_deno_bin
    _deno_path = find_deno_bin()
    if _deno_path:
        yt_dlp.utils._JS_RUNTIME_PATH = _deno_path
except Exception:
    pass

_DIR = Path(__file__).parent.resolve()

# ============================================================
#   KONFIGURASI (sama seperti di tiktok_music_bot.py)
# ============================================================
COMMAND_PLAY   = "!play"
COMMAND_SKIP   = "!skip"
COMMAND_QUEUE  = "!queue"
COMMAND_STOP   = "!stop"
COOLDOWN_DETIK = 30
MAX_DURASI     = 360
MAX_QUEUE      = 10
OVERLAY_PORT   = 8765
VOLUME         = 25      # volume VLC (0-100)
TEST_USERNAME  = "tester"   # nama user simulasi
# ============================================================

# ── State global ─────────────────────────────────────────────
queue_lagu   = []
sedang_putar = None
player       = vlc.MediaPlayer()
player.audio_set_volume(VOLUME)
last_request = {}
overlay_data = {"now_playing": None, "queue": []}
lock         = threading.RLock()  # reentrant lock untuk hindari deadlock
# ─────────────────────────────────────────────────────────────


# ── Overlay Server ────────────────────────────────────────────
class OverlayHandler(SimpleHTTPRequestHandler):
    def _send_cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")

    def do_OPTIONS(self):
        self.send_response(204)
        self._send_cors_headers()
        self.end_headers()

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/data":
            with lock:
                data = json.dumps(overlay_data).encode()
            try:
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self._send_cors_headers()
                self.end_headers()
                self.wfile.write(data)
            except ConnectionAbortedError:
                pass
        elif path in ("/", "/index.html", "/overlay.html"):
            try:
                with open(_DIR / "overlay.html", "rb") as f:
                    content = f.read()
                try:
                    self.send_response(200)
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                    self._send_cors_headers()
                    self.end_headers()
                    self.wfile.write(content)
                except ConnectionAbortedError:
                    pass
            except Exception as e:
                self.send_error(500, str(e))
        else:
            self.send_error(404)

    def log_message(self, format, *args):
        pass

def jalankan_server():
    try:
        server = HTTPServer(("127.0.0.1", OVERLAY_PORT), OverlayHandler)
        print(f"🌐 Overlay server: http://127.0.0.1:{OVERLAY_PORT}")
        server.serve_forever()
    except Exception as e:
        print(f"❌ Overlay server error: {e}")
# ─────────────────────────────────────────────────────────────


# ── YouTube Helper ────────────────────────────────────────────
def cari_youtube(judul: str):
    ydl_opts = {
        "format": "bestaudio/best",
        "quiet": True,
        "noplaylist": True,
        "match_filter": yt_dlp.utils.match_filter_func(f"duration <= {MAX_DURASI}"),
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f"ytsearch1:{judul}", download=False)
            if info and "entries" in info and info["entries"]:
                entry = info["entries"][0]
                return entry["url"], entry["title"], entry["duration"]
    except Exception as e:
        print(f"  ⚠️  Error: {e}")
    return None, None, None
# ─────────────────────────────────────────────────────────────


# ── Player ────────────────────────────────────────────────────
def update_overlay():
    global overlay_data
    with lock:
        overlay_data = {"now_playing": sedang_putar, "queue": queue_lagu[:5]}

def putar_berikutnya():
    global sedang_putar
    with lock:
        if not queue_lagu:
            sedang_putar = None
            update_overlay()
            print("\n📭 Antrian kosong. Ketik !play [judul] untuk request lagu.\n")
            return

        lagu = queue_lagu.pop(0)
        # Tambahkan timestamp kapan lagu mulai
        lagu["started_at"] = time.time()
        sedang_putar = lagu
        update_overlay()

    menit, detik = divmod(lagu["duration"], 60)
    artis_str = f" ({lagu['artist']})" if lagu.get('artist') else ""
    print(f"\n{'='*50}")
    print(f"▶  Memutar  : {lagu['title']}{artis_str}")
    print(f"   Requester: @{lagu['requester']}")
    print(f"   Durasi   : {menit}:{detik:02d}")
    print(f"   Antrian  : {len(queue_lagu)} lagu tersisa")
    print(f"{'='*50}\n")

    media = vlc.Media(lagu["url"])
    player.set_media(media)
    player.play()

    def tunggu_selesai():
        time.sleep(1)  # Delay awal dikurangi dari 3 detik ke 1 detik
        while player.get_state() not in (vlc.State.Ended, vlc.State.Stopped, vlc.State.Error):
            time.sleep(0.5)  # Check lebih sering (dari 1 detik ke 0.5 detik)
        time.sleep(0.5)  # Delay akhir dikurangi
        putar_berikutnya()

    threading.Thread(target=tunggu_selesai, daemon=True).start()

def skip_lagu():
    player.stop()
    print("⏭  Lagu di-skip. (thread tunggu_selesai akan memutar berikutnya)")
# ─────────────────────────────────────────────────────────────


# ── Proses Command ────────────────────────────────────────────
def proses_command(raw: str, username: str = TEST_USERNAME):
    global sedang_putar
    cmd = raw.strip().lower()

    # ── !play ─────────────────────────────────────────────
    if cmd.startswith(COMMAND_PLAY):
        judul = raw.strip()[len(COMMAND_PLAY):].strip()
        if not judul:
            print("  ⚠️  Tulis judul lagunya! Contoh: !play billie eilish - wildflower")
            return

        # Parse artis - judul
        artis = ""
        if " - " in judul:
            artis, judul = judul.split(" - ", 1)
            artis = artis.strip()
            judul = judul.strip()

        query = f"{artis} {judul}".strip() if artis else judul

        sekarang = time.time()
        sisa = COOLDOWN_DETIK - (sekarang - last_request.get(username, 0))
        if sisa > 0:
            print(f"  ⏳ Cooldown! Tunggu {int(sisa)} detik lagi.")
            return

        if len(queue_lagu) >= MAX_QUEUE:
            print(f"  ❌ Antrian penuh ({MAX_QUEUE} lagu).")
            return

        print(f"  🔍 Mencari: {query} ...")
        last_request[username] = time.time()

        url, title, durasi = cari_youtube(query)
        if not url:
            print(f"  ❌ '{query}' tidak ditemukan atau durasi > {MAX_DURASI//60} menit.")
            return

        lagu = {"title": title, "artist": artis, "url": url, "requester": username, "duration": durasi}
        with lock:
            queue_lagu.append(lagu)
            update_overlay()
            print(f"  ✅ Ditambahkan ke antrian (#{len(queue_lagu)}): {title}")
            if sedang_putar is None:
                threading.Thread(target=putar_berikutnya, daemon=True).start()

    # ── !skip ─────────────────────────────────────────────
    elif cmd == COMMAND_SKIP:
        with lock:
            sedang = sedang_putar
        if sedang:
            threading.Thread(target=skip_lagu, daemon=True).start()
        else:
            print("  ℹ️  Tidak ada lagu yang sedang diputar.")

    # ── !queue ────────────────────────────────────────────
    elif cmd == COMMAND_QUEUE:
        with lock:
            sedang = sedang_putar
            antrian = list(queue_lagu)
        if not sedang and not antrian:
            print("  ℹ️  Antrian kosong.")
        else:
            if sedang:
                m, s = divmod(sedang["duration"], 60)
                print(f"  ▶ Sekarang : {sedang['title']} ({m}:{s:02d}) — @{sedang['requester']}")
            if antrian:
                print("  📋 Antrian :")
                for i, l in enumerate(antrian, 1):
                    m, s = divmod(l["duration"], 60)
                    print(f"     {i}. {l['title']} ({m}:{s:02d}) — @{l['requester']}")

    # ── !stop ─────────────────────────────────────────────
    elif cmd == COMMAND_STOP:
        with lock:
            queue_lagu.clear()
            player.stop()
            sedang_putar = None
            update_overlay()
        print("  ⏹  Semua dihentikan.")

    else:
        print(f"  ❓ Command tidak dikenal: '{raw}'")
        print(f"     Gunakan: {COMMAND_PLAY} [judul] | {COMMAND_SKIP} | {COMMAND_QUEUE} | {COMMAND_STOP}")
# ─────────────────────────────────────────────────────────────


# ── Main ──────────────────────────────────────────────────────
if __name__ == "__main__":
    # Start overlay server
    threading.Thread(target=jalankan_server, daemon=True).start()

    print("╔══════════════════════════════════════════╗")
    print("║      🎵 MUSIC BOT — MODE TEST            ║")
    print("╠══════════════════════════════════════════╣")
    print("║  Ketik command seperti penonton di chat  ║")
    print("║                                          ║")
    print("║  !play [judul]  → request lagu           ║")
    print("║  !skip          → skip lagu              ║")
    print("║  !queue         → lihat antrian          ║")
    print("║  !stop          → hentikan semua         ║")
    print("║  exit           → keluar                 ║")
    print("╠══════════════════════════════════════════╣")
    print(f"║  Overlay: http://127.0.0.1:{OVERLAY_PORT}        ║")
    print("╚══════════════════════════════════════════╝\n")

    while True:
        try:
            inp = input("Chat > ").strip()
            if not inp:
                continue
            if inp.lower() == "exit":
                print("👋 Bot dihentikan.")
                break
            proses_command(inp)
        except KeyboardInterrupt:
            print("\n👋 Bot dihentikan.")
            break