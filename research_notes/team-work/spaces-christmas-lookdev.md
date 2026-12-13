# Team work review: Christmas / Lookdev Spaces (Magnific)

Reviewed 2026-12-12, read-only. Nothing was generated, edited, tagged or moved; no credits spent.
"Observed" = I looked at the output (image or video frame sheets). "Inferred" = read from prompt text, node names or timestamps only.
Videos were judged from 12-frame contact sheets (start to end), not played back, so flicker, audio and sub-second motion are NOT assessed.
Credits come from creation metadata / creations_cost and cover only creations still attached to board nodes; re-rolls that were replaced on a node are not counted.

Spaces:
1. Christmas AI Video (a3695f15)
2. SUGAR Christmas 2026 Lookdev (a338e5a7)
3. SUGAR Tripstick AI Video Ad (Lookdev) (a34b5a74)
4. Lip and Cheek Tint (a36ae83b)

---

## 1. Christmas AI Video

### Summary
"Shake the Tree": a mitten shakes a fir branch, baubles drop and become three SUGAR Glide Peptide Gloss Sticks (02 Pink Pop, 04 Salmon Splash, 07 Brown Buzz) in snow. Three look-dev rounds and five Seedance 2.5 Draft videos. No final (HD) render exists; every video is a 480x854 Draft. The only item labelled approved is an uploaded still, "Final frame v4 - real shades (APPROVE)".

### Workflow as run
Real packshots -> generated product "reference sheets" + mitten sheet + location plate -> 4 look-dev stills (Reach, Shake, Transform, Reveal) -> Seedance 2.5 Draft, reference-to-video, one long 9-section prompt per draft. Round 1 on GPT 2.6 (2K), round 2 and 3 on Nano Banana Pro (2K). Drafts 02-04 feed only the real line-up + mitten sheet; Draft 05 adds an opening frame and an end frame as references.
Timeline (observed from createdAt): 8 Dec 11:35-12:22, i.e. three look-dev rounds and Drafts 01-03 inside 47 minutes; 10 Dec 05:03-05:22, Drafts 04-05 plus six opening/final frames in 19 minutes.

### Iteration chain (video), what changed
| Draft | Creation | Change vs previous (from prompts) |
|---|---|---|
| 01 v2 | CqV0Z9FEEy | 9 image refs (sheets + 4 look-dev frames), 10s, 2 shots, one red bauble morphs. Draft 01 v1 output is not on the board, could not view |
| 02 | CqVTk6iEEy | Refs cut to 2 (real line-up + Fair Isle mitten). Baubles tinted to shade colours. All three transform in a 2s window |
| 03 | vQcWlbta47 | 10s -> 8s, mitten "already shaking on frame one", each bauble given its own 1.3s slot, "no stick appears before its bauble falls" |
| 04 | vQ07GmFa47 | Concept change: no transformation, sticks drop from the branch; top-down single take, shake / pause / shake; baubles champagne gold |
| 05 | eIRrn4udqL | Low angle, WIDE/CLOSE intercut; opening frame v3 and final frame v4 added as @Image3 / @Image4 |

