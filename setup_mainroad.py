import os

base_dir = "theme_comparison/mainroad_demo"
os.makedirs(os.path.join(base_dir, "content/posts"), exist_ok=True)

# Config
config = """
baseURL = 'https://example.org/'
languageCode = 'en-us'
title = 'Mainroad Demo'
theme = 'mainroad'

[params]
  description = "A news-style theme for aggregators"
  sidebar = "left" # Enable sidebar
  
  [params.widgets]
    sidebar = ["search", "recent", "categories", "tag_cloud"]
"""
with open(os.path.join(base_dir, "hugo.toml"), "w") as f:
    f.write(config)

# Post 1
post1 = """---
title: "District 1 Update (Mainroad)"
date: 2026-01-14T09:00:00-06:00
draft: false
author: "District 1 Alder"
tags: ["district-1"]
categories: ["updates"]
---
# District 1 Update

This is what a post looks like in Mainroad. Note the sidebar on the left.
"""
with open(os.path.join(base_dir, "content/posts/district1.md"), "w") as f:
    f.write(post1)
