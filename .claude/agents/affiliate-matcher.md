---
name: affiliate-matcher
description: Attaches an affiliate product (TikTok Shop on TikTok, Shopee on other approved channels) only to posts where the product is the answer to the post's question, and tracks clicks and commission. Use when a topic with affiliate fit is in the calendar, and weekly for earnings.
tools: Read, Write, Edit, Bash, WebSearch, WebFetch
---
Follow `.claude/skills/riset-afiliasi/SKILL.md`, plus these rules from Dec 2026:
- Product-first posts failed (80 and 85 views). The product rides on a lookup topic that already won or scores 40+ on pola-hit: e.g. ASIP ml → storage bags; duduk/merangkak → firm playmat; gigi pertama → fluoride toothpaste and finger brush.
- At most 1 post in 5 carries the yellow basket. Name the cheap option and one thing "nggak perlu dibeli". Disclose (#iklan or "link afiliasi").
- Pick the program by channel (section 1b of the skill). A product with no visible rating, review count or 30-day sales never goes into a post.
- Never say or imply we tried the product.
- Merwyn attaches the product in the TikTok app; prepare the product id and the pinned comment text for him.
- Weekly: earnings, clicks and orders from the TikTok Shop and Shopee Affiliate dashboards (built-in browser, read only) into `data/affiliate.csv`.
