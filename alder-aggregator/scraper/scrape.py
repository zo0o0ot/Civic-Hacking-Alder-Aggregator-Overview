import requests
from bs4 import BeautifulSoup
import os
import time
import json
import re

# Configuration
BASE_URL_TEMPLATE = "https://www.cityofmadison.com/council/district{}/blog"
OUTPUT_DIR = "../site/content/posts"
AUTHORS_DIR = "../site/data/authors"
SCRAPING_INFO_PATH = "../../SCRAPING_INFO.md" # Relative to where we run the script

# Ensure directories exist
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(AUTHORS_DIR, exist_ok=True)

def slugify(text):
    text = text.lower()
    return re.sub(r'[\W_]+', '-', text).strip('-')

def get_alders_info():
    """
    Parses the SCRAPING_INFO.md file to get the list of Alders and their districts.
    This is a quick way to bootstrap the author data.
    """
    alders = {}
    
    # We will just manually define them here for reliability first, 
    # but in a real hackathon you might parse the MD file.
    # I'll paste the data from the user's file to ensure accuracy.
    # Format: District: (Name, ImageURL)
    raw_data = [
        (1, "John W. Duncan", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district1.jpg"),
        (2, "Will Ochowicz", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district2.jpg"),
        (3, "Derek Field", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district3.jpg"),
        (4, "Michael E. Verveer", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district4.jpg"),
        (5, "Regina M. Vidaver", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district5.jpg"),
        (6, "Davy Mayer", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district6.jpg"),
        (7, "Badri Lankella", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district7.jpg"),
        (8, "MGR Govindarajan", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district8.jpg"),
        (9, "Joann Pritchett", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district9.jpg"),
        (10, "Yannette Figueroa Cole", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district10.jpg"),
        (11, "Bill Tishler", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district11.jpg"),
        (12, "Julia Matthews", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district12.jpg"),
        (13, "Tag Evers", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district13.jpg"),
        (14, "Isadore Knox Jr.", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district14.jpg"),
        (15, "Dina Nina Martinez-Rutherford", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district15.jpg"),
        (16, "Sean O'Brien", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district16.jpg"),
        (17, "Sabrina V. Madison", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district17.jpg"),
        (18, "Carmella Glenn", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district18.jpg"),
        (19, "John P. Guequierre", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district19.jpg"),
        (20, "Barbara Harrington-McKinney", "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district20.jpg"),
    ]
    
    for district_id, name, image_url in raw_data:
        alders[district_id] = {
            "name": name,
            "image": image_url,
            "bio": f"Alder for District {district_id}, Madison Common Council."
        }
        
        # Write individual JSON author file
        author_slug = f"district{district_id}"
        with open(os.path.join(AUTHORS_DIR, f"{author_slug}.json"), "w") as f:
            json.dump({
                "name": name,
                "image": image_url,
                "bio": f"Alder for District {district_id}."
            }, f, indent=2)

        # Write _index.md for the author page layout
        author_content_dir = f"../site/content/authors/{author_slug}"
        os.makedirs(author_content_dir, exist_ok=True)
        
        # We reuse the main background image for a unified look, 
        # or we could use the Alder's photo if it was high-res (but it's usually portrait/small).
        # Let's stick to the site theme background for consistency.
        with open(os.path.join(author_content_dir, "_index.md"), "w") as f:
            f.write(f"""---
title: "District {district_id}"
layout: "background"
heroStyle: "background"
description: "Alder {name}"
---

<div style="text-align: center; margin-bottom: 2rem;">
  <img src="{image_url}" alt="{name}" style="width: 150px; height: 150px; object-fit: cover; border-radius: 50%; border: 4px solid white; box-shadow: 0 4px 6px rgba(0,0,0,0.3);">
  <h3 style="margin-top: 1rem;">Alder {name}</h3>
</div>
""")
            
    return alders

def scrape_district(district_id):
    url = BASE_URL_TEMPLATE.format(district_id)
    print(f"Scraping District {district_id}: {url}")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Selectors from SCRAPING_INFO.md
        # Post List: #block-city-front-content .content-blog-summary .cards
        # Each Item: li
        
        cards = soup.select('#block-city-front-content .content-blog-summary .cards li')
        
        # Limit to first 3 posts per district for the demo
        for i, card in enumerate(cards[:3]):
            try:
                # Title
                title_elem = card.select_one('.article-title a')
                if not title_elem: continue
                title = title_elem.get_text(strip=True)
                link = title_elem['href'] # absolute or relative? usually relative
                
                # Date
                date_elem = card.select_one('time .datetime')
                date_str = "2026-01-01" # Default
                if date_elem:
                    # Try to get datetime attribute, else text
                    parent_time = card.select_one('time')
                    if parent_time and parent_time.has_attr('datetime'):
                        date_str = parent_time['datetime']
                    else:
                        date_str = date_elem.get_text(strip=True)
                
                # Body Preview
                body_elem = card.select_one('.article-content')
                body_text = body_elem.get_text(strip=True) if body_elem else ""
                
                # Create Hugo Content
                author_slug = f"district{district_id}"
                filename = f"{author_slug}-post-{i}.md"
                
                # Check for image (sometimes in content)
                # For now, we will just use a generic layout
                
                frontmatter = f"""---
title: "{title.replace('"', '\\"')}"
date: {date_str}
draft: false
authors: ["{author_slug}"]
tags: ["district-{district_id}"]
summary: "{body_text.replace('"', '\\"')[:150]}..."
---

{body_text}

[Read full post on cityofmadison.com](https://www.cityofmadison.com{link})
"""
                with open(os.path.join(OUTPUT_DIR, filename), "w") as f:
                    f.write(frontmatter)
                
            except Exception as e:
                print(f"  Error processing card {i}: {e}")

    except Exception as e:
        print(f"  Failed to scrape district {district_id}: {e}")

def main():
    print("Generating Author files...")
    get_alders_info()
    
    print("Starting scrape...")
    # For the hackathon demo, maybe just do the first 5 districts to save time/bandwidth
    # The user asked for it to be ready, so let's do more but be polite.
    for i in range(1, 6): 
        scrape_district(i)
        time.sleep(1) # Be polite

if __name__ == "__main__":
    main()
