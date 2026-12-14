import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

TRT = timezone(timedelta(hours=3))
TODAY = datetime.now(TRT).strftime("%Y-%m-%d")
README_PATH = "README.md"
DIGEST_PATH = "daily_cv_digest.md"

START_MARKER = "<!-- CV_DIGEST:START -->"
END_MARKER = "<!-- CV_DIGEST:END -->"


def fetch_arxiv_papers(max_results: int = 3) -> list[dict]:
    """arXiv üzerinden en güncel Computer Vision / YOLO / OpenCV makalelerini çeker."""
    query = 'cat:cs.CV AND (all:YOLO OR all:OpenCV OR all:"object detection")'
    params = urllib.parse.urlencode(
        {
            "search_query": query,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
            "max_results": max_results,
        }
    )
    url = f"https://export.arxiv.org/api/query?{params}"
    headers = {
        "User-Agent": "daily-cv-radar/1.0 (+https://github.com/kayrabese/daily-cv-radar)"
    }

    xml_data = None
    for attempt in range(1, 4):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=25) as response:
                xml_data = response.read()
            break
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 3:
                wait = attempt * 10
                print(f"arXiv 429 rate limit (deneme {attempt}/3). {wait} sn bekleniyor...")
                time.sleep(wait)
            else:
                print(f"arXiv API hatasi ({e.code}), makale adimi atlanarak devam ediliyor.")
                return []
        except Exception as e:
            if attempt < 3:
                time.sleep(attempt * 5)
            else:
                print(f"arXiv baglanti hatasi ({e}), makale adimi atlanarak devam ediliyor.")
                return []

    if not xml_data:
        return []

    root = ET.fromstring(xml_data)
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    papers = []

    for entry in root.findall("atom:entry", ns):
        title = " ".join(entry.findtext("atom:title", "", ns).split())
        link = entry.findtext("atom:id", "", ns).strip()
        published = entry.findtext("atom:published", "", ns)[:10]
        summary = " ".join(entry.findtext("atom:summary", "", ns).split())
        short_summary = summary[:180].rstrip() + ("..." if len(summary) > 180 else "")

        authors = [
            a.findtext("atom:name", "", ns) for a in entry.findall("atom:author", ns)
        ]
        author_str = ", ".join(authors[:2]) + (" et al." if len(authors) > 2 else "")

        papers.append(
            {
                "title": title,
                "link": link,
                "published": published,
                "authors": author_str,
                "summary": short_summary,
            }
        )

    return papers


def fetch_github_repos(max_results: int = 3) -> list[dict]:
    """Son 7 günde güncellenmiş popüler Computer Vision / YOLO / OpenCV repolarını çeker."""
    week_ago = (datetime.now(TRT) - timedelta(days=7)).strftime("%Y-%m-%d")
    query = f"(yolo OR opencv OR computer-vision) pushed:>={week_ago}"
    params = urllib.parse.urlencode(
        {
            "q": query,
            "sort": "stars",
            "order": "desc",
            "per_page": max_results,
        }
    )
    url = f"https://api.github.com/search/repositories?{params}"

    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "daily-cv-radar/1.0",
    }
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=20) as response:
            data = json.loads(response.read().decode("utf-8"))
    except Exception as e:
        print(f"GitHub API hatasi ({e}), repo adimi atlanarak devam ediliyor.")
        return []

    repos = []
    for item in data.get("items", []):
        desc = item.get("description") or "No description provided."
        repos.append(
            {
                "name": item["full_name"],
                "url": item["html_url"],
                "stars": item["stargazers_count"],
                "language": item.get("language") or "N/A",
                "description": desc[:140].rstrip() + ("..." if len(desc) > 140 else ""),
            }
        )

    return repos


def build_markdown_section(papers: list[dict], repos: list[dict]) -> str:
    """Günlük özeti Markdown formatında oluşturur."""
    lines = [f"### 📅 {TODAY} — Daily Computer Vision Radar", ""]

    lines.append("#### 📄 Latest arXiv Papers (YOLO / OpenCV / Object Detection)")
    if papers:
        for p in papers:
            lines.append(
                f"- **[{p['title']}]({p['link']})** *(Published: {p['published']} | {p['authors']})*"
            )
            lines.append(f"  > {p['summary']}")
    else:
        lines.append("- No new papers fetched today.")

    lines.append("")
    lines.append("#### 💻 Active & Trending GitHub Repositories (Last 7 Days)")
    if repos:
        for r in repos:
            lines.append(
                f"- **[{r['name']}]({r['url']})** — ⭐ `{r['stars']:,}` | `{r['language']}`"
            )
            lines.append(f"  > {r['description']}")
    else:
        lines.append("- No repositories fetched today.")

    return "\n".join(lines)


def update_readme(section: str) -> None:
    """README.md içindeki işaretçilerin arasını güncel özetle değiştirir."""
    if not os.path.exists(README_PATH):
        return

    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    pattern = re.compile(
        f"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        re.DOTALL,
    )
    replacement = f"{START_MARKER}\n{section}\n{END_MARKER}"

    if pattern.search(content):
        updated = pattern.sub(replacement, content)
    else:
        updated = content.rstrip() + "\n\n" + replacement + "\n"

    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(updated)


def update_archive(section: str) -> None:
    """daily_cv_digest.md dosyasının en üstüne bugünün özetini ekler (çift kayıt önler)."""
    header = "# 📡 Daily Computer Vision Digest Archive\n\n"
    existing = ""

    if os.path.exists(DIGEST_PATH):
        with open(DIGEST_PATH, "r", encoding="utf-8") as f:
            existing = f.read()

    if f"### 📅 {TODAY}" in existing:
        print(f"Archive already contains entry for {TODAY}. Skipping archive append.")
        return

    body = existing.replace(header, "", 1).lstrip()
    new_content = f"{header}{section}\n\n---\n\n{body}"

    with open(DIGEST_PATH, "w", encoding="utf-8") as f:
        f.write(new_content)


def main() -> None:
    print(f"Fetching Computer Vision digest for {TODAY}...")
    papers = fetch_arxiv_papers(max_results=3)
    repos = fetch_github_repos(max_results=3)

    section = build_markdown_section(papers, repos)
    update_readme(section)
    update_archive(section)
    print("Digest updated successfully.")


if __name__ == "__main__":
    main()
