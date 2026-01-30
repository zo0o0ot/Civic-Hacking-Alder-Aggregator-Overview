import os

base_dir = "theme_comparison/ananke_demo"
os.makedirs(os.path.join(base_dir, "content/posts"), exist_ok=True)

# Config
config = """
baseURL = 'https://example.org/'
languageCode = 'en-us'
title = 'Ananke Demo'
theme = 'ananke'

[params]
  featured_image = "/images/gohugo-default-sample-hero-image.jpg"
  description = "The default reliable Hugo theme"
"""
with open(os.path.join(base_dir, "hugo.toml"), "w") as f:
    f.write(config)

# Post 1
post1 = """---
title: "District 1 Update (Ananke)"
date: 2026-01-14T09:00:00-06:00
draft: false
author: "District 1 Alder"
---
# District 1 Update

Ananke is a very bold theme with large hero images.
"""
with open(os.path.join(base_dir, "content/posts/district1.md"), "w") as f:
    f.write(post1)
