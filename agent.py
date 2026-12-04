import datetime
import json
import os
import feedparser
from google import genai
from image import draw_image

FEEDS = [
    "https://feeds.bbci.co.uk/news/world/rss.xml",
    "https://www.aljazeera.com/xml/rss/all.xml",
    "https://rss.nytimes.com/services/xml/rss/nyt/World.xml",
]

def collect_headlines(per_feed=8):
    items = []
    for url in FEEDS:
        feed = feedparser.parse(url)
        for entry in feed.entries[:per_feed]:
            items.append(f"- {entry.title}: {entry.get('summary', '')[:200]}")
    return "\n".join(items)

def summarize(headlines, date_str):
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    prompt = (
        f"Today is {date_str}. Here are world news items:\n{headlines}\n\n"
        "Pick the 5 most important stories. Return only JSON: "
        '{"title": "short banner title", "stories": [{"headline": "max 8 words", "detail": "max 18 words"}]}'
    )
    resp = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    text = resp.text.strip()
    text = text.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    return json.loads(text)

def main():
    date_str = datetime.date.today().strftime("%A, %d %B %Y")
    headlines = collect_headlines()
    summary = summarize(headlines, date_str)
    draw_image(summary, date_str, "news.png")
    print("Saved news.png")

if __name__ == "__main__":
    main()
