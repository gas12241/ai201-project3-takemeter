"""
Setup:
  pip install praw anthropic

Reddit credentials:
  1. Go to https://www.reddit.com/prefs/apps
  2. Click "create another app" -> choose "script"
  3. Fill in any name/description, redirect URI = http://localhost:8080
  4. Copy the client_id (under the app name) and client_secret

Fill in the four constants below, then run:
  python fetch_comments.py
"""

import praw
import json
import re
import anthropic

REDDIT_CLIENT_ID = "YOUR_CLIENT_ID"
REDDIT_CLIENT_SECRET = "YOUR_CLIENT_SECRET"
REDDIT_USER_AGENT = "ai201_takemeter:v1.0"
ANTHROPIC_API_KEY = "YOUR_ANTHROPIC_API_KEY"

LABEL_PROMPT = """You are a comment classifier for the Valorant professional competitive scene (VCT).

Classify the comment below into exactly one of these three labels:

analysis   - Objective, evidence-based breakdown. The commenter references past games,
             series, stats, or events to reason through a claim.

hot_take   - A claim (even a positive one like "best player ever") with little or no
             evidence. Any evaluative or comparative assertion (best, worst, better than,
             smartest, etc.) without supporting evidence is a hot_take — even if it was
             triggered by watching a live event.

reaction   - Purely emotional outburst with ZERO claims. No assertions about quality,
             ranking, or comparison. The moment any such assertion appears, it is hot_take.

Edge case rule: if the comment makes any claim without evidence, label it hot_take even
if it was emotionally triggered by a match or play.

Reply with only the label — one of: analysis, hot_take, reaction
"""

VALID_LABELS = {"analysis", "hot_take", "reaction"}


def get_submission_id(url):
    match = re.search(r"/comments/([a-z0-9]+)/", url)
    return match.group(1) if match else None


def label_comment(client, body):
    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=10,
        messages=[{"role": "user", "content": f"{LABEL_PROMPT}\n\nComment: {body}"}],
    )
    label = message.content[0].text.strip().lower()
    return label if label in VALID_LABELS else "hot_take"


def process(url_file, output_file):
    with open(url_file) as f:
        entries = json.load(f)

    reddit = praw.Reddit(
        client_id=REDDIT_CLIENT_ID,
        client_secret=REDDIT_CLIENT_SECRET,
        user_agent=REDDIT_USER_AGENT,
    )
    client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

    results = []
    for entry in entries:
        url = entry.get("url") or entry.get("URL")
        source = entry.get("source") or entry.get("Source", "")
        submission_id = get_submission_id(url)
        if not submission_id:
            print(f"Could not parse ID from: {url}")
            continue

        print(f"\n--- {source} ---")
        submission = reddit.submission(id=submission_id)
        submission.comments.replace_more(limit=0)

        for comment in submission.comments.list():
            body = comment.body.strip()
            if body in {"[deleted]", "[removed]"} or not body:
                continue
            label = label_comment(client, body)
            results.append({"comment": body, "label": label})
            print(f"  [{label}] {body[:80]}{'...' if len(body) > 80 else ''}")

    with open(output_file, "w") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\nWrote {len(results)} comments to {output_file}")


if __name__ == "__main__":
    process("test_urls.json", "test_comments.json")
    process("train_urls.json", "train_comments.json")
