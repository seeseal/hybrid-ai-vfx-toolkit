# Team work review: offer ads + storyboard Spaces (Magnific)

Reviewed 2026-12-12, read-only. Nothing was generated, edited, tagged or moved; no credits spent.

How to read this:
- **Observed** = seen in the output (image viewed at 512 px unless marked 1024 px; videos sampled as 6-8 frame contact sheets plus two full-size frames).
- **Inferred** = deduced from prompts, node wiring, timestamps or credit data, not seen in pixels.
- Credits are from `creations_get` metadata / `creations_cost` (charged, net of refunds).
- Verdicts judge the output and the method, not the person.

Spaces covered:

| Space | Date run | Total credits found | Videos |
|---|---|---|---|
| Tinted Powder B2G1 Video Ad | 26 Nov 2026 | 2,000 | 2 |
| B2G1 Black Friday Video Ad 2 | 24 Nov 2026 | 620 | 0 |
| SUGAR Buy 4 Black Friday Card Fan | 23 Nov 2026 | 988 | 0 |
| SUGAR Buy 5 Black Friday Curtain Drop | 19 Nov + 8 Dec 2026 | 12,490 | 3 |
| Bridal Makeup Video Storyboard | 30 Nov 2026 | 2,200 | 1 |

---

## 1. Tinted Powder B2G1 Video Ad (a3513df3)

### Summary
Smallest and cleanest board: one finished static ad animated twice with Seedance 2.5 at draft 480p. First with the text baked into the frame, then (11 minutes later) with a text-free clean plate. The second approach is the right one. Neither draft was taken to HD on this board.

### Workflow as run
Uploaded static 9:16 ad -> text prompt -> Seedance 2.5 (5 s, 9:16, 480p draft, no SFX, no music), image wired as both first frame and reference. Then uploaded a clean plate (same layout, no text) -> near-identical prompt -> same settings. Both outputs collected in a "Video Versions" list.

### Examples

| ID | Type | Model + settings | Date | Prompt excerpt | What I saw (observed) | Verdict | Rule | Credits |
|---|---|---|---|---|---|---|---|---|
| TdJOAZ2VNR | video | Seedance 2.5, 5 s, 9:16, 480p draft, first frame = finished static with text | 26 Nov 11:41 | "Animate this exact still... LOCKED, must not move or change: all typography and graphics stay perfectly sharp, static..." | Logo, headline, BACK IN STOCK badge and Before/After panels stayed sharp and static in all 8 sampled frames. But the product drifts and scales under the fixed text (push-in applied only to the product layer), a dark smudge crosses the lid at ~2.1 s, and white/gold specks appear on the black puff that are not in the source. Powder barely moves. | IMPROVABLE | Do not animate a frame with baked-in text; the model holds the text but the product slides underneath it and the layout breaks. | 1,000 |
| p84Na2Zehw | video | Same, first frame = clean plate (no text) | 26 Nov 11:52 | "...The upper-left of the frame stays calm and clean (empty space reserved for text added later)... No text, no subtitles, no graphics" | Product shape, lid logo and puff ribbon "SUGAR" hold in all frames. Soft light sweep visible on the lid at ~2.1 s. Slow push-in, upper-left stays empty. Fewer specks on the puff than the text version. Motion is very subtle (powder hardly drifts). | GOOD | Animate the clean plate, add type and badge in the edit. | 1,000 |
| WDUwR0xcXe | upload | Source static 1080x1920 | 26 Nov | n/a | Clean finished static: SUGAR logo, "Set The Tone / TINTED FACE POWDER", BACK IN STOCK badge, Before/After panels. | Reference | n/a | 0 |

Before/after pair: TdJOAZ2VNR (text baked) -> p84Na2Zehw (clean plate). What changed in the prompt: the "LOCKED" typography paragraph was removed and one sentence reserving the upper-left for text was added. Model and settings unchanged.

### Workflow critique
- **Sound overall.** 2 runs, 1 usable, 1,000 credits on the superseded attempt. Draft-first is correct.
- **The first attempt was avoidable.** The clean plate was uploaded 10 minutes after the first run (inferred: it existed or was quick to export from the PSD). Rule for the toolkit: always export the clean plate before opening the video node.
- **Motion prompt is timid.** "Subtle", "barely perceptible", "very slow" appear together; the result is close to a still. For a 5 s ad one clear motion (powder puff, light sweep) would read better. This is taste, evidence is two clips only.
- **Naming is good** ("Video - Clean Plate Animation (Draft 480p)").
- **Evidence too thin** to say whether a 1080p version was ever made; none is on this board.

### Open questions
- The Space is called "B2G1" but neither the static nor the prompts carry a Buy 2 Get 1 offer; the badge says BACK IN STOCK. Is the offer added in edit, or is the name wrong?
- Was p84Na2Zehw upgraded to HD elsewhere, or is the 480p draft what went to edit?
- I did not open the clean-plate upload (LwthOkQswO) on its own; I saw it only as the first frames of the video.

---

## 2. B2G1 Black Friday Video Ad 2 (a34c97fc)

