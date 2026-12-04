import datetime
import json
import feedparser
import anthropic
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
    client = anthropic.Anthropic()
    prompt = (
        f"Today is {date_str}. Here are world news items:\n{headlines}\n\n"
        "Pick the 5 most important stories. Return only JSON: "
        '{"title": "short banner title", "stories": [{"headline": "max 8 words", "detail": "max 18 words"}]}'
    )
    msg = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}],
    )
    return json.loads(msg.content[0].text)

def main():
    date_str = datetime.date.today().strftime("%A, %d %B %Y")
    headlines = collect_headlines()
    summary = summarize(headlines, date_str)
    draw_image(summary, date_str, "news.png")
    print("Saved news.png")

if __name__ == "__main__":
    main()
