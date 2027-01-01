# BabySorted social posts — how to prepare a post

This repo holds the content plan, slide templates and published post images for BabySorted
(babysorted.com, a UK baby-gear price comparison site). Images in `posts/` are served publicly
via raw.githubusercontent.com and passed to Metricool as media URLs.

## Rhythm
Two posts every day: 09:00 and 20:00 Europe/London. Posts are prepared in batches on Mon, Wed and Fri, approved
by the owner, then scheduled in Metricool. Runs happen after 09:00 UK, so each batch starts with that day's 20:00 slot
and ends with the 09:00 slot on the day of the next run: Mon = Mon 20:00 to Wed 09:00 (4 posts),
Wed = Wed 20:00 to Fri 09:00 (4 posts), Fri = Fri 20:00 to Mon 09:00 (6 posts).

Lunchtime extras (owner's request, Nov 2026): every day at 13:00 Europe/London, one short Threads post and one fresh Pinterest pin (plus Facebook, see below). Not an Instagram post,
and no Instagram Stories. Batches cover the 13:00 slots from the next day up to and including the day of the next run: Mon = Tue, Wed; Wed = Thu, Fri;
Fri = Sat, Sun, Mon. Threads extra: a useful tip or question from a published topic, same Threads rules, no image needed, no link reply needed.
Facebook extra (from 24 Nov 2026): the lunchtime pin image with a short Facebook caption and the article link.
Pinterest extra: a new 2:3 design on an already published topic, never a repeat of an existing pin image, with its own title, description, link, alt text and board.
They don't use a Planned topic or change its Status. Facts still get checked, and they go to the owner for approval with the batch. Don't list them in "Posts so far".

Parenting Tips posts (owner's request, Nov 2026): about 1 carousel in 5, plus lunchtime Threads posts. Pick topics close to something in the catalog or a published article.
Sources: NHS, Best Start in Life, Lullaby Trust. No medical advice or diagnosis: send worries to the GP or health visitor. No judging parents. Avoid contested topics
(breast vs formula, co-sleeping, sleep training). Pinterest board for these: "Baby Care & Development Ideas".

## Workflow for each post

1. **Pick the topic.** Open `plan/content_plan.xlsx`, take the first row whose Status is `Planned`.
   Skip a topic that repeats a post already published (mark it `Skipped (duplicate of …)`).
   A row with Status `Planned (reserved for <date>)` waits for that date: skip it until the batch that covers it. Hooks in new plan rows
   are drafts: verify every fact against the sources before it goes on a cover.
2. **Make it genuinely useful.** No obvious, generic advice. Every post needs non-obvious, practical
   points a parent would save. Verify every fact, number and safety claim against primary UK sources
   (Lullaby Trust, NHS, RoSPA, Which?, gov.uk). Never invent numbers. List sources for the owner.
   Never recommend supplements or vitamins ourselves (no doses, no "take/give X"): only tell people to ask
   their GP, midwife or health visitor. When a post gives a phone number, say which country it serves and
   whether the call is free or charged.
   Sources (owner's request, Nov 2026): show a `Source:` label only on medical and health advice, safety recommendations, certificates,
   standards and legal rules, and only from NHS, Best Start in Life, Lullaby Trust, RoSPA or gov.uk (e.g. `Source: NHS`). Never a bare name or
   a date on its own. On slides, pins and Pinterest descriptions explain lesser-known names: `Source: RoSPA, the UK accident prevention charity`,
   `Source: The Lullaby Trust, the UK safer baby sleep charity`. NHS stays short. In Threads use the short name only. No label on ordinary buying advice. Which? and other sites that publish SEO articles are for our own fact checks only:
   never name or quote them in posts, and don't use their surveys or test figures as our headline facts. Still list all sources for the owner.
   Brands (owner's request, Nov 2026): never give advice in a brand's name or quote a brand as the authority, and never use one
   brand's limit or figure as general advice. Use independent UK sources. If only makers say something, write "Pushchair makers say"
   with no brand name. Product names belong only to catalog products shown as products.
   Prices (owner's request, Nov 2026): every price on a slide or pin carries `Price on BabySorted, <d Mon YYYY>` (`Prices on ...` for
   several), the date the price was read from our aggregator. Only use prices from our aggregator.
   No prices in captions. Check a price range against the whole catalog, including the most expensive models, not a few examples.
3. **Product photos come from the BabySorted catalog.** The site loads products from Supabase
   (`https://khhjsjiltmtrrrkaghif.supabase.co`, table `products`). Take the public anon key from
   `https://babysorted.com/catalog` (it is in the page HTML). Read only — never write to the database.
   Use `image_url` / `images`, pick clean white-background shots, in stock, different models from
   recent posts. Cut out backgrounds with `rembg` (isnet-general-use), fill holes if white parts go
   transparent, check every cut-out visually.
   Article links: `https://babysorted.com/article?slug=<slug>` (table `articles`).
4. **Design.** Templates in `templates/`. Brand: pink `#F1D3DF`, navy `#051F45`, deeper pink
   `#E6B6C9`, mint `#DDF5E3`, white; font Inter; Instagram 1080×1350, Pinterest 1000×1500.
   - Change layout AND background colour from the previous post (pink / navy / white / mint rotate).
   - Colour harmony (owner's request): background, panels, pills and accents must suit the product's own colour.
     Pick the product colour variant (from the catalog) and the brand background together: e.g. green/sage products on
     pink or white, wood/beige on pink or mint, navy/black products on pink or white, white products on navy or deeper pink.
     Avoid putting a product on a panel of nearly the same colour, and avoid more than 2 brand colours plus the product per slide.
     Before sending, view the slides side by side and adjust any slide where colours clash.
   - Covers carry two tags: type (Tips, Buying guide, Comparison, Deals, Checklist, Parenting Tips) + category
     (Pushchairs, Car Seats, Kids Furniture, Nursing & Feeding, or another site catalog category such as Play & Development).
   - Close-up product style is for covers only; inner slides show whole products at a normal size,
     centred in the free space above the text card.
   - Last slide: babysorted.com/links + navy "Link in bio ↑".
   - Cover title = hook (owner's decision, 15 Dec 2026): the cover is the only thing seen in the feed, so its big line states the
     surprising fact or the common mistake ("A pressure-fit gate is the wrong one for the top of the stairs"), not just the topic.
     Never claim "most parents…" or any number without a source.
   - Instagram Reels (owner's decision, 15 Dec 2026: carousels reach only 2–5 people, new accounts grow through Reels): as many Reels
     as posts, i.e. 2 a day, Instagram only, as TRIAL Reels (instagramData type TRIAL_REEL: shown to non-followers first; the owner
     shares the good ones to followers in the Instagram app). Slots 13:00 and 17:00 Europe/London, so they don't clash with carousels.
     Each Reel reuses the slides of a recently published or approved post, in order, the oldest post without a Reel first (13:00 takes
     the previous day's 09:00 post, 17:00 the previous day's 20:00 post). Batches cover the same days as the lunchtime extras
     (Mon: Tue, Wed = 4 Reels; Wed: Thu, Fri = 4; Fri: Sat, Sun, Mon = 6). Re-render the slides without the swipe pill and dots
     (`python3 templates/reel_slides.py <template.py> <out>_reel`), then build the video with `make_reel` in
     templates/reel_from_slides.py (1080×1920, cover + 5–6 tip slides + last slide, ~2–3 s each, crossfade, one sourced hook line in
     the band above the slide, no audio; skip price slides). Save as `posts/<post folder>/reel.mp4` + `reel_cover.jpg`. Caption: the
     Instagram rules (hook, 👉 Watch…, 🔗, 📌, 5 UK hashtags), not a copy of the carousel caption. Schedule with videoThumbnailUrl =
     reel_cover.jpg. Reels go to the owner for approval with the batch.
   - Deals posts look different from normal posts (owner's request, 11 Nov 2026): navy coupon style from `templates/deals_coupon_navy.py`:
     white tear-off coupons with side notches and a dashed tear line, deeper-pink starburst SAVE badges, a tilted deeper-pink event ribbon
     (e.g. "11.11 DEALS", "BLACK FRIDAY"), the dearer shop's price struck through. Covers and pins stay photo-led. Compare the same product
     and colour across shops in our catalog rather than trusting shop "was" prices (bundle was-prices are often the sum of parts).
   - "Don't buy it yet! Compare first." ad post (owner's idea and approval, 28 Dec 2026): an EXTRA post every day at 18:00 Europe/London,
     on Instagram (single 4:5 image + a short TRIAL Reel at 18:30), Facebook and Pinterest; no Threads. ONE super popular, instantly
     recognisable product (Doona, Cybex Cloud T, iCandy Peach, Bugaboo Fox, Stokke, Tommee Tippee and the like; owner: never an obscure
     item) with every UK shop's price for the same model and colour from our catalog (2+ shops, in stock, a real gap; check by name
     too, the catalog sometimes splits one product into two product_group_keys), lowest marked, dearer struck through, SAVE badge.
     Template: templates/ad_dont_buy.py (ad_post 1080x1350, pin 1000x1500, 3-frame Reel: prices hidden, prices shown, "Same X. £N less").
     Click target: babysorted.com/catalog?q=<product name> + UTM (the product-details page redirects to /catalog for now; switch to the
     product page once it works). No prices in captions. Don't repeat a product within ~2 weeks or one shown in a price check that week.
     Batches cover the same days as the Reels (Mon: Tue, Wed; Wed: Thu, Fri; Fri: Sat, Sun, Mon); re-read prices before scheduling;
     these go to the owner for approval with the batch. Pinterest board "Baby Gear Deals UK". Plan row not needed.
   - Instagram API takes max 10 images per carousel.
   - Price-check posts alternate with informative posts (owner's decision, 24 Dec 2026, after the Boxing Day post showed our USP
     clearly): main posts go info, price check, info, price check… (2 a day, e.g. 09:00 info and 20:00 price check; continue the
     alternation across batches, the first price check is Sun 27 Dec 09:00 after the 26 Dec 20:00 info post). A price-check post takes
     the topic of the neighbouring info post (car seats after a car seat post) and shows the SAME product, same colour, at 2+ UK shops in
     our catalog (same product_group_key, in stock), with each shop's price, the dearer price struck through and the gap. Design: the
     navy coupon style of templates/boxing_coupons_navy.py (coupons, starburst GAP badges, photo-led cover) without an event ribbon
     unless there is a real sale event; 3–6 products, last-but-one slide "checks so a deal stays a deal", last slide as usual.
     Re-read every price on the day you prepare the batch AND again just before scheduling (24 Dec: one gap vanished overnight); drop
     or replace any product whose gap has gone and tell the owner. Tags: Deals + category; Pinterest board "Baby Gear Deals UK".
     These posts don't use a Planned topic: add a plan row "Price check: <category>" when scheduled. After ~2 weeks, compare the two
     types in Metricool (Instagram reach and saves, Pinterest outbound clicks, Facebook link clicks, Threads views) and send the owner
     the result before changing the rule.
   - Pinterest: one 2:3 image with all points, no "swipe" pill, no slide dots. Every pin, lunchtime pins too, is photo-led (owner's request, 9 Nov 2026):
     a big baby photo full width across the top (about 45%), then a short title and short one-line points, product small beside the list
     (`pin_hero` in templates/extras.py). Avoid walls of text.
   - Pinterest format test (owner's decision, 15 Dec 2026, runs 15–30 Dec): since the switch to photo-led pins on 9 Nov, average
     impressions per pin fell from ~60 to ~10, and outbound clicks have always been 0. During the test, MAIN post pins are product-led
     (`pin_product` in templates/pin_product.py, saved as `pin_product.jpg`): a search-style headline on top (what people type into
     Pinterest), the product big on a rounded panel with its aggregator price tag (`Price on BabySorted, <date>`), only 3 key points,
     then a navy teaser strip ("+3 more checks…" + compare-prices line) so there is a reason to click through to the site. No baby photo.
     LUNCHTIME pins stay photo-led (`pin_hero`) as the control group. Pin titles read like searches ("Newborn Car Seat on Long Drives:
     6 UK Safety Checks"); descriptions name what's on the site that isn't on the pin. On the first run after 30 Dec, pull Metricool
     Pinterest stats (PIPO08 impressions, PIPO09 saves, PIPO10 pin clicks, PIPO11 outbound clicks), compare the two groups and send the
     owner the result with a recommendation before changing the rule.
   - Baby photos (owner's request, Nov 2026): add a real baby to covers and last slides so the niche reads at a glance; inner slides stay
     product-led. Make them big (owner's request, 9 Nov 2026): covers and last slides are photo-led, with the photo full width across the top
     (about 60% of the slide) and the product inside the text card, not on the photo; pins carry a large photo too. Library: private artifact https://claude.ai/artifact/SCWMb7rm46mY1QULyosL4X (read files with the Artifact tool, `photos/baby_NN.jpg`).
     The page lists which photos may run. Never put these source files in this public repo. Don't imply the child endorses a product.
     All library photos may run full size (owner's decision, 11 Nov 2026), but a photo that shows a sleep setting, a baby on a raised surface
     or a cord near the neck never goes on a post whose advice it contradicts (sleep, cot, falls, home safety). The library page notes the limits per photo. Recognisable faces are fine (owner approved these stock photos).
     Photos 16–52 confirmed by the owner (source and licence) on 13 Nov 2026 and may now run, subject to each photo's per-photo limits on the library page
     (photos 42 and 49 stay in the "do not use" list; 43 and 52 are crop-only). Rotate photos so the same face isn't reused across nearby posts: the
     1–15 pool is now heavily used, so prefer fresh faces from 16–52 on new posts.
   - Cover type alternates (owner's request, 21 Dec 2026): Instagram covers take turns between baby-led (`hero_cover`, the baby photo big
     on top) and product-led (`product_cover` in templates/dec21_lib.py: the product big on a rounded panel, no baby photo on the cover).
     Check the cover type of the previous post, including posts in the same batch, and switch. A product-led post still keeps its baby
     photo on the last slide and the Facebook image; its cover photo column in `plan/cover_photos.csv` stays empty.
   - Cover photos (owner's request, 13 Nov 2026): a baby photo that has been on a cover must not go on another cover for 30 days.
   - One baby photo per post (owner's decision, 30 Nov 2026): the cover photo also goes on the last slide and the pin of that post,
     so each post uses one child. Lunchtime pins use their own photo. Don't reuse a photo on any post within about 2 weeks.
     Photos 53–72 (Pexels) added 30 Nov 2026; the library page lists their limits.
     Check `plan/cover_photos.csv` before picking covers, add every new post's cover, pin and last-slide photo there when preparing it, and set its
     status to published once scheduled. Reusing a photo inside a post (inner or last slides, pins) is fine. If fewer than ~10 photos are
     free for covers in the next run, tell the owner she needs to add new photos.
5. **Captions.**
   - Instagram: expert tone + marketing hook, plain short English, no blank lines, don't retell the
     slides, ~3 functional emojis (👉 🔗 📌), no affiliate disclosure line, exactly 5 UK-targeted
     hashtags (e.g. #ukmums #pregnancyuk).
   - Pinterest: Title, strong Description, Link (relevant article), alt text. No hashtags.
   - Calls to action (owner's request, Nov 2026): our main selling point is comparing prices, then features. Every call to action on
     slides, pins and captions says compare prices, e.g. "Compare car seat prices at babysorted.com", never "Compare car seats".
   - Threads: one post under 500 characters, no emojis, ends with a question; link goes in a reply
     (Metricool `descendants`); suggest one topic tag. No image (owner's decision, 15 Dec 2026: text-only posts average ~60 views,
     posts with the cover ~27). The first line is a hook (a surprising fact, a common mistake, a mild "unpopular opinion"), and the
     closing question is easy to answer in a word or a choice ("Open cup or sippy cup at yours?", "yes or no?"), not "What's your go-to…?".
   - Facebook (owner's request, 24 Nov 2026: publish all our posts to Facebook too): its own caption, same expert tone and plain
     short English, no "link in bio": put the direct article link at the end after a compare-prices call to action, no hashtags,
     no emojis needed. Facebook format (owner's decision, 15 Dec 2026: carousels show up on Facebook as a cramped grid that doesn't
     hook anyone): main posts go up as ONE 4:5 image (1080×1350, `fb_hero` in templates/fb_hero.py, saved as `posts/<folder>/fb.jpg`):
     the post's baby photo big across the top, a short title, all the key points, the product small beside the list, the source line
     and a compare-prices line; no "swipe" pill, no slide dots. Lunchtime extras use the pin image. The first line of every Facebook
     caption is a hook under ~100 characters (a surprising fact, a common mistake or a question), because Facebook cuts the text
     after about two lines; then 2–4 short sentences, then the compare-prices line with the link. Send the 4:5 image to the owner
     with the batch.
   - Facebook "same product, every shop" test (owner's decision, 24 Dec 2026, after rejecting a 3-different-products draft): the FB
     image must make our USP obvious at a glance: ONE product from the post's topic, big, with each UK shop's price for that same
     product and colour from our catalog, lowest price marked, the gap shown, and a "Compare every shop's price at babysorted.com" button.
     Pick a product listed in-stock at 2+ shops (same product_group_key); if the topic has none, keep `fb_hero` for that post.
     The design is NOT approved yet: on the next run, make one sample with the batch and send it to the owner; until she approves it,
     schedule `fb_hero`. Lunchtime extras keep the pin image. Once live, compare FB link clicks and reach with `fb_hero` posts after ~2 weeks.
6. **Send for approval.** Send the slides, pin and all captions to the owner in one message, then send
   a push notification that the post is ready. Do NOT schedule anything before the owner says "ok".
   If ANYTHING changes after she has seen the posts (new slots, edited text, a replaced deal or photo, new images), send her the
   final edited versions (images + captions, with what changed) and wait for a new "ok" before scheduling (owner's rule, 24 Dec 2026).
   Discuss the details of any new format with her before building it.
7. **After "ok": publish.** Convert to JPEG, commit to `posts/<YYYY-MM-DD>-<slug>/`, push, check the
   raw URLs return 200. Schedule in Metricool (brand id `7547984`) for the post's planned slot, **09:00 or 20:00
   Europe/London** (next free slot if that time has already passed): Instagram, Pinterest, Threads and Facebook
   (Facebook added at the owner's request, 24 Nov 2026; lunchtime extras: Pinterest, Threads and Facebook).
   Each network is a separate Metricool post, because the captions and images differ. Facebook main posts use `fb.jpg`, not the carousel slides.
   Pinterest boards (pass the exact name as boardId):
   Pushchairs → "Pram & Pushchair Tips" · Car Seats → "Car Seat Safety Tips" ·
   Kids Furniture → "Nursery & Safe Sleep Tips" · Nursing & Feeding → "Breastfeeding & Bottle Feeding Tips".
   Deals posts (any category) → "Baby Gear Deals UK". Parenting Tips → "Baby Care & Development Ideas". New board names should not all end in "Tips".
   If Metricool cannot find a board, tell the owner instead of picking another one.
   Then set the plan row Status to `Scheduled <date>` and commit the plan.

## Article covers (site, not social)
Covers for the SEO articles on babysorted.com (1600×900, Fredoka, mascot) live in `covers/`.
Read `covers/README.md` before making one: templates, fields, and the owner's rules.

## Posts so far
- #1 5 pram mistakes · #2 5 car seat mistakes · #3 Crib vs cot vs cot bed · #4 Breast pump types
- #6 i-Size explained · #7 8 safe sleep checks most parents miss · #9 Pram vs pushchair vs travel system
- #10 Infant carrier vs extended rear-facing seat (22 Oct)
- #11 How to choose a cot mattress (23 Oct) · #13 Best lightweight pushchairs for city life (24 Oct)
- #14 Car seat fitting checklist (25 Oct) · #15 Best bedside cribs for the first 6 months (26 Oct)
- #16 Breastfeeding essentials checklist (27 Oct)
- #17 One-hand fold: why it matters (28 Oct) · #18 When to move to the next car seat (29 Oct)
- #19 7 nursery mistakes to avoid (30 Oct) · #22 How to choose baby bottles (31 Oct)
- #23 Bugaboo Fox 5 Renew vs Butterfly 2 (1 Nov)
- #24 ISOFIX vs seat belt fitting (3 Nov) · #25 Best high chairs that grow with your child (3 Nov, 20:30)
- #26 Nursery furniture deals before Christmas (4 Nov, 21:05)
- #27 Best bottle sterilisers: steam vs UV (5 Nov, 09:00) · #28 Best compact strollers for travel and flights (5 Nov)
- #29 Best rotating car seats for easy lifting (6 Nov, 09:00)
- #30 Wooden vs plastic high chair (6 Nov) · #31 Bottle feeding starter kit (7 Nov, 09:00) · #32 When to switch from carrycot to seat unit (7 Nov)
- Parenting Tips: Baby hates tummy time? (8 Nov, 09:00) · #33 Why you should never buy a used car seat (8 Nov)
- #35 Nursery furniture you really need (9 Nov, 09:00)
- #36 5 feeding gear mistakes new parents make (9 Nov) · #37 Pram accessories you need and ones you don't (10 Nov, 09:00)
- #38 Best car seats for small cars (10 Nov) · Parenting Tips: #55 Bath time safety in the first year (11 Nov, 09:00)
- #81 11.11 deals: same product, less money (11 Nov, 14:00, extra Deals post)
- #39 How to set up a small nursery (13 Nov) · #40 Best bottle prep machines (14 Nov, 09:00)
- #41 Breast pump deals this month (14 Nov) · #42 Best double pushchairs for twins and siblings (15 Nov, 09:00)
- #43 Rear-facing for longer: why experts recommend it (15 Nov) · #44 Best changing units and dressers (16 Nov, 09:00)
- #45 How much should you really spend on a pram? (16 Nov) · #46 Big baby gear checklist: what to buy before birth (17 Nov, 09:00)
- #47 Winter car seat safety: the puffy coat rule (17 Nov) · Parenting Tips: #60 Baby-proofing before they crawl (18 Nov, 09:00)
- #48 When to move baby from crib to cot (20 Nov) · #49 New or second-hand pram (21 Nov, 09:00)
- #52 Two car seats in one car (21 Nov) · Parenting Tips: #65 First foods, what you need for weaning (22 Nov, 09:00)
- #50 Best all-terrain prams (22 Nov) · #51 Footmuff vs pram blanket (23 Nov, 09:00)
- #53 Moses basket or bedside crib (24 Nov) · #20 Black Friday pram deals worth buying (25 Nov, 09:00)
- #54 Bottle warmers: do you need one? (25 Nov) · #56 What 'from birth' really means on a pushchair (26 Nov, 09:00)
- Parenting Tips: #75 Teething: what helps (26 Nov) · #21 Black Friday car seat deals (27 Nov, 09:00)
- #58 Tog ratings explained (30 Nov) · #59 First cups (1 Dec, 09:00)
- #61 Parent-facing vs forward-facing (1 Dec) · Parenting Tips: #70 Reading to your baby (2 Dec, 09:00)
- #62 Car seat groups explained (2 Dec, 21:00) · #63 Night lights that help at 3am (3 Dec, 09:00)
- #64 Bibs that really work (3 Dec) · #66 How to measure your boot for a pram (4 Dec, 09:00)
- #67 Car seat safety ratings explained (6 Dec) · #68 Best travel cots (7 Dec, 09:00)
- #69 Nursing pillows: which shape suits you? (7 Dec) · Parenting Tips: #79 Dummies: when and how (8 Dec, 09:00)
- #71 Best pushchairs for tall parents (8 Dec) · #72 Grandparents' car: second seat or spare base (9 Dec, 09:00)
- #73 Baby monitors: what to check first (9 Dec) · #74 Is a nursing chair worth it? (10 Dec, 09:00)
- #77 Changing bags: what really matters (10 Dec) · #78 Pumping at work: what to pack (11 Dec, 09:00)
- #85 Highback or backless booster? The UK rules (11 Dec, 21:00) · #86 Baby gifts that really get used (12 Dec, 09:00)
- #82 Baby carrier or sling: which suits you? (12 Dec) · Parenting Tips: #80 Getting out of the house with a newborn (13 Dec, 09:00)
- #83 Pushchair wheels: air, foam or EVA? (13 Dec) · #84 Car seats in taxis, planes and hire cars (14 Dec, 09:00)
- #87 Pressure-fit or screw-fit stair gate? (14 Dec) · #88 Formula feeds away from home (15 Dec, 09:00)
- #89 Long drives with a newborn (15 Dec) · Parenting Tips: #90 Crying baby? Calm ideas that help (16 Dec, 09:00)
- #91 Bouncers and rockers: safe use (18 Dec) · #92 Bottle teats: flow and when to change (19 Dec, 09:00)
- #93 Toddler bed or cot bed: when to switch (19 Dec) · Parenting Tips: #94 Play in the first year (20 Dec, 09:00)
- #95 Potty training: when to start (20 Dec) · #96 Baby walkers: what UK experts say (21 Dec, 09:00)
- #97 Hospital bag checklist (21 Dec) · Parenting Tips: #98 Christmas with a new baby (22 Dec, 09:00)
- #99 Swaddling: 7 safer rules (22 Dec) · #100 8 shop tests before you buy a pushchair (23 Dec, 09:00)
- Parenting Tips: #101 New toys at Christmas: 8 safety checks (25 Dec, 09:00) · #34 Boxing Day deals: same product, up to £150 apart (25 Dec)
- #102 Second-hand cot: 7 checks (26 Dec, 09:00) · #103 Car seat after a crash: replace it? (26 Dec)
- Price check: Car Seats (27 Dec, 09:00) · #104 Ready for the high chair? 7 NHS checks (27 Dec)
- Price check: High Chairs (28 Dec, 09:00) · #105 Buying a pram in the January sales (28 Dec)
- Price check: Pushchairs (29 Dec, 09:00) · #106 Nursery furniture sets: 7 checks (29 Dec)
- Price check: Nursery furniture (30 Dec, 09:00) · #107 Bedside crib: 7 safety checks (30 Dec)
- Price check: Bedside cribs (31 Dec, 09:00) · Parenting Tips: #108 Nappy rash, 7 NHS tips (31 Dec)
- Price check: Changing bags (1 Jan 2027, 09:00) · #109 Pushchair winter care: 7 checks (1 Jan)
- Price check: Footmuffs (2 Jan, 09:00) · Parenting Tips: #110 Gagging or choking? (2 Jan)
- Price check: High Chairs (3 Jan, 09:00) · #111 Nursery wardrobe: 7 checks (3 Jan)
- Price check: Nursery furniture (4 Jan, 09:00)
