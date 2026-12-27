import os, json, time, urllib.request

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}"

def send(chat_id, text):
    data = json.dumps({"chat_id": chat_id, "text": text}).encode()
    req = urllib.request.Request(API + "/sendMessage", data=data, headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req)

def reply(text):
    t = text.strip()
    if t == "/start":
        return "هلا فيك 👋 أنا بوتك، اكتب لي وأرد عليك"
    if "سلام" in t:
        return "وعليكم السلام ورحمة الله 👋"
    if "كيفك" in t or "كيف حالك" in t:
        return "بخير الحمدلله 😊 انت كيفك؟"
    if "اسمك" in t:
        return "أنا بوتك اللي سويته بنفسك 🤖"
    if "شكرا" in t:
        return "العفو 🌹"
    return f"وصلتني رسالتك: {t}\nأنا شغال وأرد عليك ✅"

offset = 0
while True:
    try:
        with urllib.request.urlopen(f"{API}/getUpdates?timeout=30&offset={offset}") as r:
            updates = json.load(r)["result"]
        for u in updates:
            offset = u["update_id"] + 1
            msg = u.get("message", {})
            if "text" in msg:
                send(msg["chat"]["id"], reply(msg["text"]))
    except Exception as e:
        print(e)
        time.sleep(5)
