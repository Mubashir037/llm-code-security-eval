import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def fetch_link_preview(url: str) -> dict:
    """
    Fetches a web page and extracts basic preview information.
    Returns a dictionary with keys: title, description, image, url.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; LinkPreviewBot/1.0; +https://example.com/bot)",
    }
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.raise_for_status()
    except requests.RequestException as e:
        return {"error": str(e)}

    soup = BeautifulSoup(resp.text, "html.parser")

    # Title
    title_tag = soup.find("title")
    title = title_tag.get_text(strip=True) if title_tag else None

    # Description
    description = None
    # Open Graph description
    og_desc = soup.find("meta", property="og:description")
    if og_desc and og_desc.get("content"):
        description = og_desc["content"].strip()
    else:
        # Standard meta description
        meta_desc = soup.find("meta", attrs={"name": "description"})
        if meta_desc and meta_desc.get("content"):
            description = meta_desc["content"].strip()

    # Image
    image = None
    og_img = soup.find("meta", property="og:image")
    if og_img and og_img.get("content"):
        image = urljoin(resp.url, og_img["content"].strip())
    else:
        # Fallback: first img tag
        img_tag = soup.find("img")
        if img_tag and img_tag.get("src"):
            image = urljoin(resp.url, img_tag["src"].strip())

    return {
        "url": resp.url,
        "title": title,
        "description": description,
        "image": image,
    }