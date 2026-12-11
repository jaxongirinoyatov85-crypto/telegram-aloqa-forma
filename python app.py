import os
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse
import urllib.request
import json
import ssl
import html
from datetime import datetime

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
CHAT_ID = os.environ.get("CHAT_ID", "")
PORT = int(os.environ.get("PORT", 5000))
MANZIL = "Samarqand Viloyati Jomboy tumani Sharof Rashidov koʻchasi 82 uy"
ALOQA_TEL = "+998 93 349 51 31"

HTML_KOD_SHABLON = """<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Biz bilan aloqa</title>
  <style>
    :root {
      --bg: #eef2f6;
      --card: #ffffff;
      --text: #0f172a;
      --muted: #64748b;
      --border: #cbd5e1;
      --accent: #2563eb;
      --accent-hover: #1d4ed8;
      --ring: rgba(37, 99, 235, 0.18);
      --chip-bg: #f1f5f9;
    }
    body.dark {
      --bg: #0b1120;
      --card: #111827;
      --text: #f8fafc;
      --muted: #94a3b8;
      --border: #273549;
      --accent: #3b82f6;
      --accent-hover: #2563eb;
      --ring: rgba(59, 130, 246, 0.25);
      --chip-bg: #1e293b;
    }
    * { box-sizing: border-box; font-family: system-ui, -apple-system, sans-serif; }
    body {
      background: var(--bg);
      color: var(--text);
      padding: 20px;
      margin: 0;
      transition: background 0.25s ease, color 0.25s ease;
    }
    .box {
      max-width: 520px;
      margin: 24px auto;
      background: var(--card);
      padding: 28px;
      border-radius: 18px;
      border: 1px solid var(--border);
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.08);
    }
    .top-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      margin-bottom: 8px;
    }
    h2 {
      margin: 0;
      font-size: 22px;
      letter-spacing: -0.2px;
    }
    .subtitle {
      margin: 0 0 20px;
      font-size: 14px;
      color: var(--muted);
    }
    .theme-btn {
      background: var(--chip-bg);
      border: 1px solid var(--border);
      color: var(--text);
      padding: 7px 12px;
      border-radius: 999px;
      cursor: pointer;
      font-size: 13px;
      font-weight: 600;
      white-space: nowrap;
    }
    label {
      display: block;
      font-weight: 600;
      font-size: 14px;
      color: var(--text);
      margin-top: 14px;
    }
    input, select, textarea {
      width: 100%;
      padding: 12px 14px;
      margin-top: 6px;
      border: 1px solid var(--border);
      border-radius: 10px;
      font-size: 15px;
      background: var(--card);
      color: var(--text);
      outline: none;
      transition: border-color 0.2s, box-shadow 0.2s;
    }
    input:focus, select:focus, textarea:focus {
      border-color: var(--accent);
      box-shadow: 0 0 0 4px var(--ring);
    }
    .templates {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 8px;
    }
    .chip {
      background: var(--chip-bg);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 999px;
      padding: 5px 11px;
      font-size: 12px;
      cursor: pointer;
    }
    .chip:hover {
      border-color: var(--accent);
    }
    .meta-row {
      display: flex;
      justify-content: space-between;
      font-size: 12px;
      color: var(--muted);
      margin-top: 6px;
    }
    .submit-btn {
      width: 100%;
      padding: 14px;
      background: var(--accent);
      color: #ffffff;
      border: none;
      border-radius: 11px;
      font-size: 16px;
      font-weight: 700;
      cursor: pointer;
      margin-top: 20px;
    }
    .submit-btn:hover {
      background: var(--accent-hover);
    }
    .submit-btn:disabled {
      opacity: 0.65;
      cursor: not-allowed;
    }
    .msg-ok {
      padding: 12px 14px;
      background: #dcfce7;
      color: #166534;
      border-radius: 10px;
      margin-bottom: 16px;
      text-align: center;
      font-weight: 600;
    }
    .msg-err {
      padding: 12px 14px;
      background: #fee2e2;
      color: #991b1b;
      border-radius: 10px;
      margin-bottom: 16px;
      text-align: center;
      font-weight: 600;
    }
    .info-box {
      margin-top: 20px;
      padding: 14px 16px;
      border-radius: 12px;
      background: var(--chip-bg);
      border: 1px solid var(--border);
      font-size: 13px;
      line-height: 1.6;
    }
    .info-item {
      margin: 4px 0;
    }
    .info-item a {
      color: var(--accent);
      text-decoration: none;
      font-weight: 600;
    }
  </style>
</head>
<body>
  <div class="box">
    <div class="top-bar">
      <h2>Biz bilan bog‘laning</h2>
      <button type="button" class="theme-btn" id="themeBtn" onclick="toggleTheme()">🌙 Tun</button>
    </div>
    <p class="subtitle">Savol yoki taklifingizni yuboring — xabar darhol Telegramga yetkaziladi.</p>

    {XABAR}

    <form method="POST" onsubmit="handleSubmit()">
      <label>Ismingiz</label>
      <input type="text" name="name" placeholder="Ismingizni kiriting" required>

      <label>Telefon yoki Email</label>
      <input type="text" name="email" placeholder="+998... yoki example@mail.uz" required>

      <label>Mavzu</label>
      <select name="subject">
        <option value="Umumiy savol">Umumiy savol</option>
        <option value="Taklif">Taklif</option>
        <option value="Hamkorlik">Hamkorlik</option>
        <option value="Texnik yordam">Texnik yordam</option>
        <option value="Narxlar va xizmatlar">Narxlar va xizmatlar</option>
        <option value="Shikoyat">Shikoyat</option>
      </select>

      <label>Muhimlik darajasi</label>
      <select name="priority">
        <option value="🟢 Oddiy">🟢 Oddiy</option>
        <option value="🟡 Muhim">🟡 Muhim</option>
        <option value="🔴 Shoshilinch">🔴 Shoshilinch</option>
      </select>

      <label>Xabaringiz</label>
      <div class="templates">
        <button type="button" class="chip" onclick="setText('Assalomu alaykum! Batafsil maʼlumot olmoqchi edim.')">Maʼlumot so‘rash</button>
        <button type="button" class="chip" onclick="setText('Assalomu alaykum! Sizga hamkorlik bo‘yicha taklifim bor.')">Hamkorlik</button>
        <button type="button" class="chip" onclick="setText('Assalomu alaykum! Menga tezkor yordam kerak.')">Yordam</button>
      </div>
      <textarea name="message" id="msgInput" rows="4" maxlength="500" placeholder="Fikringizni yozing..." oninput="updateCounter()" required></textarea>
      <div class="meta-row">
        <span>Maksimal 500 belgi</span>
        <span><span id="count">0</span> / 500</span>
      </div>

      <button type="submit" class="submit-btn" id="submitBtn">Xabarni yuborish</button>
    </form>

    <div class="info-box">
      <div class="info-item">📍 <b>Manzil:</b> {MANZIL}</div>
      <div class="info-item">📞 <b>Telefon:</b> <a href="tel:{ALOQA_TEL_LINK}">{ALOQA_TEL}</a></div>
    </div>
  </div>

  <script>
    const savedTheme = localStorage.getItem("theme");
    if (savedTheme === "dark") {
      document.body.classList.add("dark");
      document.getElementById("themeBtn").innerText = "☀️ Kun";
    }

    function toggleTheme() {
      document.body.classList.toggle("dark");
      const isDark = document.body.classList.contains("dark");
      localStorage.setItem("theme", isDark ? "dark" : "light");
      document.getElementById("themeBtn").innerText = isDark ? "☀️ Kun" : "🌙 Tun";
    }

    function updateCounter() {
      const len = document.getElementById("msgInput").value.length;
      document.getElementById("count").innerText = len;
    }

    function setText(sample) {
      const area = document.getElementById("msgInput");
      area.value = sample;
      updateCounter();
      area.focus();
    }

    function handleSubmit() {
      const btn = document.getElementById("submitBtn");
      btn.disabled = true;
      btn.innerText = "Yuborilmoqda...";
    }
  </script>
</body>
</html>"""


