import os
import json

base_dir = "theme_comparison/blowfish_demo"
os.makedirs(os.path.join(base_dir, "content/posts"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "data/authors"), exist_ok=True)

# Config
config = """
baseURL = 'https://example.org/'
languageCode = 'en-us'
title = 'Blowfish Demo'
theme = 'blowfish'

[params]
  defaultTheme = "light"
  
[taxonomies]
  category = "categories"
  tag = "tags"
  author = "authors"
"""
with open(os.path.join(base_dir, "hugo.toml"), "w") as f:
    f.write(config)

# Authors
d1_author = {
    "name": "District 1 Alder",
    "image": "https://www.cityofmadison.com/sites/default/files/styles/portrait_xs_2x/public/council/images/alders/district1.jpg",
    "bio": "Alder for District 1"
}
with open(os.path.join(base_dir, "data/authors/district1.json"), "w") as f:
    json.dump(d1_author, f)

d2_author = {
    "name": "District 2 Alder",
    "bio": "Alder for District 2"
}
with open(os.path.join(base_dir, "data/authors/district2.json"), "w") as f:
    json.dump(d2_author, f)

# Post 1
post1 = """---
title: "District 1 Update (Blowfish)"
date: 2026-01-14T09:00:00-06:00
draft: false
authors: ["district1"]
tags: ["district-1"]
---
# District 1 Update

This post uses the "authors" taxonomy to link to the data/authors/district1.json profile.
"""
with open(os.path.join(base_dir, "content/posts/district1.md"), "w") as f:
    f.write(post1)