### Summary
Despite the name there is no video node here. The board builds blank compositing plates (background, ribbon strip, ribbon tag, megaphone) to rebuild a client look frame in an editor, with all offer text left for post. The method is right; the order of work cost a full throwaway set.

### Workflow as run
Round 1 (04:14): text prompt -> Nano Banana 2.1 1K background plate -> that plate used as the style reference for megaphone, tape strip and tag. Round 2 (04:19, after the client look frame was uploaded): look frame as reference -> satin background v2, ribbon strip v2, ribbon tag v2 -> each upscaled 2x with Magnific Precision (subtle).

### Examples

| ID | Type | Model + settings | Date | Prompt excerpt | What I saw (observed) | Verdict | Rule | Credits |
|---|---|---|---|---|---|---|---|---|
| YMgSFjJWeC | upload | Client look frame 941x1672 | 24 Nov 04:19 | n/a | Burgundy satin background, "DEALS. DEALS. DEALS." ribbons, BLACK FRIDAY / GET EARLY ACCESS / BUY 2 GET 1 FREE / CODE: B2G1. Logo reads "WYDX SPORTS", not SUGAR. No megaphone in it. | Reference | n/a | 0 |
| 79CEpxBJAL | image | Nano Banana 2.1, 9:16, 1K, ref = look frame | 24 Nov 04:19 | "Recreate only the background of @img1 as an empty 9:16 plate: deep burgundy-to-black... satin silk backdrop... Completely empty" | Clean empty satin plate, folds at the edges, dark calm centre, no text or ribbons left behind. Close match to the look frame's grade. | GOOD | Ask for "only the background, completely empty" with the look frame as reference, then put text on in edit. | 50 |
| YMgSFiYWeC | image | Nano Banana 2.1, 16:9, 1K | 24 Nov 04:19 | "One long straight crimson-burgundy satin ribbon... edge to edge... Completely blank ribbon... Pure flat black background" | Straight blank ribbon on true black, edge to edge, easy to key or screen. | GOOD | Give hex colours, a size as % of frame and "pure flat black" for elements you will key. | 50 |
| UPafM1Qwny | image | Nano Banana 2.1, 16:9, 1K | 24 Nov 04:19 | "A single short cut piece of crimson-burgundy satin ribbon... rotated about -4 degrees... Pure flat black background" | Blank frayed tag, correct shape. Background is textured charcoal, not flat black, so it needs a manual cut-out. | IMPROVABLE | If you need an alpha, run Remove Background or ask for a flat chroma colour; "pure black" is not reliably obeyed. | 50 |
| UPafTW2wny | image | Nano Banana 2.1, 1:1, 1K, ref = BG plate v1 | 24 Nov 04:14 | "glossy red plastic megaphone... Isolated on a pure flat black background... No text, no logo, no hands" | Good megaphone, but the background has red glow patches copied from the reference plate, not flat black. Not present in the client look frame, so apparently unused. | IMPROVABLE | A style reference leaks its background into "isolated" objects; do not attach a background plate as reference when you want a clean cut-out. | 50 |
| 0ew7Hu5TfW | image | Nano Banana 2.1, 16:9, 1K | 24 Nov 04:14 | "glossy red vinyl caution tape (#E01A22)... Pure flat black background above and below" | Bright red vinyl strip with a visible vignette and grain in the "black". Superseded 5 minutes later by the satin ribbon. | WRONG (for the brief) | Do not start generating until the client reference is on the board. | 50 |
| s7tmY4Ml8e | image | Nano Banana 2.1, 9:16, 1K, text only | 24 Nov 04:14 | "Near-black charcoal (#0D0D0F) studio backdrop with a soft, diffused deep-red glow... Completely empty" | Dark plate with two red glows, as prompted. A gradient like this is a 2-minute job in Photoshop or Premiere. Superseded by the satin plate. | IMPROVABLE | Do not spend generations on things a gradient tool makes exactly. | 50 |

Not viewed: the three 2x upscales (CqYWNp3EEy, dt9NlGvXSL, 3zk1fSHREY) and the v1 tag (gOhvcnlSXO).

### Workflow critique
- **Right idea: no offer text generated in-model.** Every prompt says "completely blank"; text, code and logo are left for the edit. This is the practice the other Spaces should copy.
- **Started before the reference arrived.** Round 1 (4 images, 200 credits) ran at 04:14; the look frame was uploaded at 04:19 and all four were replaced or dropped. That is 200 of 620 credits (32%) on rejected output. (Timing observed, the cause is inferred.)
- **Upscaling blank plates.** 270 credits (44% of the Space) went on 2x upscales of a satin background and two blank ribbons, 5 minutes after generation, before anything was composited. Generating at 2K costs 65 instead of 50; three native-2K plates would have cost 195 total instead of 420.
- **7 elements, 3 kept.** Attempts per accepted result is about 2.3, but all the waste is from ordering, not from model failure.
- **No video here.** The Space name says "Video Ad 2"; the motion must have been done elsewhere (inferred).

### Open questions
- The look frame carries a "WYDX SPORTS" logo. Is this a different client, or a layout reference to be re-skinned for SUGAR?
- Where was the animation done, and did the megaphone make the final?
- Were the upscaled plates actually sharper in the final comp than the 1K ones?