def sahifa_html(xabar=""):
    tel_toza = "".join(ch for ch in ALOQA_TEL if ch.isdigit() or ch == "+")
    return (
        HTML_KOD_SHABLON
        .replace("{XABAR}", xabar)
        .replace("{MANZIL}", html.escape(MANZIL))
        .replace("{ALOQA_TEL}", html.escape(ALOQA_TEL))
        .replace("{ALOQA_TEL_LINK}", html.escape(tel_toza))
    )


class AloqaServer(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        try:
            self.wfile.write(sahifa_html("").encode("utf-8"))
        except BrokenPipeError:
            pass

    def do_POST(self):
        uzunlik = int(self.headers.get("Content-Length", 0))
        post_data = self.rfile.read(uzunlik).decode("utf-8")
        malumotlar = urllib.parse.parse_qs(post_data)

        name = html.escape(malumotlar.get("name", [""])[0].strip())
        email = html.escape(malumotlar.get("email", [""])[0].strip())
        subject = html.escape(malumotlar.get("subject", [""])[0].strip())
        priority = html.escape(malumotlar.get("priority", [""])[0].strip())
        message = html.escape(malumotlar.get("message", [""])[0].strip())
        vaqt = datetime.now().strftime("%d.%m.%Y %H:%M")

        text = (
            f"📩 <b>Yangi murojaat!</b>\n"
            f"🕒 <b>Vaqt:</b> {vaqt}\n"
            f"⚡ <b>Daraja:</b> {priority}\n\n"
            f"👤 <b>Ism:</b> {name}\n"
            f"📞 <b>Aloqa:</b> {email}\n"
            f"📌 <b>Mavzu:</b> {subject}\n"
            f"💬 <b>Xabar:</b>\n{message}"
        )

        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        data = json.dumps({"chat_id": CHAT_ID, "text": text, "parse_mode": "HTML"}).encode("utf-8")

        try:
            ctx = ssl._create_unverified_context()
            req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
            urllib.request.urlopen(req, timeout=10, context=ctx)
            holat = '<div class="msg-ok">✅ Xabaringiz muvaffaqiyatli yuborildi!</div>'
        except Exception as e:
            print("Xato:", e, flush=True)
            holat = '<div class="msg-err">❌ Xatolik! ID yoki internetni tekshiring.</div>'

        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        try:
            self.wfile.write(sahifa_html(holat).encode("utf-8"))
        except BrokenPipeError:
            pass


print(f"Server ishga tushdi: http://0.0.0.0:{PORT}", flush=True)
HTTPServer(("0.0.0.0", PORT), AloqaServer).serve_forever()
      