### Examples
| # | Creation | Type | Model + settings | Date | Prompt excerpt | What I SAW | Verdict | Reusable rule | Credits |
|---|---|---|---|---|---|---|---|---|---|
| 1 | eIRrn4udqL | video | Seedance 2.5 Draft, 9:16, 8s, 480p, SFX on | 10 Dec | "Two setups, hard cuts... settles to exactly @Image4: three sticks standing, logos to camera" | Sticks drop one at a time, last 3s holds on a frame matching the approved end still, SUGAR legible, light matches across cuts. At 3.69s a gold bauble ghosts in front of the falling Salmon stick in the CLOSE shot. Pink Pop reads coral-red, not the dusty rose of the real line-up | GOOD (best of five), improvable | Give the video model an approved first frame and end frame; text alone did not hold product or order | 1600 |
| 2 | vQcWlbta47 | video | Seedance 2.5 Draft, 9:16, 8s | 8 Dec | "No stick appears before its bauble falls" | First stick is standing in the snow at 2.35s while all three baubles still hang; sticks are tiny in the wide; end shot Pink Pop is red, Salmon is orange; star-shaped specks on the sticks in the last second | WRONG | A negative sentence does not enforce event order; split into shots or anchor with frames | 1600 |
| 3 | CqVTk6iEEy | video | Seedance 2.5 Draft, 9:16, 10s | 8 Dec | "as each bauble falls it passes through a small puff... comes out as the closed gloss stick" | Two sticks already lie in the snow at 4.6s while a bauble is still mid-air; mitten pattern drifts (snowflake band at 0.4s, plain red at 1.3s); left stick's SUGAR reads mirrored in the top-down; 4s of static hold | WRONG | Three object transformations in a 2s window is beyond one clip; one transformation per shot | 2000 |
| 4 | vQ07GmFa47 | video | Seedance 2.5 Draft, 9:16, 8s | 10 Dec | "90-degree TOP-DOWN... ONE Pink Pop stick slips out... The mitten freezes" | Top-down held, one stick then a pause then two more, mitten knit consistent. Background behind the tree is flat pink, tree looks artificial/flocked; prompt asked for clean snow | IMPROVABLE | Simplifying the action (no morph) made the model obey; the set still needs an image anchor | 1600 |
| 5 | CqV0Z9FEEy | video | Seedance 2.5 Draft, 9:16, 10s, 9 refs | 8 Dec | "one small red bauble drops... morphs top-down into the closed Pink Pop stick" | Plain red mitten, a red stick appears mid-air at 5.4s, cut to top-down where the three sticks pop in one by one beside a bauble; logos legible | IMPROVABLE | Nine references did not beat two; more refs is not more control | 2000 |
| 6 | jUanaFQLD0 -> CqMypgJEEy -> LwfYQGxswO | image | Nano Banana Pro 2K 9:16 (v2, v3); v4 is an upload | 10 Dec | v3: "Change only the light and how the products sit in the scene... not cut-out products placed on a background" | v2: product geometry and logo correct but flat, pasted look. v3 relight: rim light, contact shadows, snow on rims, but shades darken (Pink Pop goes maroon). v4 upload restores the lighter shades | GOOD (as a chain) | Lock geometry first, then a "change only the light" edit pass; re-check shade colour after every relight | 75 + 75 (v4 upload 0) |
| 7 | s7fagJCl8e | image | Nano Banana Pro 2K 9:16, 5 real refs | 8 Dec | "chunky, thick, straight cylinder about 9 cm long and 1.9 cm wide... Do not redesign" | Three sticks drawn as stepped crayon/chubby-pencil shapes with a narrower cap; not the straight cylinder of the real line-up. Logos fine | WRONG | Measurements and "do not redesign" in text did not stop a redesign; when the camera angle changes, check silhouette before anything else | 75 |
| 8 | LwahVmkswO, bxBdoxE5Y2 | image | GPT 2.6 2K medium; Nano Banana Pro 2K | 8 Dec | "Look-dev frame 3, The Transformation" | Both show a bauble fused onto the top of a stick (half-bauble hybrid), plain or wrong mitten, slim pink tube in the NBP one | WRONG | A mid-transformation still invites hybrids; storyboard the before and after, not the in-between | 135; 75 |
| 9 | 5joBkboKxe | image | Nano Banana Pro 2K, real refs | 8 Dec | "Each object is either a whole bauble or a whole closed stick, never a mix" | Whole stick, whole stick, whole bauble as asked; shapes close to the real line-up; mitten shown palm side so the snowflake band is lost | IMPROVABLE | The "either/or" wording worked once real product photos were the refs | 75 |
| 10 | s7CWHbnl8e | image | Nano Banana Pro 2K edit | 10 Dec | "Change only the light, so it looks shot at the same minute and place as Final frame v4" | Opening frame with mitten, gold baubles, low sun and long shadows that match the end frame | GOOD | Relight the start frame to the approved end frame before any video | 75 |
| 11 | 0ePOvw3TfW | image | GPT 2.6 2K 16:9 | 8 Dec | "Product reference sheet of the closed lipstick-style gloss stick" | Clean three-view sheet with a coin for scale, logo correct | IMPROVABLE | A generated sheet of a product is a copy of a copy; round 3 dropped it for the real line-up and accuracy improved | 135 |