---

## 3. SUGAR Buy 4 Black Friday Card Fan (a34abe27)

### Summary
The most organised board (panels 01 References, 02 Lookdev, 03 Continuity Keyframes, 04 Premiere Plates, plus a written Workflow note). It began as an AI-keyframe route for a rotating card fan, then pivoted: motion is animated in Premiere and AI only makes flat card plates. The pivot is a sound decision and is documented on the board. Offer text came out correct in-model, but the team rightly does not rely on it.

### Workflow as run
Pinterest reference video + hero frame + 4 product packshots -> 3 lookdev stills (black/gold, red, offer-card hero) + 1:1 framing check (Nano Banana 2.1, 1K) -> KF01 master keyframe -> KF02-KF05 each referencing KF01 (+ KF05 v2 fix) -> pivot -> C00 blank card on grey (2K, 2:3) -> C01-C04 product cards generated on C00 with one packshot each -> background removal on C00 -> cards and backgrounds exported to Premiere for the rotation and text.

### Examples

| ID | Type | Model + settings | Date | Prompt excerpt | What I saw (observed) | Verdict | Rule | Credits |
|---|---|---|---|---|---|---|---|---|
| s7tRUjNl8e | image | Nano Banana 2.1, 9:16, 1K, 6 refs | 23 Nov 06:10 | "LOOKDEV 01 - BLACK + GOLD CARDS. Recreate the exact composition, camera angle, card scale, tilt and spacing of [REF Hero Frame]..." | Fan of black/gold cards, "EXCLUSIVE DEAL / BLACK FRIDAY" spelled correctly, lipstick, palette, strobe cream and banana powder all recognisable as the SUGAR packs. | GOOD | A layout reference plus one packshot per product gets the look in one pass. | 50 |
| EbWgHCmuuO | image (1024 px) | Nano Banana 2.1, 9:16, 1K | 23 Nov 06:10 | "CENTRE CARD = OFFER... 'BUY 4'... 'AT JUST ₹1,299'... 'USE CODE: PICK1299'... Spell every word exactly as written." | All offer text correct: BUY 4 / AT JUST ₹1,299 / USE CODE: PICK1299 / 16TH NOV - 30TH NOV. Layout is a cross of four cards, not the fan asked for. | GOOD (text) / IMPROVABLE (layout) | Quote exact strings and say "spell exactly"; it worked here, but still treat it as a mock-up and set type in edit. | 50 |
| cpUvX1r0eP | image | Nano Banana 2.1, 9:16, 1K, 7 refs | 23 Nov 06:16 | "KEYFRAME 01 - MASTER (0s)... CONTINUITY LOCK (identical in every keyframe): locked-off camera... wheel of exactly FIVE identical cards..." | Matches LD01's look; lipstick centre, offer card left (text cropped), contour right, as specified. | GOOD | Make one master keyframe and reference it from every later one. | 50 |
| dt9HaRdXSL | image | Same, refs = KF01 + packshots | 23 Nov 06:18 | "ONLY CHANGE: the wheel has turned THREE steps to the left from KF01. Centre = [Banana Powder]..." | Header, glow, card size and tilt identical to KF01; only the card contents changed. Offer card right shows "UY 4 / ₹1,299 / PICK1299" correctly. | GOOD | "Copy X exactly... ONLY CHANGE:" is the pattern that holds continuity between stills. | 50 |
| N2bMnkE6D9 | image | Same | 23 Nov 06:18 | "ONLY CHANGE: the wheel has turned ONE step to the left..." | Continuity holds. Small order error: banana powder appears at both the far-left and far-right slivers (far left should be the offer card). Seen at 512 px, moderate confidence. | IMPROVABLE | Check the edges of the frame, not just the hero, when you specify an order. | 50 |
| 0ewao4JTfW | image | Same | 23 Nov 06:18 | "KEYFRAME 05 (END FRAME): OFFER CARD CENTRE... warm-gold glow (slightly brighter behind the offer)..." | Offer text correct, but the layout broke: centre card is lower and larger, cards sit in a cross, glow became spotlight beams, lipstick gained a cap/box. | WRONG | One loose phrase ("slightly brighter") plus a second layout reference (LD03) was enough to pull the frame off the master. | 50 |
| gOh2NfpSXO | image | Same, refs = KF01 + KF04 only | 23 Nov 06:19 | "KEYFRAME 05 v2... continuity fix. ...centre card is the SAME size and in the SAME position as KF01's centre card... no spotlight beams" | Fixed: same card position and tilt as KF01, soft glow, uncapped lipstick, offer text correct. | GOOD | Fix a drifted frame by removing the conflicting reference and naming the defect ("no spotlight beams", "no cap or box"). | 50 |
| 1lX9ykdr4r | image | Image edit (auto -> GPT 2.6), 1K, input = C00 card | 23 Nov 06:23 | "Add the product onto the empty card. Place the lipstick from [PROD Lipstick]..." | A generic gold-banded round lipstick, not the SUGAR square black/terracotta pack. The edit node did not receive the packshot (board note confirms). | WRONG | If the node cannot take the packshot as a reference, it will invent the product. Check the references list before running. | 80 |
| rgBN9Aextc | image | Nano Banana 2.1, 2:3, 2K, refs = C00 + packshot | 23 Nov 06:25 | "Use @img1 as the exact canvas... the exact SUGAR lipstick from @img2 - square matte-black tube, terracotta bullet with the embossed SUGAR mark... do not invent a different lipstick" | Correct SUGAR lipstick with embossed bullet, on the same card and grey backdrop. | GOOD | Card as canvas reference + packshot reference + a one-line physical description of the pack. | 65 |
| gOh2ZcFSXO, 3zkepvZREY | image | Same recipe (palette, banana powder) | 23 Nov 06:25 | "Use @img1 as the exact canvas: identical card, same size and position in frame..." | Card outline sits in the same place as the lipstick card in both; products match the packs. Banana powder plate looks soft/low-detail on the jar. | GOOD | Generating every card on one shared canvas keeps the silhouettes aligned for a shared matte. | 65 each |
| Bh6bFIMoQR | image | Image edit (GPT 2.6), 1K | 23 Nov 06:22 | "Remove every card, product and all text from this image... Keep only the empty background exactly as it is" | A blotchy gold oval on black; nothing like KF01's soft glow. Board note says it was parked and the background was rebuilt procedurally. | WRONG | Do not use AI to make a gradient; build it in the editor. | 80 |
| JNC0RYKOq4 | upload | Product packshot, 300x335 px | 19 Nov | n/a | Tiny, soft crop of the lipstick with swatch behind it; looks like a crop from the app screenshot. | Reference (weak) | Use real high-res packshots as references; a 300 px crop caps how sharp the label can be. | 0 |

