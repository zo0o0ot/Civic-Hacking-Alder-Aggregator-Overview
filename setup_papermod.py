import os

base_dir = "theme_comparison/papermod_demo"
os.makedirs(os.path.join(base_dir, "content/posts"), exist_ok=True)

# Config
config = """
baseURL = 'https://example.org/'
languageCode = 'en-us'
title = 'PaperMod Demo'
theme = 'PaperMod'

[params]
  defaultTheme = "light"
  ShowReadingTime = true
"""
with open(os.path.join(base_dir, "hugo.toml"), "w") as f:
    f.write(config)

# Post 1
post1 = """---
title: "District 1 Update"
date: 2026-01-14T09:00:00-06:00
draft: false
author: ["District 1", "John Doe"]
tags: ["district-1"]
categories: ["updates"]
---
# District 1 Update

This is a post from District 1. It should show "District 1" and "John Doe" as authors if the theme supports it well in the frontmatter.

Lorem ipsum dolor sit amet.
"""
with open(os.path.join(base_dir, "content/posts/district1.md"), "w") as f:
    f.write(post1)

# Post 2
post2 = """---
title: "District 2 News"
date: 2026-01-13T09:00:00-06:00
draft: false
author: ["District 2"]
tags: ["district-2"]
categories: ["news"]
---
# District 2 News

Some news from District 2. 

*   Item 1
*   Item 2
"""
with open(os.path.join(base_dir, "content/posts/district2.md"), "w") as f:
    f.write(post2)
