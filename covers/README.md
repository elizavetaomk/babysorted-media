# BabySorted article covers

Covers for the SEO articles on babysorted.com. Master size 1600×900 (16:9). Font Fredoka, navy text `#051F45`.
Approved with the owner on 30 Nov 2026 (based on the "BabySorted Editorial Design Brief" v1.0, changed where noted below).

## How to make a cover

1. Write one spec per cover in a JSON list (see `examples/all_examples.json` for every template).
2. Run: `python3 -I covers/covers.py <out_dir> <specs.json> --webp` (needs `playwright` with Chromium and `Pillow`).
3. Check every cover by eye, and at card size (320 px and 180 px wide). The script prints warnings
   (`OUT`, `SMALL`, `LONE WORD`) if text leaves the frame, shrinks too much or leaves one word alone on a line.
4. Send the PNG/WebP to the owner. The site uses WebP or PNG.

Each spec: `{"id": "file_name", "template": "08", ...fields}`. `\n` in a title forces a line break.
Colours are tokens: `navy, grey, light_grey, pink (#F9D1D9), baby_blue, blue_bubble, periwinkle, pink_marshmallow,
berry_candy, lilac_cloud, lavender_candy, fresh_cream, pure_milk` or a hex value.

## Templates

| No | Name | Use for | Fields |
|----|------|---------|--------|
| 01 | Big Little Type | checklists, general guides | `small`, `big`, `sub`, `bg`, `accent` |
| 04 | The Big Comparison | A vs B (types, specs) | `left`, `right`, `left_note`, `right_note`, `left_bg`, `right_bg`; optional `left_photo` + `right_photo` |
| 07 | Peekaboo | intro guides, newborn | `title`, `sub`, `bg`, `pose` (peekaboo) |
| 08 | Little Questions | FAQ, How/Why/When/Do | `question`, `label`, `bg`, `pose` (question) |
| 09 | Mascot's Picks | lists, gifts | `number`, `caption`, `bg`, `pose` (wow_wink, shopping). Mascot only — no photo version |
| 10 | Character Portrait | sleep, care, feeding, emotional topics | `kicker`, `small`, `big`, `big_max`, `sub`, `bg`, `disc`, `pose` (sleeping, heart_hug) |
| 11 | Help Me Choose | choosing between two things | `left`, `right`, `left_note`, `right_note`, `question`, `pose` (magnifier, wink_think) |
| 12 | Little Wonders | surprising facts | `title`, `bg`, `pose` (wow_surprise, wow_heart) |
| 13 | Three Little Steps | how-to guides | `title`, `sub`, `steps` (3 short words), `colors`, `pose` |
| 14 | Under £X | budget guides | `what`, `price`, `bg`; optional `photo` (product on a white disc + mascot) |
| 15 | Age Line | "when to" guides | `title`, `stops` [[number, unit]…], `bg`, `accent` |
| 16 | Big Stat | research numbers | `number`, `label`, `title`, `bg`, `card`, `pose` (laptop). Real figures only |
| 17 | Highlight Word | tips, what to check | `kicker`, `title` with one `*word*`, `sub`, `bg`, `pose` (magnifier) |
| 18 | Top & Bottom | pairs (summer/winter) | `top`, `bottom`, `joiner`, `top_bg`, `bottom_bg` |
| 19 | Hero Product | topic shown with one product photo | `photo`, `kicker`, `title`, `label`, `bg`, `disc`, `pose` |

## Rules (owner's decisions, 30 Nov 2026)

- English titles, short and plain. Full SEO title stays in the article HTML, not on the cover.
- No line with a single word when the title has 3+ words (the script enforces this).
- No "BabySorted" logo on covers (the site header already has it). `SHOW_LOGO` in the code can turn it on for share images.
- Never call a product "best", "top pick" or name a model on a cover. A product photo only illustrates the topic.
- No prices of single products (they change). "under £200" is fine if the catalog has products under that price.
- Product photos: from the BabySorted catalog (Supabase `products`, clean white-background shots), background cut with
  `rembg` (isnet-general-use), saved in `products/<name>.png`. Pick a background that does not match the product colour.
- Mascot: only the original poses in `poses/` (scaled, never redrawn or recoloured). Make it big: the owner dislikes a
  tiny mascot next to big text or a big product, and dislikes the mascot overlapping the product.
- Numbers must explain themselves. A bare big number next to a product photo was dropped.
- Up to ~3 main colours per cover. No orange, yellow, dusty shades, stickers, collages, heavy shadows.
- Category line above the title on every cover that has a title (e.g. "Car seats", "Pushchairs", "Baby carriers"):
  `label` in 08, `kicker` in 10, 17 and 19. Size 64 px, semibold, so it never gets lost next to the big title.
- Keep text sizes close: no single short word set much bigger than the line next to it (in 10 use `big_max`, e.g. 124, for short words like "close.").
- White or light products sit on a navy disc (`"disc": "navy"`), never on a pale disc of a similar tone. The mascot edge is cleaned automatically on dark discs.
- Product must sit centred in its disc. Wide products (monitors etc.) are centred automatically and the mascot moves left so it does not cover them.

## Mascot poses (`poses/`)

01 sit_front · 02 wink_think · 03 magnifier · 04 heart_hug · 05 sleeping · 06 laptop · 07 question ·
08 wow_surprise · 09 wow_wink (recommends) · 10 wow_heart · 11 wow_delight · 12 shopping · 13 peekaboo ·
14 phone · 15 wow_back (not used). Wings appear only in the wow_* poses.
Source poses are about 300 px tall; ask the owner for larger originals if covers look soft.

## Done covers
- 30 Nov 2026: best-baby-monitors-uk, best-double-pushchairs-uk, best-baby-carriers-uk, when-to-change-car-seat-uk,
  pram-vs-pushchair-vs-stroller (specs in `examples/2026-11-30_articles.json`).
