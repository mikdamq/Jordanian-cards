# Search, answer-engine and AI-search setup

This covers SEO (Google, Bing), AEO (answer boxes, voice assistants) and GEO (AI answers such as ChatGPT, Gemini, Perplexity and Google AI Overviews). Every new page follows this checklist.

## Built into every page

| Area | What we do |
| --- | --- |
| Languages | Separate URLs: Arabic at `/`, English at `/en/`. `hreflang` pairs plus `x-default`. `lang` and `dir` on `<html>`. |
| Titles and descriptions | Unique per page and language. Title 40 to 60 characters, description 110 to 160. |
| Canonical | Every page points to itself. |
| Social cards | Open Graph and Twitter tags with a real 1200×630 image per language (`static/assets/og-*.png`), with alt text. |
| Structured data | JSON-LD graph: Organization, WebSite, WebPage, SoftwareApplication + VideoGame (free offer, 2 to 12 players), ItemList of categories, HowTo, FAQPage. Subpages add BreadcrumbList. |
| Headings | One `h1` per page, then `h2` per section and `h3` inside. FAQ questions are headings. |
| Answer-ready copy | A plain "What is Wala Kelmeh?" definition near the top, a facts list (price, players, cards, language, made in), and short, direct FAQ answers. These are the passages AI engines quote. |
| Images | Real image files with `alt` text in the page's language, `width` and `height` set, lazy loading below the fold, high priority for the hero image. |
| Accessibility | Landmarks (header, nav, main, footer), skip link, visible focus, contrast checked, reduced-motion respected. Accessibility helps rankings too. |
| Speed | About 40 KB of HTML per page. Images and logos are cached files. Fonts are self-hosted (`static/assets/fonts/`), their `@font-face` rules inlined and the two main files preloaded. The header logo is a `<picture>`, so only the light or dark version downloads. |
| Internal links | Header, category tiles and footer link every page. The language switch links to the twin page. |

## Core keywords

- **بدون كلام** (لعبة تمثيل بدون كلام، لعبة بدون كلام، تمثيل بدون كلام): a top search phrase for this kind of game. Used in the home title, description, eyebrow, the "What is" paragraph and an FAQ; the how-to-play title; the game page title and description; `llms.txt` and the game's JSON-LD `keywords`; and the article «ألعاب بدون كلام للسهرات» (`games-without-talking`). Use it naturally, never stuffed. Check Search Console → Performance → Queries for it about 4 weeks after each change.

## Site-wide files

| File | Purpose |
| --- | --- |
| `robots.txt` | Allows everything, points to the sitemap |
| `sitemap.xml` | Every page with its `hreflang` alternates and last-modified date. Each date is the last commit that changed that page's content (`SOURCES` in `build.py`); blog posts use their `date`, or `updated` when set. |
| `sitemap.html` | The same list grouped for people to read (`noindex`). Open this one: browsers show `sitemap.xml` as raw code. |
| `llms.txt` | A plain-language summary for AI crawlers: what the game is, facts, categories, FAQ |
| Favicons | SVG, 32px PNG, Apple touch icon |

## What we need from Mikdam (when ready)

1. ~~**Domain**~~ Done: walakelmeh.com on Namecheap hosting (see `docs/go-live.md`). All canonical, sitemap and social URLs already use it.
2. **Google Search Console**: ~~verify the domain and submit `sitemap.xml`~~ Done (Domain property, DNS record). **Bing Webmaster Tools**: still to do; import the site from Search Console.
3. **Social accounts**: Instagram @walakelmeh is in the footer and the Organization `sameAs`. Add TikTok to `SOCIAL` in `content.py` once it exists.
4. **Public creator name**: Updated December 2026. The About page (`/about/`, `content_about.py`) carries a founder message signed by Mikdam Qandil, linking to mikdam.com and LinkedIn. JSON-LD has a `Person` (`#founder`) linked from the Organization's `founder`; `llms.txt` names him. No photo and no phone number. Everywhere else the site still speaks as «فريق ولا كلمة».
5. ~~**Analytics**~~ Done: GoatCounter (`walakelmeh.goatcounter.com`), cookie-free, always on, on the website and in the game. Site buttons count as `site/play` and `site/install`; game events: `game-start`, `category-pick`, `card-skip`, `turn-end`, `game-end`, `game-quit`, `share`, `install`. Google Analytics 4 and Microsoft Clarity load only after consent (one banner, one answer shared by site and game); set `GA_ID` and `CLARITY_ID` in `src/config.ts` to switch them on.
6. ~~**A brand email** on the new domain~~ Done: hello@walakelmeh.com is used everywhere.
7. **Later**: real player quotes and a short gameplay video. Reviews and video both improve rich results and AI citations.

## Before each release

- Run `python3 website/build.py` and check: one h1, every image has alt text, the JSON-LD parses.
- Lighthouse on the home, a category, a blog post and `/play/`. Last run (26 Oct 2026): accessibility and SEO 100 on every page, performance 92–96 on the site and 80 on the game, zero broken internal links.
- `404.html` is the not-found page (`ErrorDocument` in `static/.htaccess`); it is `noindex`.
- Test a page in Google's Rich Results Test and the PageSpeed Insights tool once the domain is live.
- Add each new page to the sitemap pairs in `build.py`.
