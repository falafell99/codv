"""
Level 2 - Task 2: Data Scraper
---------------------------------
Scrapes the latest headlines from Hacker News
(https://news.ycombinator.com) using requests + BeautifulSoup
and saves the results to a CSV file.

Install dependencies first:
    pip install requests beautifulsoup4
"""

import csv
import os
from datetime import datetime

import requests
from bs4 import BeautifulSoup

# Target URL — Hacker News front page (no JavaScript required)
TARGET_URL = "https://news.ycombinator.com/"

# Output CSV will be saved next to this script
OUTPUT_FILE = os.path.join(
    os.path.dirname(__file__),
    f"headlines_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
)


def fetch_page(url):
    """
    Download the HTML content of 'url'.
    Returns the response text, or raises an exception on failure.
    """
    headers = {
        # Mimic a real browser so the server doesn't block the request
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0 Safari/537.36"
        )
    }
    response = requests.get(url, headers=headers, timeout=10)
    # Raise an HTTPError for 4xx / 5xx status codes
    response.raise_for_status()
    return response.text


def parse_headlines(html):
    """
    Parse the HTML and extract a list of dicts:
      { "rank": int, "title": str, "url": str, "points": int, "comments": int }
    """
    soup = BeautifulSoup(html, "html.parser")
    items = []

    # Each story on Hacker News lives in a <tr class="athing"> element
    story_rows = soup.find_all("tr", class_="athing")

    for row in story_rows:
        rank_tag = row.find("span", class_="rank")
        title_tag = row.find("span", class_="titleline")

        if not title_tag:
            continue  # Skip rows without a title (adverts, separators, etc.)

        # The main link is the first <a> inside .titleline
        link_tag = title_tag.find("a")
        title = link_tag.get_text(strip=True) if link_tag else "N/A"
        url = link_tag["href"] if link_tag else "N/A"

        # The "subtext" row immediately follows the story row
        subtext = row.find_next_sibling("tr")
        points, comments = 0, 0

        if subtext:
            score_tag = subtext.find("span", class_="score")
            if score_tag:
                # e.g. "142 points" → extract the integer
                points = int(score_tag.get_text(strip=True).split()[0])

            # Comments link is the last <a> in the subtext
            comment_links = subtext.find_all("a")
            if comment_links:
                last_link_text = comment_links[-1].get_text(strip=True)
                if "comment" in last_link_text:
                    comments = int(last_link_text.split()[0])

        rank = rank_tag.get_text(strip=True).rstrip(".") if rank_tag else "?"

        items.append({
            "rank": rank,
            "title": title,
            "url": url,
            "points": points,
            "comments": comments,
        })

    return items


def save_to_csv(items, filepath):
    """Write the list of story dicts to a CSV file."""
    fieldnames = ["rank", "title", "url", "points", "comments"]
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(items)
    print(f"\n💾 Saved {len(items)} headlines to: {filepath}")


def main():
    print("===== Hacker News Scraper =====")
    print(f"Fetching headlines from: {TARGET_URL}\n")

    try:
        html = fetch_page(TARGET_URL)
        headlines = parse_headlines(html)

        if not headlines:
            print("No headlines found. The page structure may have changed.")
            return

        # Display results in the terminal
        print(f"{'Rank':<5} {'Points':<8} {'Comments':<10} Title")
        print("-" * 70)
        for item in headlines:
            # Truncate long titles for readability in the terminal
            title_preview = item["title"][:55] + "…" if len(item["title"]) > 55 else item["title"]
            print(f"{item['rank']:<5} {item['points']:<8} {item['comments']:<10} {title_preview}")

        # Save to CSV
        save_to_csv(headlines, OUTPUT_FILE)

    except requests.exceptions.ConnectionError:
        print("Error: Could not connect. Check your internet connection.")
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