Before/after pairs: 0ewao4JTfW -> gOh2NfpSXO (keyframe continuity fix); 1lX9ykdr4r -> rgBN9Aextc (invented product -> real product).

Not viewed: LD02 red cards (jU8igr0LD0), LD04 1:1 check (LwI3U54swO), KF03 (1lX9wtzr4r), C03 strobe card (DoyuEkrpcl), the C00 cut-out (EbWgLEpuuO).

### Workflow critique
- **The pivot to Premiere is the right call** for a mechanical, repeatable rotation of rigid cards with exact offer text. AI video would have had to keep five cards, four labels and three lines of offer text stable through a rotation. The board documents the decision, which is rare and useful.
- **Cost of finding that out:** all six keyframes (300 credits) ended as "layout/motion reference only". Total Space 988 credits; parked or rejected = LD02 50 + LD04 50 + KF05 v1 50 + C01 edit 80 + BG01 80 = 310 (31%). Add the keyframes that became reference-only and about 60% of the spend did not reach the final. For a one-day look-development this is acceptable, but a 10-minute "can this be done in the editor?" check before KF01 would have saved most of it.
- **Offer text in-model worked 4 times out of 4** (LD03, KF01 partial, KF04 partial, KF05/v2), including the rupee sign and the code. The team still planned to set it in post. Keep that rule; a correct mock-up is not a guarantee.
- **Weak references.** The four product references are 300 px crops (lipstick is 300x335) and the board note calls them "STAND-INS". Cards were rendered at 2K from them; the banana powder card already looks soft. High-res was produced before the real packshots were in.
- **Shared-alpha risk.** The four product cards were generated at 06:25 from C00 version jU8i9lMLD0 (viewed: its card outline lines up with the product plates). The C00 node was re-run at 09:50 (fHnUl2yCDY, 0 credits) and now shows a card in a different position and size in frame (observed: card sits lower and narrower than in jU8i9lMLD0 and the product plates). Whether the wrong one was actually used for the matte is not known. Anyone cutting a "shared alpha" from the node's current output will get a matte that does not fit the cards. Use the 06:22 version, or re-run the cards.
- **Board hygiene.** Three unnamed nodes sit off to the side ("Image Generator #1/#2/#3"), one in failed state on an older model with a self-contradicting prompt ("pestal blue colour + pestal light blue CARDS" in the title line, black and gold in the body), fed by four unnamed uploads ("Artboard 1.jpg", "4 (20).jpg", "01.jpg", "01 (1).jpg"). They read as someone else's later experiment on a finished board. Cause of the failure is unknown.
- **Prompt length.** The keyframe prompts are 150-300 words and were largely obeyed, because they are structured (LOOK / CONTINUITY LOCK / THIS FRAME / ONLY CHANGE). Length was not the problem here; ambiguity was (KF05 v1).

### Open questions
- Were the real packshots ever swapped in, as the board note says they should be?
- Which C00 version was used for the alpha in Premiere?
- Who ran the "pestal blue" variant and is a pastel version actually wanted?
- Is the finished Premiere animation available to compare against the Pinterest reference?

---

## 4. SUGAR Buy 5 Black Friday Curtain Drop (a343501c)

