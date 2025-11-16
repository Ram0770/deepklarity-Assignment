import requests
from bs4 import BeautifulSoup

class ScrapeException(Exception):
    pass


def scrape_wikipedia(url: str):
    resp = requests.get(url, headers={"User-Agent": "ai-quiz-generator/1.0"})
    if resp.status_code != 200:
        raise ScrapeException(f"Failed to fetch article (status={resp.status_code})")

    soup = BeautifulSoup(resp.text, "html.parser")

    title_tag = soup.find('h1', id='firstHeading')
    title = title_tag.get_text(strip=True) if title_tag else ''

    content_div = soup.find(id='mw-content-text')
    if not content_div:
        content_div = soup.find('div', role='main')

    if not content_div:
        raise ScrapeException('No content section found on this page')

    for sup in content_div.find_all('sup'):
        sup.decompose()
    for table in content_div.find_all('table'):
        table.decompose()

    paragraphs = content_div.find_all('p')
    text = '\n\n'.join([p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True)])
    cleaned = text.strip()

    if not cleaned:
        raise ScrapeException('No content could be extracted from this page')

    return title, cleaned
