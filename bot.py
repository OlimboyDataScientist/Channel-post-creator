import feedparser
import requests
import json
import random
import os
from dotenv import load_dotenv
from bs4 import BeautifulSoup

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
CHANNEL = os.getenv("CHANNEL")
POSTED_FILE = "posted.json"

RSS_SOURCES = {
    "🇺🇿 O‘zbekiston": [
        "https://www.gazeta.uz/rss/"
    ],
    "🌍 Dunyo": [
        "https://www.bbc.com/news/rss.xml"
    ],
    "💻 Texnologiya": [
        "https://techcrunch.com/feed/"
    ]
}

def load_posted():
    try:
        with open(POSTED_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_posted(data):
    with open(POSTED_FILE, "w") as f:
        json.dump(data, f)

def ai_rewrite(text, category):
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = f"""
Quyidagi yangilik asosida:

— O‘ZBEK tilida
— Telegram news kanali uchun
— O‘rtacha uzunlikda professional post yoz
— Manba qayerdan olinganini kiritma
Manbani yozma
— Oxirida 4–6 ta HASHTAG yoz
— Hashtaglarda apostrof ` ishlatma
— O‘zbekiston haqida bo‘lsa: #Uzbekiston deb yoz

Mavzu: {category}

Yangilik:
{text}
"""

    payload = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.4
    }

    r = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers=headers,
        json=payload,
        timeout=30
    )

    return r.json()["choices"][0]["message"]["content"]

def send_post(text, image=None):
    if image:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"
        requests.post(url, data={
            "chat_id": CHANNEL,
            "photo": image,
            "caption": text,
            "parse_mode": "HTML",
            "disable_web_page_preview": True
        })
    else:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        requests.post(url, data={
            "chat_id": CHANNEL,
            "text": text,
            "parse_mode": "HTML",
            "disable_web_page_preview": True
        })

def get_image(entry):
    # 1. RSS media
    if hasattr(entry, "media_content"):
        return entry.media_content[0].get("url")

    if hasattr(entry, "media_thumbnail"):
        return entry.media_thumbnail[0].get("url")

    # 2. Agar RSS’da bo‘lmasa → maqola sahifasidan
    try:
        r = requests.get(entry.link, timeout=10)
        soup = BeautifulSoup(r.text, "html.parser")

        # OpenGraph image (eng yaxshi variant)
        og = soup.find("meta", property="og:image")
        if og:
            return og["content"]

        # Oddiy img
        img = soup.find("img")
        if img and img.get("src"):
            return img["src"]

    except:
        pass

    return None

posted = load_posted()

category = random.choice(list(RSS_SOURCES.keys()))
feed_url = random.choice(RSS_SOURCES[category])
feed = feedparser.parse(feed_url)

for entry in feed.entries:
    if entry.link in posted:
        continue

    image = get_image(entry)

    # Agar rasm bo‘lmasa → keyingi yangilik
    if not image:
        print("Rasm topilmadi, keyingi yangilikka o‘tilmoqda...")
        continue

    raw_text = entry.get("summary", entry.title)
    ai_text = ai_rewrite(raw_text, category)

    final_text = f"""#yangiliklar

{ai_text}

<a href="https://t.me/dunyo24_365">👉 Telegram</a>
"""

    send_post(final_text, image)

    posted.append(entry.link)
    save_posted(posted)
    print("Successfull")
    break