### Summary
The strongest result in this batch. A Pinterest reference (crew drops a sheet off a giant phone) was rebuilt with three look-dev stills, one 10 s Seedance draft, and an HD render of that same draft. The film was later re-skinned to "LAST DEAL OF 2026" by regenerating the stills and a new draft. Most of the 12,490 credits went on one HD render; almost none on rejected video. The weaker part is the offer end card, which took five generations and an upscale-edit-upscale loop.

### Workflow as run
Reference video + start/mid/end frames + SUGAR app screenshot -> LD01 start, LD02 mid, LD03 end stills (Nano Banana 2.1, 1K, each referencing the previous) -> Seedance 2.5, 10 s, 9:16, 480p draft, first frame LD01, last frame LD03, reference video for cloth rhythm, SFX on -> same job rendered at 1080p. Offer KV: LD04 -> LD04 v2 -> 2x upscale -> image-edit to remove products -> 2x upscale again. On 8 Dec: LD01/02/03 v2 with the sheet text swapped to LAST DEAL OF 2026 -> new 480p draft; end cards 9:16 and 1:1 regenerated at 2K with the same text swap.

### Examples

| ID | Type | Model + settings | Date | Prompt excerpt | What I saw (observed) | Verdict | Rule | Credits |
|---|---|---|---|---|---|---|---|---|
| CqnwKxaEEy | video | Seedance 2.5, 10 s, 9:16, 480p draft, first+last frame, video ref, SFX | 19 Nov 14:09 | "ONE CONTINUOUS 10s SHOT... 0.0-2.0s crew hold the sheet taut... 2.0-5.0s the two women on the ladders release the top corners..." | Timeline obeyed beat by beat: hold, release at ~3 s, half-drop at ~5.6 s, heap by ~7 s, crew step back and look up. Four crew throughout, ladders stable, BLACK FRIDAY lettering legible on the cloth the whole way. | GOOD | First frame + last frame + a 4-beat timed script gives a controllable single shot. | 1,800 |
| jUo2IBvLD0 | video | Same job at 1080p (HD of the draft) | 19 Nov 14:28 | same prompt | Same motion as the draft frame for frame. Full-size frames: app header "Buy 5 at 1699", product names, "Rs. 412 / Rs. 549", "Rs. 532 / Rs. 649", ratings and ADD TO CART all read correctly against the real screenshot. Small pack labels (lipstick tube, puff ribbon) are garbled; "SORT BY" is cut off by the cloth. Hands on the phone edge look natural at this scale. | GOOD | Approve the 480p draft, then pay for HD once. | 8,100 |
| mEY6o1rhJQ | video | Seedance 2.5, 10 s, 480p draft, v2 stills | 8 Dec 05:44 | "...the 'LAST DEAL' / 'OF 2026' lettering on the fabric stays exactly as in the frames, spelled correctly, never morphing into other words" | "LAST DEAL OF 2026" stays correct in all 8 sampled frames including on the crumpled heap. The camera is not locked: it pushes in to ~5.6 s then the phone appears smaller again by ~6.9 s. Drop starts later (~4.4 s) than in v1. | GOOD (minor drift) | A re-skin needs new first and last frames, not just a new prompt; then the motion carries over. | 1,800 |
| Lw82wGvswO | image | Nano Banana 2.1, 9:16, 1K | 19 Nov 13:34 | "four oversized hero products... stand like giant props: the serum lipstick, the banana face powder compact, the contour palette and the gold strobe cream tube" | Offer text correct, but two palettes and two powders (six objects, not four), products float on the screen as well as on the floor, only two crew instead of four, ladders empty. | WRONG | A list of products with a style reference that already contains them invites duplicates. Count the products in the output. | 50 |
| kse6wGo16B | image | Nano Banana 2.1, 9:16, 1K, + 4 packshot refs | 19 Nov 13:36 | "PRODUCTS: exactly four products, each appearing ONCE... in a single row... No duplicates, no loose powder clouds, no swatches, nothing floating" | Exactly four products in one row on the floor, four crew, screen clean, offer text correct. | GOOD | "Exactly N, each appearing once, left to right: 1... 2..." plus one packshot per product fixes count errors. | 50 |
| tCRLgo6mZJ | image | Image edit (GPT 2.6), 1K out, input = 2x upscale | 19 Nov 14:18 | "remove all four products... Keep everything else exactly the same: phone, screen offer text (BUY 5 / AT JUST / ₹1,699 / Use Code: PICK1699)" | Products gone, sheet heap with BLACK FRIDAY restored, text intact, crew poses adjusted as asked. Output is 752x1344, i.e. the edit threw away the upscale it was fed. | IMPROVABLE | Edit first, upscale last. | 80 |
| MBNUdUCDCm | image (1024 px) | Nano Banana 2.1, 9:16, 2K, refs = finished end card + LD01 v2 | 8 Dec 05:54 | "TEXT SWAP ONLY. Reproduce [REF End Card] exactly... Replace 'BLACK' / 'FRIDAY' with 'LAST DEAL'... 'OF 2026'... Update the floor reflection" | Everything else held (phone, text, crew, ladders). Sheet reads LAST DEAL OF 2026, reflection is mirrored correctly. | GOOD | "Reproduce exactly... ONLY CHANGE:" with the finished frame as reference works for a single text swap. | 65 |
| 4RkEiuu9Aa | image | Nano Banana 2.1, 1:1, 2K | 8 Dec 05:54 | same pattern, 1:1 | Text correct, but the sheet changed from a low crumpled heap into a tall flat banner covering the lower third of the phone; reflection text is scrambled. Not a "text swap only". | IMPROVABLE | Check the regenerated frame against the reference side by side; "only change" is a request, not a guarantee. | 65 |
| gOmGsaESXO | upload (1024 px) | SUGAR app screenshot | 19 Nov | n/a | Real app screen with prices and ratings; used as the truth for the phone screen. | Reference | Put the real UI on the board and compare the output to it. | 0 |

