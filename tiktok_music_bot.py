"""
TikTok Live Music Bot
Fitur: !play, !skip, !queue, antrian lagu, overlay web
"""

import asyncio
import time
import threading
import json
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse

import yt_dlp
import vlc
from TikTokLive import TikTokLiveClient
from TikTokLive.events import CommentEvent, ConnectEvent, DisconnectEvent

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
#   KONFIGURASI - Edit bagian ini
# ============================================================
TIKTOK_USERNAME  = "rrrryn"   # ganti username kamu
COMMAND_PLAY     = "!play"
COMMAND_SKIP     = "!skip"
COMMAND_QUEUE    = "!queue"
COMMAND_STOP     = "!stop"
COOLDOWN_DETIK   = 30        # jeda minimum antar request per user
MAX_DURASI       = 360       # maks durasi lagu (detik) — 6 menit
MAX_QUEUE        = 10        # maks lagu dalam antrian
OVERLAY_PORT     = 8765      # port untuk overlay browser
MODERATOR_LIST   = []        # username moderator yg bisa !skip & !stop tanpa batasan
VOLUME           = 20      # volume VLC (0-100)
# ============================================================

# ── State global ────────────────────────────────────────────
queue_lagu       = []        # list of dict: {title, url, requester, duration}
sedang_putar     = None      # dict lagu yg sedang diputar
player           = vlc.MediaPlayer()
player.audio_set_volume(VOLUME)
last_request     = {}        # {username: timestamp} untuk cooldown
lock             = threading.RLock()
overlay_data     = {
    "now_playing": None,
    "queue": []
}
# ────────────────────────────────────────────────────────────


# ── Overlay HTTP Server ──────────────────────────────────────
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
        pass  # suppress server logs

def jalankan_server():
    try:
        server = HTTPServer(("127.0.0.1", OVERLAY_PORT), OverlayHandler)
        print(f"🌐 Overlay server: http://127.0.0.1:{OVERLAY_PORT}")
        server.serve_forever()
    except Exception as e:
        print(f"❌ Overlay server error: {e}")
# ────────────────────────────────────────────────────────────


# ── YouTube Helper ───────────────────────────────────────────
def cari_youtube(judul: str):
    """Cari lagu di YouTube, return (url_stream, title, duration) atau (None,None,None)."""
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
        print(f"  ⚠️  yt-dlp error: {e}")
    return None, None, None
# ────────────────────────────────────────────────────────────


# ── Player Helper ────────────────────────────────────────────
def update_overlay():
    global overlay_data
    with lock:
        overlay_data = {
            "now_playing": sedang_putar,
            "queue": queue_lagu[:5]   # tampilkan maks 5 di overlay
        }

def putar_berikutnya():
    global sedang_putar, player
    with lock:
        if not queue_lagu:
            sedang_putar = None
            update_overlay()
            print("📭 Antrian kosong.")
            return
        lagu = queue_lagu.pop(0)
        # Tambahkan timestamp kapan lagu mulai
        lagu["started_at"] = time.time()
        sedang_putar = lagu
        update_overlay()

    menit, detik = divmod(lagu["duration"], 60)
    artis_str = f" ({lagu['artist']})" if lagu.get('artist') else ""
    print(f"\n▶  Memutar  : {lagu['title']}{artis_str}")
    print(f"   Request  : @{lagu['requester']}")
    print(f"   Durasi   : {menit}:{detik:02d}")
    print(f"   Antrian  : {len(queue_lagu)} lagu tersisa\n")

    media = vlc.Media(lagu["url"])
    player.set_media(media)
    player.play()

    # Tunggu selesai lalu putar berikutnya
    def tunggu_selesai():
        time.sleep(1)  # Delay awal dikurangi dari 3 detik ke 1 detik
        while player.get_state() not in (vlc.State.Ended, vlc.State.Stopped, vlc.State.Error):
            time.sleep(0.5)  # Check lebih sering (dari 1 detik ke 0.5 detik)
        time.sleep(0.5)  # Delay akhir dikurangi
        putar_berikutnya()

    t = threading.Thread(target=tunggu_selesai, daemon=True)
    t.start()

def skip_lagu():
    global player
    player.stop()
    print("⏭  Lagu di-skip. (thread tunggu_selesai akan memutar berikutnya)")
