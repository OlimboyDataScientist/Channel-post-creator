# 📰 Telegram AI News Bot (RSS → AI → Telegram)

This bot automatically:

**Reads news from RSS feeds → rewrites in Uzbek using AI → posts to a Telegram channel with an image.**

Designed for running a fully automated Telegram news channel.

---

## ⚙️ How It Works

1. Reads multiple RSS sources (Uzbekistan, World, Tech, AI)
2. Finds a news item **with an image**
3. Extracts summary text
4. Sends it to OpenAI for **Uzbek Telegram-style rewrite**
5. Posts to your Telegram channel
6. Saves posted links to avoid duplicates

---

## 📁 Files

```
main.py
posted.json
.env
```

---

## 🔐 .env Configuration

Create a `.env` file:

```
BOT_TOKEN=your_telegram_bot_token
OPENAI_API_KEY=your_openai_key
CHANNEL=@your_channel_username
```

---

## 📦 Requirements

```bash
pip install feedparser requests python-dotenv beautifulsoup4
```

---

## ▶️ Run

```bash
python main.py
```

The bot will:

* Find fresh news
* Rewrite it in Uzbek
* Post with image to Telegram

---

## 🧠 Features

* Multiple RSS categories
* Image extraction from RSS or article page
* Duplicate protection (`posted.json`)
* AI-rewritten professional posts
* Fully automatic workflow

---

## 🚀 Use Case

Perfect for:

* Telegram news channels
* Tech / AI / World news pages
* Automated content posting

---

## 👤 Author

Olimboy Qazoqov