Before/after pair: Lw82wGvswO -> kse6wGo16B.

Not viewed on their own: LD01/LD02/LD03 and their v2 versions (seen only as the video's frames), the two upscales, the 1:1 and 9:16 Black Friday end-card stills beyond the references shown above.

### Workflow critique
- **Video route is sound and efficient.** 1 draft -> 1 HD for the Black Friday cut; 1 draft for the Last Deal cut. Zero rejected video generations. 8,100 of 12,490 credits (65%) is the single HD render, which was only paid after the draft was seen.
- **Seedance was the right model here**: first/last frame control plus a reference video for cloth timing. The prompt is long (about 230 words) but every beat was obeyed, because it is a timed script, not a mood essay.
- **The board's own finishing note is correct and should be a rule:** "comp the real screen onto the phone in Premiere - AI won't hold UI text and prices exactly." In this case the UI text did hold in the frames I checked, but the small pack labels did not.
- **Offer KV loop was wasteful.** LD04 (wrong count) -> LD04 v2 -> upscale (90) -> edit that returned to 1K (80) -> upscale again (90). The first upscale was paid before the look was locked and was discarded by the edit. About 140 credits on rejected or superseded steps out of 360 for the KV; small in credits, but it is exactly the "high-res before lock" habit to avoid.
- **Offer text generated in-model, then propagated.** "BUY 5 / AT JUST / ₹1,699 / Use Code: PICK1699" lives in the pixels of the end card, and the Last Deal re-skin was done by regenerating the whole frame twice (130 credits) to change two words on the cloth. It came out correct, but the 1:1 version drifted in composition. A layered end card (AI plate without text + type in the editor) would make each future re-skin a text edit.
- **Board bookkeeping.** The Workflow note says LD04 / LD04 v2 are "PARKED (not used)", while panel 04 is titled "OFFER KV - FINAL" and its v3 output was later re-uploaded as the reference for the Last Deal end cards. The note is stale. The "VID01 v2 ... (HD)" node still points at the Black Friday HD file (jUo2IBvLD0) and has not been run for the new text; the draft's HD deadline is 22 Dec 2026.
- **Naming and versioning are good** (LD01 / LD01 v2, P01 prompt nodes, a Video Versions list).

### Open questions
- The offer is "Buy 5" but every frame shows four products (the app screen has four tiles visible). Is that intended?
- Has the Last Deal cut been rendered in HD (deadline 22 Dec), or will the Black Friday HD be reused with a comp?
- Was the real app screen composited over the phone in the delivered edit?
- "LAST DEAL OF 2026" was produced on 8 Dec under a Space still named Black Friday; is there a separate delivery for it?

---

## 5. Bridal Makeup Video Storyboard (a352dada)

### Summary
Two unrelated quick jobs on one unstructured board, with default node names. (a) A one-line request was expanded by a prompt-generator into a ~640-word film script and sent to Seedance with the finished ad as a loose reference; settings contradicted the prompt and the output invented the products. (b) An offer sticker was added to a lip-gloss ad by regenerating the whole ad three times at the wrong aspect ratio. Both jobs are the wrong tool for the task. Evidence is thin (one video, three images), so read the critique as "what these four outputs show", not as a pattern for the whole team.

### Workflow as run
(a) Text node (one line: "Give me ultra detail Prompt for generate story size video, high light trousseau box...") + 9:16 kit image -> Assistant (GPT) with the 1:1 kit image attached -> generated prompt -> Seedance 2.5, 1:1, 5 s, 720p, kit image as "reference" (not first frame), SFX off. One run.
(b) Text node (offer copy + "create labal or stiker on same [ad]") -> three parallel Nano Banana 2.1 generators, 1:1, 2K, the 9:16 lip-gloss ad as reference.

### Examples

| ID | Type | Model + settings | Date | Prompt excerpt | What I saw (observed) | Verdict | Rule | Credits |
|---|---|---|---|---|---|---|---|---|
| xSIEtoCjfW | video | Seedance 2.5, 1:1, 5 s, 720p, image as reference only | 30 Nov 10:36 | "Create an ultra-detailed... advertisement in vertical 9:16 story format, 1080 x 1920 resolution, lasting 15 seconds. Make a premium bridal trousseau box the unmistakable hero..." | Square, 5 s. Closed box for ~1.6 s, then lid, headline and sticker all arrive inside one second. Contents are invented: a 12-pan eyeshadow palette, four brushes and three small black boxes, none of which are in the real kit (foundation stick, strobe cream tube, compact, lipstick, liner, blush palette). Labels garbled ("SUGI CMEEAR"). The box changes from the reference's two-tier vanity to a briefcase with a different lid between 1.9 s and 2.8 s. Headline "COMPLETE BRIDAL MAKEUP KIT" and sticker "EXTRA FREE GIFTS" are spelled correctly; "THE", "7 Full-Face Essentials + Free Trousseau Box" and "auto-added" from the real ad are gone. | WRONG | A product video must start from the real product frame (first frame), and the node settings must match the prompt. Never let the model fill a box with products. | 2,200 |
| WDwNwBWcXe | upload | Finished 1:1 bridal kit static, 1254x1254 | 30 Nov | n/a | Real kit: 7 named products in front of a beige trousseau box, headline, "Exclusively on website", EXTRA FREE GIFTS badge. | Reference | n/a | 0 |
| lJv5quEgv9 | image (1024 px) | Nano Banana 2.1, 1:1, 2K, ref = 9:16 ad | 30 Nov 12:33 | "We are running upto 25% off on gloss stick shades, please help add a copy: UP TO 25% OFF + BUY 2 GET 1 FREE on all shades USE CODE: B2G1 create labal or stiker on same @img1" | Offer text all correct. But the whole ad was re-rendered as a square: face, hand, headline and benefit icons are regenerated and rearranged, and the badge touches the headline. | IMPROVABLE | Adding a sticker is an edit job on the original file, not a regeneration. | 0 |
| KLXCa8xkqp | image | Same | 30 Nov 12:33 | same | Text correct ("UP TO 25% OFF + BUY 2 GET 1 FREE on all shades / USE CODE: B2G1"). Gold-rimmed badge overlaps the end of "MOISTURE." | IMPROVABLE | Check overlap with existing copy before accepting. | 0 |
| Do4zAi3pcl | image | Same | 30 Nov 12:33 | same | Cleanest of the three: badge bottom-right, no overlap, text correct. Still a square re-render of a 9:16 ad. | IMPROVABLE (best of set) | If you must generate, match the node's aspect ratio to the source. | 0 |
| gOaKQRgSXO | upload | 9:16 lip-gloss ad 941x1672 | 30 Nov | n/a | Finished ad: model holding the gloss stick, headline, three benefit icons. | Reference | n/a | 0 |

Not viewed: the 9:16 kit image (tCAT1CkmZJ).

### Workflow critique
- **Settings contradicted the prompt.** Prompt: 9:16, 1080x1920, 15 s, music and SFX. Node: 1:1, 5 s, 720p, SFX off. A 15-second, five-scene script was compressed into 5 seconds, which is why the box, headline and sticker all pop within one second. (Observed in metadata and frames.)
- **Wrong input wiring.** The finished static was attached as a general "reference", not as the first frame, so the model was free to redesign the box and contents. A 9:16 version of the kit image was on the board but was wired only to the text node; the video used the 1:1 image.
- **Over-long, delegated prompt.** About 640 words written by a prompt generator from a one-line ask. It asks for a list of generic products ("foundation, concealer, compact powder, blush, highlighter, eyeshadow palettes, eyeliner, mascara, lipsticks, makeup brushes, and beauty sponges") that the real kit does not contain, and the model drew exactly that. The negative list at the end ("avoid warped boxes... misspelled text... invented brand logos") did not prevent garbled labels.
- **Offer and headline text generated in-model in a video.** It happened to spell correctly, but the wording no longer matches the approved static.
- **No draft step.** 2,200 credits at 720p on the first attempt, where the other Spaces drafted at 480p for 1,000-1,800. One attempt, zero accepted, as far as this board shows.
- **Sticker job:** three 2K generations (0 credits charged, so no cost harm) to do what a text layer does exactly. The risk is not cost, it is that a regenerated face and regenerated claims text go out in place of the approved ad.
- **No naming.** "Text #1", "Image Generator #1 (2)", "Video Generator #1", "Assistant #1"; two different products on one board called "Storyboard".

### Open questions
- Was the bridal video or any sticker image actually used?
- Is "UP TO 25% OFF + BUY 2 GET 1 FREE" a valid stack of offers, and is the code B2G1 live? (Not something the output can confirm.)
- Why 1:1 when the request says "story size"?

---

## Cross-Space patterns

**What works (evidence in more than one Space)**
1. **Clean plate in, text in the edit.** Tinted Powder clean-plate clip (p84Na2Zehw) and the B2G1 blank plates (79CEpxBJAL, YMgSFiYWeC) are the cleanest outputs. The Card Fan board reached the same conclusion and wrote it down.
2. **"Copy X exactly... ONLY CHANGE: ..." with the previous frame as reference.** Held continuity across Card Fan keyframes (dt9HaRdXSL, gOh2NfpSXO) and the Last Deal re-skin (MBNUdUCDCm). It failed once when a second layout reference and a loose phrase were added (0ewao4JTfW) and drifted once on a re-frame (4RkEiuu9Aa).
3. **One packshot reference per product plus an explicit count.** Fixed duplicates (Lw82wGvswO -> kse6wGo16B) and an invented lipstick (1lX9ykdr4r -> rgBN9Aextc).
4. **Draft at 480p, approve, then HD once.** Curtain Drop: 1,800 draft -> 8,100 HD, no rejected video.
5. **First frame + last frame + timed beats** for a single continuous shot (CqnwKxaEEy).
6. **Structured boards** (numbered panels, P/LD/KF/V prefixes, v2 suffixes, a Workflow note) on Card Fan and Curtain Drop make the work reviewable. The Bridal board has none of this.

**What goes wrong**
1. **Letting the model invent the product.** Bridal video (reference not locked as first frame), C01 edit (node could not take the packshot). In both the output looked polished and was wrong.
2. **Generating before the reference or the decision is in.** B2G1 round 1 (200 of 620 credits) ran 5 minutes before the client frame arrived; Tinted Powder's first clip ran before the clean plate was exported; Card Fan made six keyframes before deciding to animate in Premiere.
3. **Upscaling before the look is locked.** Curtain Drop KV (upscale -> edit back to 1K -> upscale), B2G1 (three plates upscaled minutes after generation). Roughly 360 credits across the two Spaces.
4. **Using generation for things an editor does exactly.** Gradient backgrounds (s7tmY4Ml8e, Bh6bFIMoQR), an offer sticker (three lip-gloss renders), a two-word text swap on an end card (130 credits, one drifted).
5. **Node settings not matching the prompt.** Bridal: 9:16/15 s in the prompt, 1:1/5 s on the node. Lip gloss: 9:16 source, 1:1 node.
6. **"Pure black background" is not obeyed reliably** when a style reference is attached (megaphone, tape, tag). Plan a cut-out step.
7. **Stale board state.** Card Fan C00 re-run after the cards were made from it; Curtain Drop note says the KV is parked while it is in use; an HD node pointing at the old render.

**On-screen text: what the evidence says**
- In stills, Nano Banana 2.1 spelled every quoted offer string correctly in everything I checked: ₹1,299, PICK1299, ₹1,699, PICK1699, B2G1, the date line, LAST DEAL OF 2026. That is about 12 stills with offer text, no errors found.
- In video, large static text survived (tinted powder headline, BLACK FRIDAY cloth, phone UI prices). Small pack labels did not (curtain drop packs, bridal "SUGI CMEEAR").
- So the failure mode in this batch was not misspelling. It was wording drifting from the approved ad (bridal), layout drifting during a text swap (1:1 end card), and text being locked into pixels so every change needs a new generation. The rule still stands: generate plates, set offers in the edit.

**Credits (as found)**

| Space | Total | On rejected / superseded / reference-only | Note |
|---|---|---|---|
| Tinted Powder | 2,000 | 1,000 | first clip superseded by clean plate |
| B2G1 Black Friday 2 | 620 | 200 rejected + 270 early upscales | |
| Card Fan | 988 | 310 parked/rejected; 300 more became reference-only after the pivot | |
| Curtain Drop | 12,490 | about 140 (KV loop) | 65% is one HD render |
| Bridal | 2,200 | 2,200 if the video was not used (unknown) | no draft step |

Where evidence is too thin: whether any of these were delivered; whether HD/upscaled versions exist outside these boards; Bridal has one video and one image job, so it shows a risk, not a habit.

---

## Downloaded examples

All from the URLs returned by `creations_get` (videos = the playable preview mp4, images = ~1024 px preview, which the server delivers as JPEG).

| Path | Verdict | Why it is instructive |
|---|---|---|
| I:\VLPL\VT\SOP\team-work-assets\tinted-powder-b2g1\TdJOAZ2VNR.mp4 | IMPROVABLE | Before: animating a frame with baked-in text; product slides under static type |
| I:\VLPL\VT\SOP\team-work-assets\tinted-powder-b2g1\p84Na2Zehw.mp4 | GOOD | After: same prompt on the clean plate |
| I:\VLPL\VT\SOP\team-work-assets\bf-curtain-drop\jUo2IBvLD0.mp4 | GOOD | First/last frame + timed beats; UI text held at 1080p |
| I:\VLPL\VT\SOP\team-work-assets\bf-curtain-drop\Lw82wGvswO.jpg | WRONG | Before: duplicated products, missing crew |
| I:\VLPL\VT\SOP\team-work-assets\bf-curtain-drop\kse6wGo16B.jpg | GOOD | After: "exactly four, each once" + packshot refs |
| I:\VLPL\VT\SOP\team-work-assets\bf-card-fan\1lX9ykdr4r.jpg | WRONG | Before: edit node without packshot invents a generic lipstick |
| I:\VLPL\VT\SOP\team-work-assets\bf-card-fan\rgBN9Aextc.jpg | GOOD | After: canvas + packshot reference gives the real pack |
| I:\VLPL\VT\SOP\team-work-assets\bridal-storyboard\xSIEtoCjfW.mp4 | WRONG | Invented kit contents, settings contradict prompt, 2,200 credits |
