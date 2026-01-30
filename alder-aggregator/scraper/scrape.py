import requests
from bs4 import BeautifulSoup
import os
import re
from datetime import datetime
import unicodedata

# Configuration
BASE_URL = "https://www.cityofmadison.com"
OUTPUT_DIR = "content/posts"

ALDERS = {
    1: {"name": "John W. Duncan", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district1.jpg"},
    2: {"name": "Will Ochowicz", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district2.jpg"},
    3: {"name": "Derek Field", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district3.jpg"},
    4: {"name": "Michael E. Verveer", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district4.jpg"},
    5: {"name": "Regina M. Vidaver", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district5.jpg"},
    6: {"name": "Davy Mayer", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district6.jpg"},
    7: {"name": "Badri Lankella", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district7.jpg"},
    8: {"name": "MGR Govindarajan", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district8.jpg"},
    9: {"name": "Joann Pritchett", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district9.jpg"},
    10: {"name": "Yannette Figueroa Cole", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district10.jpg"},
    11: {"name": "Bill Tishler", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district11.jpg"},
    12: {"name": "Julia Matthews", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district12.jpg"},
    13: {"name": "Tag Evers", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district13.jpg"},
    14: {"name": "Isadore Knox Jr.", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district14.jpg"},
    15: {"name": "Dina Nina Martinez-Rutherford", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district15.jpg"},
    16: {"name": "Sean O'Brien", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district16.jpg"},
    17: {"name": "Sabrina V. Madison", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district17.jpg"},
    18: {"name": "Carmella Glenn", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district18.jpg"},
    19: {"name": "John P. Guequierre", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district19.jpg"},
    20: {"name": "Barbara Harrington-McKinney", "photo_url": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district20.jpg"},
}

def slugify(text):
    text = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode('utf-8')
    text = re.sub(r'[^\w\s-]', '', text).lower()
    return re.sub(r'[-\s]+', '-', text).strip('-')

def clean_text(text):
    if not text:
        return ""
    return re.sub(r'\s+', ' ', text).strip()


def scrape_post(post_url, district_id, alder_info):
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
        response = requests.get(post_url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')

        # Selectors from SCRAPING_INFO.md
        title_elem = soup.select_one('#block-city-front-content h1')
        body_elem = soup.select_one('#block-city-front-content .body')
        date_elem = soup.select_one('#block-city-front-content .date-posted time')

        if not title_elem or not body_elem or not date_elem:
            print(f"Skipping {post_url}: Missing content")
            return

        title = clean_text(title_elem.get_text())
        content = str(body_elem) # Keep HTML
        date_str = date_elem.get('datetime')
        
        # Format date for filename and frontmatter
        date_obj = datetime.fromisoformat(date_str)
        formatted_date = date_obj.strftime('%Y-%m-%d')
        
        slug = slugify(title)
        filename = f"{formatted_date}-{slug}.md"
        district_dir = os.path.join(OUTPUT_DIR, f"district{district_id}")
        os.makedirs(district_dir, exist_ok=True)
        filepath = os.path.join(district_dir, filename)

        # Frontmatter
        frontmatter = f"""---
title: "{title}"
date: {date_str}
alder: "{alder_info['name']}"
district: {district_id}
original_url: "{post_url}"
images: ["{alder_info['photo_url']}"]
---

{content}
"""
        with open(filepath, 'w') as f:
            f.write(frontmatter)

        print(f"Saved: {filepath}")

    except Exception as e:
        print(f"Error scraping {post_url}: {e}")

def scrape_district(district_id):
    url = f"{BASE_URL}/council/district{district_id}/blog"
    print(f"Scraping District {district_id}: {url}")
    
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')

        # List of posts
        post_links = soup.select('#block-city-front-content .content-blog-summary .cards li .article-title a')
        
        if not post_links:
            print(f"No posts found for District {district_id}")
            return

        for link in post_links:
            href = link.get('href')
            if href:
                full_url = BASE_URL + href
                scrape_post(full_url, district_id, ALDERS[district_id])

    except Exception as e:
        print(f"Error scraping district {district_id}: {e}")

def generate_author_pages():
    for district_id, info in ALDERS.items():
        # Using "alders" taxonomy or just organizing by folder. 
        # The prompt implies "content/authors/districtX/_index.md" or similar.
        # Let's stick to a structure that works with Blowfish. 
        # If we want them to show up as "alders" taxonomy, we might need a different structure,
        # but the prompt says "content/authors/districtX/_index.md". 
        # Let's try to match the "Live Build" description: "content/authors/districtX/_index.md"
        # Wait, the prompt says "content/authors/districtX/_index.md".
        
        # However, to be safe and consistent with typical Hugo, let's put it in `content/alders/district{id}` 
        # if we want to use the "alder" taxonomy defined in hugo.yaml (line 6: alder: alders).
        # Actually, let's stick to the prompt's likely intent which is just making a nice page.
        # The prompt says: "content/authors/districtX/_index.md".
        
        dir_path = os.path.join("content", "authors", f"district{district_id}")
        os.makedirs(dir_path, exist_ok=True)
        file_path = os.path.join(dir_path, "_index.md")
        
        # HTML with inline CSS as requested
        img_html = f'<img src="{info["photo_url"]}" style="border-radius: 50%; width: 200px; height: 200px; object-fit: cover; display: block; margin: 0 auto 2rem auto;">'
        
        content = f"""---
title: "{info['name']}"
layout: "background"
description: "District {district_id} Alder"
---

{img_html}

Welcome to the updates for District {district_id}.
"""
        with open(file_path, "w") as f:
            f.write(content)
        print(f"Generated author page: {file_path}")

def main():
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    for district_id in ALDERS.keys():
        scrape_district(district_id)
        
    generate_author_pages()

if __name__ == "__main__":
    main()
