# Live "Vibe Code" Session Guide: Civic Hacking Aggregator

## Overview
This guide summarizes the journey we took to build the Madison Alder Aggregator. Use this as a script or reference for your live demo on January 29th. It highlights how your specific direction (the "Vibe") steered the technical implementation.

**Theme:** "From Basic Scraper to Premium Portal"

## Phase 1: The Setup (Skip the Comparisons)
**Your Decision:** You decided to skip the theme shopping phase and go straight to Blowfish because of its "Multi-Author" support and distinct "Visuals".

**Demo Step:**
1.  **Initialize Project:** Create the Hugo site with Blowfish installed.
2.  **Basic Scraper:** Implement the initial `scrape.py` that just pulls text.
3.  **Technical Note:** You will hit a 403 Forbidden error immediately. This is a great "live debugging" moment where you fix it by adding a User-Agent header.

## Phase 2: The Visual Pivot
**Your Feedback:** "I'd like to prefer the use of dark mode, and I'd like a more visual design... like the blowfish demo."

**The Transformation:** This was the key moment where we moved from a "blog" to an "app-like" feel.

1.  **Dark Mode:** We set `defaultAppearance = "dark"` in `hugo.toml`.
2.  **Background Layout:** We switched `homepage.layout` to "background".
3.  **Hero Image:** We generated a cyber/civic abstract background to make it pop.

## Phase 3: "Making it Nice" (Author Profiles)
**Your Feedback:** "Is there any way to make the author pages look nicer?"

**The Transformation:** The default author list was boring. We realized we could generate `_index.md` files dynamically.

1.  **Action:** Updated `scrape.py` to write a file for each author: `content/authors/districtX/_index.md`.
2.  **Key Config:** Added `layout: "background"` to this file's frontmatter to inherit the cool homepage style.

## Phase 4: The Finishing Touch (Photos)
**Your Feedback:** "The author page does not [include the picture], it would be nice if that page also included the author's photo."

**The Transformation:** The hardest technical challenge. The theme didn't support the photo in that specific layout out-of-the-box.

1.  **Solution:** We embedded the `<img>` tag directly into the Markdown body of the generated `_index.md` file in `scrape.py`.
2.  **Code Vibe:** Using inline CSS (`border-radius: 50%`) to make it look polished.
3.  **Enabling It:** Hugo blocked the raw HTML. We had to update `hugo.toml` with `unsafe = true` to allow it.

---

## Key "Vibe Code" Prompts
These were the high-leverage prompts you gave that verified the "Agentic" workflow:

*   "I'd like a more visual design that integrates graphics." -> Triggered the Background Layout pivot.
*   "Is there any option that lets me show the data in different formats?" -> Led to using Blowfish's advanced layout options.
*   "Can I change to a more permissive way of running this?" -> Triggered the creation of the Turbo Workflow.

## Demo Mechanics: Turbo Mode (Permissive)
To ensure a smooth flow without "Allow this command?" interruptions, we are using Agent Workflows with the `// turbo` annotation.

*   **Trigger it:** Type `/run_aggregator` (or just asking "Run the aggregator workflow") in the chat.

## Live Build Cheat Sheet (Start from Scratch)

1.  **The Setup**
    > Initialize a new Hugo site using the Blowfish theme in a folder called alder-aggregator. Create a scraper directory. Please view README.md for more information.

2.  **The Scraper (and the fix)**
    > Write a python script to scrape the cityofmadison.com alder blogs. Note that SCRAPING_INFO.md contains useful information for scraping the site. Use beautifulsoup. In addition to the blog content, make sure that it also scrapes the author's photo.
    *   Expect 403 Error.
    *   **The Fix Prompt:** "It failed with 403. Add a User-Agent header to the request to fix it."

3.  **The Baseline Check**
    > Run the scraper and start the hugo server. I want to see what the site looks like with some posts from the scraped alder posts before we style it.
    *   *This establishes the "before" state (light mode, boring).*

4.  **The Visuals (The "Vibe" Shift)**
    > Generate a dark mode background image of the Madison isthmus map styled as a cyberpunk motherboard, no text, no labels. Update hugo.toml to use this image as the background, set the hugo site layout to 'background', and enable Dark Mode by default.

5.  **Turbo Mode (Permissive Workflow)**
    > I'm tired of approving every command. Create a workflow called `run_aggregator` that runs the scraper and then serves the site. Mark the commands as turbo so they run automatically.

6.  **The Data Integration**
    > Run the scraper and show me the site.
    *   Use the Turbo Command: `/run_aggregator` to speed this up.

7.  **The Polish (Author Photos)**
    > The author pages are boring. Can you update the scraper to embed their photo directly into the page content so it shows up nicely?