# ────────────────────────────────────────────────────────────


# ── TikTok Client ────────────────────────────────────────────
client = TikTokLiveClient(unique_id=TIKTOK_USERNAME)

@client.on(ConnectEvent)
async def on_connect(event: ConnectEvent):
    print(f"✅ Terhubung ke LIVE  : {TIKTOK_USERNAME}")
    print(f"   Commands aktif     :")
    print(f"   {COMMAND_PLAY} [judul] → request lagu")
    print(f"   {COMMAND_SKIP}          → skip lagu (moderator)")
    print(f"   {COMMAND_QUEUE}         → lihat antrian")
    print(f"   {COMMAND_STOP}          → stop semua (moderator)\n")

@client.on(DisconnectEvent)
async def on_disconnect(event):
    print("❌ Terputus dari LIVE.")

@client.on(CommentEvent)
async def on_comment(event: CommentEvent):
    global sedang_putar

    raw      = event.comment.strip()
    username = event.user.nickname
    cmd      = raw.lower()
    is_mod   = username in MODERATOR_LIST

    # ── !play ──────────────────────────────────────────────
    if cmd.startswith(COMMAND_PLAY):
        judul = raw[len(COMMAND_PLAY):].strip()
        if not judul:
            return

        # Parse artis - judul
        artis = ""
        if " - " in judul:
            artis, judul = judul.split(" - ", 1)
            artis = artis.strip()
            judul = judul.strip()

        query = f"{artis} {judul}".strip() if artis else judul
        # Cek cooldown
        sekarang = time.time()
        sisa = COOLDOWN_DETIK - (sekarang - last_request.get(username, 0))
        if sisa > 0 and not is_mod:
            print(f"[{username}] Cooldown {int(sisa)}s lagi.")
            return

        # Cek kapasitas antrian
        if len(queue_lagu) >= MAX_QUEUE:
            print(f"[{username}] Antrian penuh ({MAX_QUEUE} lagu).")
            return

        print(f"[{username}] Request: {query} — mencari...")
        last_request[username] = time.time()

        loop = asyncio.get_running_loop()
        url, title, durasi = await loop.run_in_executor(None, cari_youtube, query)

        if not url:
            print(f"  ❌ '{query}' tidak ditemukan / terlalu panjang (maks {MAX_DURASI//60} menit).")
            return

        lagu = {"title": title, "artist": artis, "url": url, "requester": username, "duration": durasi}

        with lock:
            queue_lagu.append(lagu)
            update_overlay()
            print(f"  ✅ Ditambahkan ke antrian (#{len(queue_lagu)}): {title}")

            should_play = sedang_putar is None
        if should_play:
            threading.Thread(target=putar_berikutnya, daemon=True).start()

    # ── !skip ──────────────────────────────────────────────
    elif cmd == COMMAND_SKIP:
        if not is_mod:
            return
        with lock:
            sedang = sedang_putar
        if sedang:
            threading.Thread(target=skip_lagu, daemon=True).start()
        else:
            print(f"[{username}] Tidak ada lagu yang diputar.")

    # ── !queue ─────────────────────────────────────────────
    elif cmd == COMMAND_QUEUE:
        with lock:
            sedang = sedang_putar
            antrian = list(queue_lagu)
        if not sedang and not antrian:
            print(f"[{username}] Antrian kosong.")
        else:
            if sedang:
                print(f"▶ Sekarang : {sedang['title']} (@{sedang['requester']})")
            for i, l in enumerate(antrian, 1):
                print(f"  {i}. {l['title']} (@{l['requester']})")

    # ── !stop ──────────────────────────────────────────────
    elif cmd == COMMAND_STOP:
        if is_mod:
            with lock:
                queue_lagu.clear()
                player.stop()
                sedang_putar = None
                update_overlay()
            print(f"[{username}] ⏹  Semua dihentikan.")
# ────────────────────────────────────────────────────────────


if __name__ == "__main__":
    # Jalankan overlay server di background
    t = threading.Thread(target=jalankan_server, daemon=True)
    t.start()

    print("🎵 TikTok Music Bot starting...")
    print(f"   Username  : {TIKTOK_USERNAME}")
    print(f"   Overlay   : http://127.0.0.1:{OVERLAY_PORT}\n")
    client.run()