### Workflow critique
- Attempts per accepted result: 5 video drafts, 0 accepted finals. 8,800 credits on drafts (creations_cost), none finalised to HD. Evidence: all five are resolution "Draft", 480x854.
- Draft mode was used correctly: nothing was rendered high-res before the look was locked. Stills, however, were all generated at 2K from the first look-dev pass (15 GPT 2.6 at 135 = 2,025; 18 Nano Banana Pro at 75 = 1,350), including two rounds later archived.
- Reference strategy only became sound at Draft 05. Drafts 02-04 gave the video model two references and a 3.5-4k character prompt, and in each one the model broke a rule the prompt stated explicitly (observed: order of events, mitten pattern, shade colour, background).
- Over-long prompts: every video prompt has 9 numbered sections plus a repeated GLOBAL LOCK block. Hex codes (#9A4F54 etc.), "4.8 times as long as wide" and the negative list were not honoured in Drafts 02-03 (observed). The one draft that obeyed its action (04) was the one where the action was simplified, not the one with more words.
- Three look-dev rounds ran inside 35 minutes on 8 Dec (inferred from timestamps). That pace leaves little room for a person to review a round before the next; rounds 1-2 share the same hybrid-bauble failure.
- Concept drifted between drafts (coloured baubles that transform -> gold baubles, sticks just drop) without a note on the board saying why. The LD3 frames and Drafts 02-03 are now stale but still sit in the ACTIVE panel.
- Naming: panels (ARCHIVE / ACTIVE) and draft numbers are clear. Archive generators are all called "Image Generator"; Draft 01 text nodes point at node ids that no longer exist on the board.
- The approved end frame is an upload, so whatever fixed the shades happened outside the board and is not reproducible from it.

### Open questions
- What was done to produce "Final frame v4" (retouch outside Magnific)? Which shade values are the brand-correct ones?
- Was the transformation idea dropped on purpose, or because it kept failing?
- Is the plan to finalise Draft 05 to HD, or re-run with the fixes above?

---

## 2. SUGAR Christmas 2026 Lookdev ("Arm Candy")

### Summary
A 22-image key-art / film-frame set for three products (Tripstick, Lookbook, Mettle) with a locked heroine, three friends and two locations. Well organised board with a Read Me. Everything was generated once, in a single batch run; there is no iteration and no video.

### Workflow as run
Uploaded product images -> 4 "Lock" plates (heroine, friends, flat, foyer/lift) -> 14 film frames + 3 tabletop "Clicks" + 1 key visual, each a text node feeding a Nano Banana 2.1 generator (16:9, 2K) with locks and product images as references.
Observed from createdAt: all 22 generations are stamped 14 Nov 10:57-10:58. creations_cost reports 0 credits for the ones checked (P3EtoVH42C, ksDYGmj16B); metadata shows credits 0 on all 22.

### Examples
| # | Creation | Type | Model + settings | Date | Prompt excerpt | What I SAW | Verdict | Reusable rule | Credits |
|---|---|---|---|---|---|---|---|---|---|
| 1 | P3EtoVH42C | image | Nano Banana 2.1, 16:9, 2K | 14 Nov | "Character reference plate... Two views side by side on one seamless warm champagne backdrop" | Clean two-view plate, same face, hair, dress in both | GOOD | Neutral two-view lock plate before any scene | 0 |
| 2 | 9ZQhIpnNYZ, yiCIBKoPW9, Ebzi9pAuuO, w4hXpH97EI | image | same | 14 Nov | "Keep exactly: the woman in @Lock Heroine... the friends in @Lock Friends" | Heroine and the three friends are recognisably the same people across foyer, pyjama morning, lid-mirror and party frames (hair, skin tone, wardrobe colours hold) | GOOD | Lock plates as references on every frame keep a cast consistent across 15+ stills | 0 |
| 3 | huRyzuXvqL ("Mettle - Open Palette (real)") | upload | n/a | 14 Nov | n/a | The reference is a marketing crop of three crushed pans with the text "What's inside... 18 shades"; it does not show the case, lid, mirror or pan layout | WRONG (reference) | Name a reference for what it actually shows; a texture crop is not a product reference | 0 |
| 4 | JNaodexOq4, If6JU4TtvE, Ebzi9pAuuO | image | same | 14 Nov | "exactly the SUGAR Mettle Eyeshadow Palette in @Mettle open palette: mulberry-chrome case, mirror lid, eighteen pans in three rows of six. Do not redesign it" | Three different palettes: 3x6 in a mulberry case (Click), a small pink case with a different grid (top shot), a bronze-edged case with different rows (lid mirror). None can be checked against the real product because no reference shows it | WRONG | "Exactly as in @ref" is meaningless when the ref does not contain the thing; the model invents and each frame invents differently | 0 |
| 5 | lJ8DT0pgv9 | image | same | 14 Nov | "pink croc-panel Pink Parade version... one rose-gold bullet has just clicked out of the bottom" | Attractive tabletop; pink croc case. Both connected references show the GOLD glitter case, so the pink croc finish is from text. An uncapped lipstick points downward out of the base. The real shoot photos in the Tripstick Space show capped tubes sitting in bottom slots | WRONG (product truth) | Variant finish and mechanism need their own real photo; do not describe a mechanism from a PDP headline | 0 |
| 6 | ksDYGmj16B | image | same, 6 refs | 14 Nov | "Campaign key visual... the Tripstick on its chain over her shoulder... reaches into the open Mettle palette on the table" | Strong composition, heroine brightest, calm left third as asked. Tripstick is a gold handbag-sized crossbody (gold, though the prompt says pink croc); Lookbook is a small gold object held up; no Mettle palette visible on the table | IMPROVABLE | A crowd key visual will not carry three accurate products; comp real packshots in afterwards | 0 |
| 7 | rgecndPxtc | image | same | 14 Nov | "in the small rectangular mirror on its back we see her lips" | Back of case with rectangular mirror above a pink glitter panel, lips in mirror, face soft behind. Layout agrees with the real back photo in the Tripstick Space | GOOD | A specific, physically true product fact in the prompt plus a ref that shows it gets obeyed | 0 |
| 8 | 6AHamqFiJO, huRPJcVvqL | image | same | 14 Nov | "thumb pressing the base... one bullet clicked out of its base" | Lift close-up: small pink case, bullet protruding from the base. Dance floor: the case is worn as a handbag-sized crossbody, far larger than in the lift frame | IMPROVABLE | State product scale against a hand in every prompt; scale drifted between frames | 0 |

### Workflow critique
- The Read Me says to run the four Locks first and "keep re-rolling until you like them". Timestamps show locks and all downstream frames generated within the same two minutes, so the locks were not reviewed before 18 frames were built on them. It worked for the cast (observed consistent) and failed for the products.
- "Product Truth - Real References" is the weak point. Three of the four are PDP marketing tiles with headline text baked in; the Tripstick ones show the gold variant while every prompt asks for pink croc; the Mettle one shows no palette at all. Product drift in the outputs follows directly (observed in examples 4, 5, 6).
- Attempts per accepted result: 1 per node, nothing marked as picked or rejected. There is no evidence on the board of a review step.
- 2K for a first pass on 22 frames is high-res before the look was locked; it cost nothing here (0 credits recorded) so the waste is time, not credits.
- Prompts are a sensible length (roughly 900-1,900 characters) and well structured: keep-list, shot, look. This is the best prompt hygiene of the four Spaces.
- Naming and layout are good: numbered panels, shot numbers that match the deck, one text node per generator.
- Evidence is thin on: whether anything here went on to video or to a client; I found no downstream nodes.

### Open questions
- Are real photos of Pink Parade, Lookbook (closed and open) and the Mettle case available? The Tripstick Space got real shoot photos nine days later (23 Nov).
- Is 0 credits a plan allowance for Nano Banana 2.1, or a refund?

---

## 3. SUGAR Tripstick AI Video Ad (Lookdev)

### Summary
Six storyboard frames for a product video, run three times in 37 minutes on 23 Nov: v1 (GPT 2.6) and v2 (Nano Banana Pro) from PDP renders, both off-model; v3 from real shoot photos, mostly on-model. The board is honest about this (panels labelled "off-model", "wrong lid mirror", "wrong clasp"). No video was generated.

### Workflow as run
PDP renders + reference reel -> 3 frames on GPT 2.6 -> 6 frames x2 on Nano Banana Pro -> real shoot photos uploaded -> new page "LD v3 - Real Product": Product Lock text + 3 real photos per frame -> Nano Banana Pro 1K 9:16 x2 -> pick -> logo-fix edit pass against a nameplate crop -> picks list in script order. Frame 2 escalated through four prompt versions and ended on a Swap Anything background replacement of the real photo.
Timeline (observed): 13:26 PDP uploads, 13:27 v1, 13:37 v2, 13:49 real photos uploaded, 13:52 v3, 14:00 fixes, 14:03 swap.

### Iteration chain, Frame 2 "Three in One"
| Step | Creation | What changed | Observed result |
|---|---|---|---|
| v1 | lJmTfxmgv9 | 3 real refs + long Product Lock, case floating, tubes rising into bottom slots | Case redesigned: rounded smooth body, no frame, no bead trim, no clasp |
| v2 | UPaDq0fwny | "Use the arrangement and angle of @Open Slots", case lying on marble, slots to camera | Two cases fused side by side, two nameplates |
| v3 | MBO1cZgDCm | Added "ORIENTATION IS CRITICAL" paragraph, 4 refs incl. top-down and nameplate | Redesigned again: smooth rounded box with a heart-shaped clasp, discs on the face |
| v4 | fHnPapECDY | Switched to "Edit the real photo... keep the case EXACTLY... change only the setting and the tubes" | Case now accurate, but six tubes (three original + three standing on the case), grey studio background unchanged, nameplate smeared |
| swap | rgBYjGRxtc | Swap Anything on the real photo, background prompt only | Real case and tubes preserved, warm marble set. Output is 1438x1080 landscape, tubes are not moving into the slots, logo slightly soft |

### Examples
| # | Creation | Type | Model + settings | Date | Prompt excerpt | What I SAW | Verdict | Reusable rule | Credits |
|---|---|---|---|---|---|---|---|---|---|
| 1 | lJm0lRVgv9 | image | GPT 2.6 (auto), 9:16, 1K | 23 Nov | "case opened on its hinge, lid lifted to reveal a built-in mirror on the inside face" | Beautiful render of a hinged trunk with a mirror in the lid and lipsticks standing in the top. The real product has no lid: mirror strip on the back, tubes in bottom slots | WRONG (the prompt, not the model) | The model obeyed a false brief. Verify the mechanism from the physical product before writing a single prompt | 80 |
| 2 | MBO1E1ADCm | image | Nano Banana Pro, 9:16, 1K, x2 | 23 Nov | "two hands... push to click" | Good hands and front panel; a lipstick emerges from a corner with a glow | WRONG | PDP renders are marketing, not geometry (the board itself now labels the panel "renders - not for geometry") | 75 |
| 3 | WDSqJzFcXe | image | Nano Banana Pro, 9:16, 1K, 3 real refs | 23 Nov | "PRODUCT - match the real photos exactly... two panels... bead trim... quilted clasp tab" | Case matches the real front photo: two glitter panels, bead trim, corner caps, clasp, nameplate with black S roundel and SUGAR, three discs and loop rings on top. Three uncapped bullets in front | GOOD | A simple hero angle that matches a real reference photo's angle comes out on-model first time | 75 |
| 4 | WDSqJzFcXe -> jU8WkftLD0 | image | Nano Banana Pro edit, 1K | 23 Nov | "Change ONLY the logo on the rose-gold nameplate so it matches @logo master exactly" | At 1024px I cannot see a difference between before and after; the nameplate read SUGAR with a black roundel in both | IMPROVABLE | A logo fix needs a stated defect and a zoomed check; at 1K the monogram is a few pixels, so do logo passes on a crop or at higher res | 75 |
| 5 | lJmTfxTgv9 -> N2btySZ6D9 | image | Nano Banana Pro, 1K | 23 Nov | v2: "TOP PORTION - critical... three flush closed round discs set INTO the top surface... no knobs" | v1: rounded corners and three raised knobs on top. v2: square frame with corner screws, discs flush in the top, loop rings at the ends, mirror strip reflecting lips; close to the real back photo | GOOD | Fix one named defect per re-roll and add the reference that shows that surface | 75 + 75 |
| 6 | MBO1cZgDCm | image | Nano Banana Pro, 1K, 4 refs | 23 Nov | "ORIENTATION IS CRITICAL: the three lipstick slots are on the BOTTOM edge" | Third redesign of the case in a row (see chain) | WRONG | When two prompt rewrites fail the same way, stop rewriting; change the method | 75 |
| 7 | rgBYjGRxtc | image | Swap Anything (background swap), 1080 | 23 Nov | "Glossy cream marble tabletop under warm golden light..." | Real product intact on a new set; wrong aspect (landscape) and static | IMPROVABLE | For a hard angle, keep the real photo and replace the world around it; crop/shoot the source in the delivery aspect first | 565 |
| 8 | gOhVjk7SXO | image | Nano Banana Pro edit, 1K | 23 Nov | "Frame 4 - Logo Fixed" | Front of case accurate and logo legible; a capped tube emerges from the bottom edge. Fingers enter from four directions, more hands than one person has | IMPROVABLE | Count hands before picking; say "one person, two hands" and where each is | 75 |
| 9 | vQGOIBXa47 | image | Nano Banana Pro edit, 1K | 23 Nov | "Frame 6 - End Swing" | Case hanging on its chain, geometry and nameplate match the real front | GOOD | End frames with the product alone are the safest to anchor a video on | 75 |
| 10 | 1lXzI59r4r | image | Nano Banana Pro, 1K | 23 Nov | "box geometry from the real front; finish only from PDP 02 and 03" | Three cases in gold, pink, mauve on marble with bullets in front; middle case shows two bullets and a cropped nameplate, the others three | IMPROVABLE | Splitting "geometry from real, finish from render" is a sound idea; count the SKUs in the result | 75 |

### Workflow critique
- Real product photos arrived 23 minutes into the session, after two full rounds. Credits seen on off-model rounds: v1 3 x 80 = 240, v2 12 x 75 = 900, total 1,140 of 2,830 seen in this Space (about 40%). Nodes are set to 2 generations each, so the true totals are somewhat higher than what is still attached.
- Attempts per accepted result on v3: Frames 1, 4, 5, 6 took one run of two plus (for 1, 4, 6) a logo pass; Frame 3 took two; Frame 2 took five attempts across three methods and the accepted pick still does not show the scripted action.
- Frame 2 is the clearest "wrong tool" case: three text-to-image rewrites, each longer than the last, each redesigning the product. The switch to editing the real photo and then to Swap Anything is the right instinct, taken two attempts late.
- Resolution discipline is good here: everything at 1K until picks exist. The single expensive call was the 565-credit swap.
- The Product Lock text block is a good practice (one written description reused in every frame), but it sits beside the Brief node whose "product truths (from the PDP images)" are the source of the v1 errors. The brief was not corrected after v3.
- Versioning is the best of the four Spaces: a history page, panels labelled with why they were superseded, a picks list titled "rev 2" in script order. List nodes are still named "List #1" to "List #15".
- No video exists, so nothing here tests whether these frames survive motion.

### Open questions
- Does the tube leave the bottom edge capped (as in the real photos) and what does the user actually press? Storyboard v3 says "fingertip on the top edge"; the Christmas Lookdev Space says "pressing the base".
- Were the real photos shot only after v2 failed, or available earlier?
- What was wrong with the logos before the three logo-fix passes? Not visible at preview size.

---

## 4. Lip and Cheek Tint

### Summary
Pre-production only: nine assets, all generated between 05:53 and 05:55 on 9 Dec, placed on the board with no connections, no prompts as nodes, no scenes and no video. Three face locks, three character sheets, one product prop sheet, a day and a night location plate.

### Workflow as run
Text-to-image face lock (Nano Banana Pro, 928x1152) -> Character generator sheet from that face (Nano Banana 2.1, 4K, 5056x3392) x3; product prop sheet and location plates from text only (Nano Banana Pro). Stopped there.

### Examples
| # | Creation | Type | Model + settings | Date | Prompt excerpt | What I SAW | Verdict | Reusable rule | Credits |
|---|---|---|---|---|---|---|---|---|---|
| 1 | dtRp3B1XSL, lJCLfUlgv9, gOEsCJmSXO | image | Nano Banana Pro, 928x1152 | 9 Dec | "Face lock, chest-up portrait... Flat 18% neutral mid-grey seamless background, even soft frontal light" | Three distinct, neutral, evenly lit faces, each with one memorable marker (freckles, beauty mark, silver streak). Viewed the freckled one directly; the other two via their sheets | GOOD | One distinguishing feature per character plus flat neutral light makes a usable identity anchor | 75 each |
| 2 | 0ePWyNNTfW, iGjNxwv3uK, JNqwHlpOq4 | image | Character generator, Nano Banana 2.1, 4K | 9 Dec | (no prompt stored; 1 reference) | Front, back and three-quarter head for each; face matches its lock. One sheet is barefoot, two wear shoes; trousers vs leggings differ | IMPROVABLE | 4K sheets before any scene is approved is spend ahead of need; make sheets at 1-2K and upscale the ones that survive | 145 each |
| 3 | N2r41Ai6D9 | image | Nano Banana Pro, 1264x848 | 9 Dec | "One slim rounded-rectangle frosted-glass lip and cheek tint tube with a polished silver cap... Exact geometry, materials and colour" | A generic frosted tube with silver cap, doe-foot wand, fingertip and coin for scale. No brand, no reference image | WRONG (method) | "Exact geometry" of a product that was never shown is an invention; a prop sheet must start from a photo of the real product | 75 |
| 4 | jUvrh7XLD0 -> s7fjfxXl8e | image | Nano Banana Pro, 9:16 | 9 Dec | "10mm full-frame fisheye lens at knee height... flatiron-style red-brick building with a white roller shutter" | Day plate and night plate share the same building, shutter graffiti, street box and crosswalk; only the light changes (teal day, red/green neon night) | GOOD | Make the night version as an edit of the day plate so geometry holds across time of day | 75 each |

### Workflow critique
- Nothing downstream exists, so attempts-per-accepted-result cannot be measured. Total seen: 885 credits (3 x 75 + 3 x 145 + 75 + 2 x 75).
- The location-plate prompt carries a GLOBAL LOCK paragraph about handheld shake, lens kit, film stocks for night, voices and score. None of that applies to an empty still; it is copied boilerplate that the image model can only ignore or misread.
- The product is the one thing a product film cannot invent, and it is the only asset here made with no reference.
- Board hygiene: creation nodes carry the first words of their prompt as names (three nodes all called "Character generator", three called "Face lock, chest-up portrait of one young woman"); nothing says which character is which or what the film is.
- Evidence too thin to judge the method beyond pre-production.

### Open questions
- Is there a real SUGAR lip and cheek tint this is for? If so, where are its photos?
- Was this board abandoned, or continued somewhere else (another Space, another tool)?

---

## Cross-Space patterns

1. Product accuracy tracks the reference, not the prompt. On-model results (Tripstick v3 frames 1, 3, 6; Christmas final frame v2; Draft 05) all had a real photo of that exact surface or an approved frame as reference. Off-model results (Tripstick v1/v2, Frame 2 v1-v3; Mettle in three shapes; LD3 Frame 4; the lip tint tube) had a render, a marketing tile, a generated sheet or nothing. Wording such as "exactly", "do not redesign", hex codes and millimetres did not change that in any case I looked at.
2. The product mechanism was guessed from PDP headlines in two Spaces (hinged lid with mirror; bare bullet clicking out of the base) and only corrected when shoot photos arrived. The same physical fact is written three different ways across boards.
3. When an output broke a rule, the response was usually a longer prompt. Tripstick Frame 2 (three rewrites, three redesigns) and Christmas Drafts 02-03 show this did not work. What did work: changing method (edit the real photo, swap the background, add first/end frames) or simplifying the action (Draft 04).
4. Video prompts are 3.5-4k characters with nine sections and a boilerplate GLOBAL LOCK that is also pasted into still-image prompts where it has no meaning. The only prompts the models consistently obeyed were the short "keep X, change only Y" edit prompts.
5. Speed over review. Timestamps show whole rounds seconds or minutes apart: 22 frames in two minutes; three look-dev rounds in 35 minutes; v1 to v3 in 37 minutes; nine pre-production assets in under three minutes. Locks that the Read Me says to approve first were consumed downstream in the same minute. I cannot tell from the boards who or what ran them; the effect is that review happened after the spend, not before.
6. Draft-first is respected for video (all five videos are Draft) and for Tripstick stills (1K). It is not respected for Christmas stills (2K from round 1) or the Lip Tint character sheets (4K before any scene).
7. No Space reaches a finished video. Two have stills only, one has pre-production only, one has five drafts and no HD render. So none of this work yet shows whether the frames hold up in motion at delivery resolution.
8. Board hygiene varies from very good (Christmas 2026 Lookdev panels and Read Me; Tripstick history page and labelled failures) to none (Lip Tint). Common gaps: default node names ("Image Generator", "List #7"), no marker for picked vs rejected except in Tripstick, concept changes not written down, approved assets arriving as uploads with no record of what was done to them.

## Downloaded examples
All saved from the URLs returned by creations_get / creations_read (previewUrl for images, mp4 url for videos; both videos under 4 MB). Preview images are JPEG data, saved as .jpg.

| Path | Verdict | Why it is here |
|---|---|---|
| I:\VLPL\VT\SOP\team-work-assets\christmas-ai-video\vQcWlbta47.mp4 | WRONG | Draft 03: stick in the snow before any bauble falls, shades off (before) |
| I:\VLPL\VT\SOP\team-work-assets\christmas-ai-video\eIRrn4udqL.mp4 | GOOD | Draft 05: same idea anchored with opening and end frames (after) |
| I:\VLPL\VT\SOP\team-work-assets\christmas-ai-video\jUanaFQLD0.jpg | IMPROVABLE | Final frame v2: accurate product, pasted-on look (before) |
| I:\VLPL\VT\SOP\team-work-assets\christmas-ai-video\LwfYQGxswO.jpg | GOOD | Final frame v4: relit and shade-corrected, the approved end frame (after) |
| I:\VLPL\VT\SOP\team-work-assets\tripstick-lookdev\lJm0lRVgv9.jpg | WRONG | v1 mirror: model obeyed a brief that described a mechanism the product does not have |
| I:\VLPL\VT\SOP\team-work-assets\tripstick-lookdev\MBO1cZgDCm.jpg | WRONG | Frame 2 v3: third prompt rewrite, third product redesign (before) |
| I:\VLPL\VT\SOP\team-work-assets\tripstick-lookdev\rgBYjGRxtc.jpg | IMPROVABLE | Frame 2 via background swap of the real photo: product intact, wrong aspect, no action (after) |
| I:\VLPL\VT\SOP\team-work-assets\christmas-2026-lookdev\ksDYGmj16B.jpg | IMPROVABLE | Key visual: cast and composition hold, three products do not |

Housekeeping note: while renaming my own downloads from .png to .jpg I used a glob that also caught four files in two sibling folders written by another reviewer (bf-card-fan: 1lX9ykdr4r, rgBN9Aextc; bf-curtain-drop: Lw82wGvswO, kse6wGo16B). I renamed those four back to .png straight away. Inferred from folder timestamps that they were .png originally; whoever owns those folders should confirm.
