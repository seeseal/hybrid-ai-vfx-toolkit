# Slow Maxxing (Quench snail-mucin mask film) — review notes

Source: Magnific project "Slow Maxxing" (931b6626-0a2a-480d-ae82-f9cfcf4b6103), read-only review on 2026-12-12. Nothing was generated, edited, tagged or moved; no credits spent.
Convention: **[SEEN]** = observed in the output by viewing it; **[INFERRED]** = deduced from prompts, metadata, board wiring or timestamps. Credits are what `creations_cost` reported.

## Summary

1. 215 creations, 30 Nov – 8 Dec 2026, 41,149 credits charged. No assembled film and no shot marked approved exists in the project; the furthest point reached is draft/1080p takes of 4 of 14 storyboard shots.
2. The look was built three times with three different women: an invented character "Meera" in 3:4 (30 Nov), real-talent sheets in 9:16 (4 Dec morning), then a "NewModel" in 16:9 (4 Dec afternoon onward). Each change was a full regeneration, not a reframe.
3. Stills are the strong part: the image model holds the pack label and the two-piece mask well. Video is the weak part: Seedance 2.5 garbles the pack text and turns the clear hydrogel mask white as soon as it lifts off the face.
4. What clearly helped: start-frame instead of loose references (framing held), a real-footage performance reference for the peel (action order held), splitting one hard action into simpler shots, drafting at 480p.
5. What clearly cost: prompts of 3,000–7,000 characters whose camera and "do not" lines were ignored; paying for 1080p and upscales on takes that still had the defect; 9,687 credits (24%) of unrelated work filed in the same project.

## Workflow as actually run

**Phase A — 30 Nov, Space "Quench — Slowmaxxing Reel (4:5)"** (57 nodes; the generators are actually set to 3:4, 896x1200)
- Inputs: 2 pack photos, client storyboard, later 2 official mask photos (worn, flat).
- Text-only character sheet "Meera" (Nano Banana 2.1, 2K), hydrogel-mask prop sheet, two location sheets (1K).
- 14 keyframes KF01–KF14 (Nano Banana 2.1, 1K, 3:4), each wired to character + prop + location + official photos. Second pass at 11:20 after the flat location was swapped for an uploaded reference (MBP2AakDCm).
- Three Seedance 2.5 multi-shot nodes (GEN A 9s/5 cuts, GEN B 8s/3 cuts, GEN C 12s/4 cuts, 3:4, 480p) wired to Blender playblasts as video reference. **[INFERRED]** never run: the nodes hold no creation, the project holds no 3:4 video, and the panel title says not to run without sign-off.

**Phase B — 4 Dec, Space "Quench – Slowmaxxing (9:16)"** (80 nodes; despite the name it ends up holding the 16:9 "v004" boards)
- 3 real talent photos uploaded → 4K close-up/front/back (145 cr each) → character sheets assembled off-platform and re-uploaded (Her_CharacterSheet_v1/v2).
- Location plates generated at 4K 4:5 and 9:16 (office, home, street; 15 images), sheets assembled off-platform.
- 15 vertical 9:16 storyboard frames Gen_SB01–SB11 (2K) at 10:13–10:17.
- 25 minutes later the format changed to 16:9: new character sheets (Gen_Sheet_Office_v2 / Home_v3), location plates outpainted to 16:9 (3 × 130 cr), 14 frames G4_SB01–SB14 regenerated (10:43).
- 10:58: character replaced again — "NewModel" sheets uploaded and enhanced 4x (2 × 450 cr); 13 frames regenerated at 11:06; mask shots regenerated twice more (11:16, 11:25) as the mask prop went clear → white → "absorbed".
- 11:38: first video drafts, SC01_SH010 and SH020, Seedance 2.5, 480p, three images passed as loose references (not as a start frame).

**Phase C — 7 Dec**
- SC01 drafts v002 and v003 (prompt rewrites only).
- New start frames with Nano Banana 2 / 2 Flash (1K–2K), then Seedance 2.5 **start-frame** mode at 480p: sachet tear (1 draft → 1080p), mask peel (4 drafts).
- Real phone footage of the peel uploaded (A-0107_peel_reference, 6 s, vertical); 3 takes at 8 s with image + video references.
- Video upscale (Magnific Creative, to 1920x1072) of one peel take. 11 SFX (ElevenLabs) and 1 music bed (Lyria 3) generated.
- **[INFERRED]** editing/assembly, if any, happened outside Magnific; nothing in the project shows it.

**4:5 vs 9:16 vs 16:9:** never reframed. Every format change was a regeneration from prompts with different sheets (and a different woman). Only the three empty location plates were outpainted (4:5 → 16:9).

**Related unfiled Space "Slowmaxx Launch"** (a36d3914…): a different job — paper-cut hare and tortoise, a snail-shaped handbag, cherry blossom; Nano Banana 2 at 2K 9:16 and one Seedance 2.5 node (17 s, 720p). Its creations are not in this project and were not reviewed.

## Inventory

| Type / model | Count | Credits | Notes |
|---|---|---|---|
| Uploads (image 40, video 1) | 41 | 0 | includes off-platform sheets re-uploaded, two files uploaded twice |
| Image, Nano Banana 2.1, 1K | 30 | 350 | Phase A; 22 of them report 0 credits (reason not visible) |
| Image, Nano Banana 2.1, 2K | 67 | 4,290 | storyboard frames, sheets |
| Image, Nano Banana 2.1, 4K | 19 | 2,755 | talent + location lookdev |
| Image, Nano Banana 2 (2K) | 7 | 525 | 7 Dec |
| Image, Nano Banana 2 Flash (1K) | 9 | 675 | 7 Dec start-frame edits |
| Outpaint (BFL expand) | 3 (+3 empty expander shells) | 390 | location plates to 16:9 |
| Enhance (Magnific Precision, 4x) | 2 | 900 | character sheets |
| Change camera | 1 | 135 | |
| Video, Seedance 2.5, 480p | 14 | 14,440 | all Quench |
| Video, Seedance 2.5, 1080p | 1 | 3,160 | sachet tear |
| Video, Seedance 2.5, 720p / Draft | 3 | 5,400 | not Quench (see below) |
| Video upscale, Magnific Creative | 2 | 7,634 | one Quench (3,497), one not (4,137) |
| SFX, ElevenLabs | 11 | 265 | not listened to |
| Music, Lyria 3 | 1 | 80 | not listened to |
| Voiceover, ElevenLabs v4 | 1 | 150 | not Quench |
| **Total** | **215** | **41,149** | |

By day: 30 Nov 38 items / 415 cr · 4 Dec 114 / 15,207 · 7 Dec 58 / 20,977 · 8 Dec 5 / 4,550.

Filed here but not this film (9,687 cr, 24%): IfGPmLotvE (5 s orbit draft, prompt "Create a video", 1,000) and its upscale 6ArE2DEiJO (4,137) — **[SEEN]** lip-gloss tubes labelled "Juicy Glaze" among cherry blossom; jUvevGYLD0 and 1ltDuVQr4r (low-poly cherry blossom, 2,200 each, not viewed); 3zLxYsUREY (53 s year-recap voiceover, 150).

## Examples

Viewed: 15 videos and 16 images. Everything not listed here was judged from metadata only or not at all.

| # | Creation | Type · model · settings · date · credits | Prompt excerpt | What was seen | Verdict | Reusable rule |
|---|---|---|---|---|---|---|
| 1 | LwmFHKxswO | Image · NB 2.1 · 1K 3:4 · 30 Nov · 0 | "Extreme close-up at golden hour in the flat from @img3: the hands of…" (refs: character sheet, pack photo, flat) | Pack label fully correct and legible (brand, "Made in Korea", product name, strapline, 45 g, leaf band). Tear starting at the notch. Hands plausible. | GOOD | Give the image model the real pack photo as a reference and keep the pack large and flat to camera; the label survives. |
| 2 | gOab51iSXO | Image · NB 2.1 · 1K 3:4 · 30 Nov · 0 | "Product still-life end-card plate on the wooden bedside table of @img…" | Pack upright, label correct, warm window light, clean space for a super. | GOOD | End card = a still plate from the pack photo, not a video generation. |
| 3 | rg8Euq2xtc | Image · NB 2.1 · 1K 3:4 · 30 Nov · 0 (3rd take of KF08) | "Close-up: Meera from @img1, still in Outfit A… [peels mask off film]" with 5 references | Two masks (one in her hands as a single joined sheet, one lying on her lap) and two pouches, one upside down. | WRONG | One shot, one of each prop. Five references with overlapping content (pack photo + prop sheet + two official mask photos) produced duplicates. |
| 4 | Do4AJjPpcl | Image · NB 2.1 · 2K 16:9 · 30 Nov · 0 | "Character reference sheet of one woman, Meera. No text, no labels…" | Clean multi-panel sheet: two outfits, front/back, close-ups, hands, ear. | GOOD (as a sheet) | A text-only sheet is fine for lookdev, but it was discarded when real talent arrived four days later — decide casting first. |
| 5 | SyEXqjMUb8 → yibvIhZPW9 | Image · NB 2.1 · 2K · 9:16 then 16:9 · 4 Dec · 65 each | "Character: @img1 · Product: @img2 · Location: @img3 Vertical film still…" / "…Widescreen 16:9 film still…" | Same beat (sachet tear), two different women, two different rooms, two different wardrobes. Both individually good frames. | IMPROVABLE | Lock format and cast before storyboard frames. 15 vertical frames (975 cr) were superseded within 30 minutes. |
| 6 | xSmM0cVjfW → w4QIoQg7EI | Image · NB 2.1 · 2K 16:9 · 4 Dec · 65 each (take 1 and take 5 of SB09) | "Character: @img2 · Mask: @img3 · Mask on her face (exact look): @img4 · Location…" | Take 1: lying on sofa, no mask visible, earlier woman. Take 5: new woman, mask on face, warm side light, readable pose. | IMPROVABLE → GOOD | Feeding an approved close-up of the mask on her face (the SB08 frame) as an extra reference fixed the wide shot. Build the hard detail once, then reuse it. |
| 7 | SyEBZV8Ub8 / 79Ft2vzJAL | Image · NB 2.1 · 2K · 4 Dec · 65 each | "Product reference sheet of the exact clear two-piece…" / "…of a two-piece face…[white]" | Clear version: two pieces correct flat, but panel 2 shows them hanging as one joined sheet. White version: correct flat, panel 2 is a one-piece full-face mask. | IMPROVABLE | A prop sheet must show the prop only in states that are true. A wrong panel becomes a wrong reference for every later shot. |
| 8 | ov2y5JI829 | Image · NB 2.1 · 2K 16:9 · 4 Dec · 65 (3rd take of SB14) | "Pouch: @img1 · Mask: @img3 · Location: @img2 Widescreen 16:9 film…" | Pack label legible and correct at small size; two-piece mask laid on a cloth; clean negative space. | GOOD | Product-plus-prop still lifes are reliable with two clean references. |
| 9 | 5jBctwrKxe | Video · Seedance 2.5 · 480p 5 s, 3 image refs · 4 Dec · 1,000 | "SC01_SH010… WIDE, dead-centre symmetrical frame within frame / 28mm… one sharp jolt at 00:01.5" (5,379 chars) | Framing and identity hold. She barely moves: phone in lap, eyes close once around 2.8 s. No visible lurch. Traffic and rider stable. | IMPROVABLE | Stable but lifeless. A 5 s clip took one small action from a prompt that scripted four. |
| 10 | tCnHZxUmZJ | Video · same · 7 Dec · 1,000 | v002 adds "feels observed, not staged… she is never frozen… tucks a strand of hair… braces on the seat… two fingertips to her temple" (6,297 chars) | Four gestures in five seconds; hair whip and body throw at 2.2 s read as exaggerated; camera pushes in and reframes; the bus outside changes size and position. | WRONG | Over-correcting "too still" by stacking gestures gives over-acting. Ask for one action per clip. |
| 11 | aF0KTYRfSh | Video · same · 7 Dec · 1,000 | v003: "@Image1 — who/where only… NOT the framing… LOW-ANGLE MEDIUM-WIDE FROM COVER / 35mm… driver's dark shoulder… never dead-centre" (7,161 chars) | Opens with a dark shoulder in the left foreground as asked, then by 3.5 s the shoulder is gone and the frame is the same dead-centre eye-level composition as the reference still. | WRONG | A reference image beats a text camera instruction. To change the angle, change the still; do not write "NOT the framing". |
| 12 | mEYqWz4hJQ | Video · Seedance 2.5 · 480p 4 s · 7 Dec · 800 | v003: "POV close-up through her eyes… mirror off-centre upper right… no grimace, no squint, no wince, no frown… nearly neutral" (5,443 chars) | Shot from outside the vehicle, mirror large and near centre, her whole face fills the mirror, brows knitted and frowning throughout, eyes shut for about a second. | WRONG | Negatives ("no frown") did not suppress the expression, and the POV rewrite did not move the camera. Geometry-dependent shots (reflections) need a correct start frame, or a real plate. |
| 13 | JNqcAXkOq4 | Video · Seedance 2.5 · 480p 4 s, **start frame** · 7 Dec · 800 | "00 REFERENCE: the start frame is the opening composition, her identity, the pouch and the light; match it exactly." (3,271 chars) | Framing, light, wardrobe and face hold for the whole clip. Small head tilt and smile; tear motion is slight. | GOOD (as a draft) | Start-frame mode holds composition and identity where loose references did not. |
| 14 | rgmizagxtc | Video · Seedance 2.5 · **1080p** 4 s, start frame · 7 Dec · 3,160 | same prompt + "the camera never pulls back or recentres" | Tear strip comes away cleanly, hands fine, light and identity stable. Pack text is wrong and unstable: brand reads correctly, but the product name reads roughly "Boell Masin / Calingen Booel Mask" at the start and a different garble at 3 s. | WRONG for delivery | Seedance does not hold small pack copy. Do not pay for 1080p until the label plan is solved (track the real label on in post, or keep the pack small/angled/out of focus). The 480p draft could not show this defect — check label legibility on a full-size frame before upgrading. |
| 15 | KL89fn7kqp | Video · Seedance 2.5 · 480p 4 s, start frame · 7 Dec · 800 | "slowly and gently she peels the clear gel sheet… stays clear and glassy the whole time" | One-piece mask (the real one is two), turns opaque white as it lifts, shrinks to a scrap and is gone by 2.3 s; she then touches her cheek. | WRONG | The start frame itself showed a one-piece mask; the video inherited it. Fix the still before the video. |
| 16 | tCnjjb0mZJ | Video · same, 3rd rewrite · 7 Dec · 800 | "TWO separate clear hydrogel pieces that are NOT connected… peels ONLY the upper piece" | Two pieces visible; upper peels off, lower stays on. The lifted upper piece turns white and stretches into a ribbon around 2.8–3.3 s. | IMPROVABLE | Corrected start frame fixed the piece count. The white-out on lift is a material problem prompts did not fix. |
| 17 | jUvZn0XLD0 | Video · Seedance 2.5 · 480p 4 s, start frame · 7 Dec · 800 | "the single remaining clear lower mask piece… peels the clear lower piece away from her cheek" (1,877 chars — shortest prompt in the set) | Lower piece peels cleanly and stays translucent while held; face and light stable; calm ending. Cleanest peel in the project. | GOOD | Split a two-stage action into two simple shots. The shortest prompt gave the cleanest result. |
| 18 | Do6qWd1pcl | Video · Seedance 2.5 · 480p 8 s, 1 image + **real video reference** · 7 Dec · 1,680 | "@Video1 = performance only: hand placement, the two-handed peel, its direction, order and timing" | Two-handed peel in the right order (upper then lower) matching the reference footage. Lower piece stays clear on the face. Upper piece goes opaque white once lifted (2.5 s). | IMPROVABLE | A real performance clip transfers action order and hand logic far better than text. Material still fails off the face. |
| 19 | 8aGjJJZIrU | Video · same + 2 more image refs · 7 Dec · 1,680 | adds "@Image2 = how the real two-piece mask sits on a face… ignore that woman, the white colour and the room" | Mask is solid white on the face and in the hands from about 1.5 s — worse than take 18. | WRONG | Adding a reference that shows a white mask, with a text note to ignore the white, made the mask white. Never attach a reference containing the thing you do not want. |
| 20 | dtR16raXSL | Video · same, 3rd rewrite · 7 Dec · 1,680 | "thin frosted translucent hydrogel, like soft silicone… never white, never milky" (5,279 chars) | Lower piece now frosted with skin showing through; lifted pieces still read white (1.5 s, 5.5 s). End smile is broader than the other takes. | IMPROVABLE | "Frosted translucent" got closer than "clear and glassy" on the face. Three takes at 1,680 did not solve the lifted state. |
| 21 | 79HMPePJAL | Video upscale · Magnific Creative, creativity 0, to 1920x1072 · 7 Dec · 3,497 | (upscale of 8aGjJJZIrU per lineage) | Sharp, natural skin and knit, hands hold up at full size. The upper piece is a fully opaque white sheet, clearly not a clear hydrogel. | WRONG (spend) | Upscaling does not repair a content defect. The input was the take with the whitest mask, not the later, closer one. |
| 22 | xShZFq2jfW | Upload · real footage, 2160x3840, 6 s | — | A person on a bed peeling a two-piece white mask with both hands, upper then lower. | GOOD (as input) | The shot the model struggled with already existed as real footage. |
| 23 | 9ZkfgmSNYZ | Enhance 4x · Magnific Precision · 4 Dec · 450 | — | Character sheet: close-up + three full-body views, black suit, clean. | GOOD (as a sheet) | Enhanced before the cast was final for the video phase; the sheet was replaced by v3/v4 uploads three days later. |

Face consistency across video shots **[SEEN, low confidence]**: the woman in the sachet-tear clip (rgmizagxtc) and in the peel clips (e.g. 79HMPePJAL) share wardrobe and moles but look like slightly different people (hair colour, face shape). Lighting differs, so this needs a side-by-side check by the team.

## Iteration chains (what exactly changed)

- **SC01_SH010** (5jBctwrKxe → tCnHZxUmZJ → aF0KTYRfSh): same three reference images, same settings, same model; only the text changed. v2 rewrote the performance from "still" to four small gestures and asked for an operator-held camera; v3 rewrote the camera to a low angle with foreground cover and toned the lurch down. 3,000 cr; none of the three matches its own camera paragraph by the end of the clip.
- **SC01_SH020** (xSmDf6BjfW → vQc5Ggja47 → mEYqWz4hJQ): same pattern; v2 softened the reaction, v3 changed the shot to a POV. 2,400 cr. Only v3 viewed.
- **Sachet tear** (cpyfoYA0eP start frame → JNqcAXkOq4 480p → rgmizagxtc 1080p): one extra sentence about the camera not pulling back, then resolution raised. 4,035 cr.
- **Peel, 4 s start-frame** (KL89fn7kqp → mEYLE0ShJQ → tCnjjb0mZJ → jUvZn0XLD0): one piece → "TWO pieces" in text → new start frame showing two pieces + only the upper peels → separate shot for the lower piece. mEYLE0ShJQ not viewed.
- **Peel, 8 s with video reference** (Do6qWd1pcl → 8aGjJJZIrU → dtR16raXSL → upscale 79HMPePJAL): added two image references, then changed the material wording from "clear" to "frosted translucent". Start-frame stills were edited five times in between (u5DOK8CQLD, dtRkCOnXSL, huWgx9yvqL, 1ltRAJmr4r, lJCnDwtgv9). Whole peel effort: 12,262 cr.
- **Mask prop** (P3qLcRU42C → gOabtFzSXO → w4EkCYQ7EI on 30 Nov; SyEBZV8Ub8 clear → 79Ft2vzJAL white → u5MA31KQLD "absorbed" on 4 Dec; re-uploaded as PRP_Mask_Absorbed_Translucent_v001 on 7 Dec): the definition of what the mask looks like changed at least three times while shots depending on it were being generated.
- **16:9 storyboard frames G4_SB01–14**: 41 generations for 14 shots. Non-mask shots SB01–07: 1–3 each. Mask shots SB08–SB13: 3–5 each (24 of the 41).

## Patterns

Worked
- Real pack photo as image reference → correct label in stills (examples 1, 2, 8).
- Start-frame mode for video → composition and identity hold (13) where three loose references did not (9–12).
- Real performance footage as a video reference → correct action order and two-handed logic (18).
- Reusing an approved detail frame as a reference for the wider shot (6).
- Splitting a compound action into single-action shots; shorter prompt (17).
- Drafting video at 480p (800–1,000 cr) before any higher resolution.
- Shot naming in Phase B/C boards (SC/SH codes, v002/v003, draft480) makes the history readable.

Failed
- Small pack text in video (14).
- Clear/translucent material once it leaves the face (15, 16, 18–21).
- Text camera direction against a reference image that shows a different camera (11, 12).
- Negative lists against a pose/expression the model wants (12), and "ignore X in this reference" (19).
- Reflections with correct geometry (12).

## Is the workflow itself sound?

**1. Look and cast were not locked before shot production — the largest waste.**
Evidence: three complete lookdev passes with three different women (Do4AJjPpcl sheet + 14 keyframes; talent sheets + 15 vertical frames; NewModel sheets + 41 widescreen frames). The 9:16 frames were generated at 10:13–10:17 and replaced by 16:9 frames at 10:43; the character was replaced again at 10:58 and 13 frames redone at 11:06. Roughly 106 image generations fed boards that were then superseded.
Better: one page signed off before any shot frame — aspect ratio, cast, wardrobe, prop definition. Then storyboard frames once.
Confidence: high on the counts; the reason for each change (client decision vs internal) is not visible.

**2. High resolution was bought before the look was locked.**
Evidence: 19 images at 4K (2,755 cr) on 4 Dec for talent and locations, in 4:5 and 9:16, hours before the format became 16:9; two 4x enhances (900 cr) on sheets later replaced by v3/v4 uploads; 1080p video (rgmizagxtc, 3,160 cr) on a shot whose label is unreadable; a 3,497 cr upscale of a take with a white mask.
Better: 1K–2K stills and 480p video until a named person approves the take; resolution and upscale are the last step, applied only to approved takes.
Confidence: high.

**3. The prop was not defined before it was used.**
Evidence: the mask went clear → white → "absorbed translucent" during 4 Dec while 24 mask-shot frames were being generated; the prop sheets themselves show a joined or one-piece mask in one panel (SyEBZV8Ub8, 79Ft2vzJAL); the first peel start frame showed a one-piece mask (KL89fn7kqp).
Better: one prop sheet built only from the official photos (worn + flat), checked panel by panel against the real product, in each state the film needs (fresh on face, lifted in hand), before any shot.
Confidence: high.

**4. Prompt rewriting was used where the input needed to change.**
Evidence: SC01 — six generations, 5,400 cr, identical references and settings, prompts growing from 5,379 to 7,161 characters; the v3 camera paragraph is not what the clip shows (aF0KTYRfSh, mEYqWz4hJQ). The peel — "never white" appears in every prompt and every lifted piece is white.
Better: when a take ignores an instruction twice, stop editing words and change an input: a new start frame at the wanted angle, a different reference, a shorter single-action shot, or a different tool. Keep video prompts to what moves; let the start frame carry look, wardrobe and place.
Confidence: high that the long prompts did not get what they asked for; the project gives no direct A/B of a short prompt on SC01, so "shorter would have worked" is supported only by the peel example (jUvZn0XLD0).

**5. Generation where real footage or post would be safer.**
Evidence: the two-handed peel exists as real footage (xShZFq2jfW) and took 12,262 cr of generation without a usable take; the pack label is a compositing problem, not a generation problem (14).
Better: shoot the product-critical hands-and-mask action for real (or use the real clip with a face/background treatment), and track the real label onto generated pack shots. Generate the things that are hard to shoot — monsoon traffic, the flat, the light.
Confidence: medium. It is clear generation failed here; whether a shoot was available to the team is not visible.

**6. One model for every video shot.**
Evidence: all 15 Quench video generations are Seedance 2.5. No second model was tried on the two known failure types (label text, translucent material).
Better: after two failed takes of the same kind, run one cheap draft on a different video model before more rewrites.
Confidence: medium — there is no evidence in this project that another model would do better; it is simply untested.

**7. Attempts per accepted shot cannot be measured, because nothing is marked accepted.**
Evidence: no likes, tags, review status or comments on any of the 215 items. Counts available: 15 Quench video generations across 4 of 14 shots (3, 3, 2, 7); 41 widescreen stills for 14 shots. 21,097 cr of Quench video + upscale with no take flagged as final.
Better: mark the chosen take (approved status or a like) and reject the rest at the time, so cost-per-accepted-shot is real.
Confidence: high that the marks are missing; whether takes were approved elsewhere (chat, edit timeline) is unknown.

**8. Project hygiene.**
Evidence: 9,687 cr of unrelated work filed here (lip-gloss orbit + upscale, cherry-blossom videos, a year-recap voiceover); Space names do not match their content ("4:5" holds 3:4 nodes, "9:16" holds the 16:9 boards); character and location sheets were assembled outside Magnific and re-uploaded, so versions v3/v4 have no lineage; two files uploaded twice (PRP_Mask_Absorbed_Translucent_v001, Her_CharacterSheet_Home_v4_NewModel_4x); 7 Dec video takes carry auto-names from the prompt instead of shot codes; a 5 s test with the prompt "Create a video" was upscaled for 4,137 cr.
Better: one project per job, shot-code names on every take, sheets built in the project so lineage survives.
Confidence: high.

**Too thin to judge**
- Audio: 11 SFX and the music bed were not listened to.
- Whether the Phase A multi-shot plan (Blender playblast as video reference, 3–5 cuts per generation) would have worked — it was never run.
- Whether 22 Phase A images really cost 0 or were refunded/covered by a plan allowance.
- Final quality of any delivered film — none is in the project.

## Open questions for the team

1. Was a film delivered? If so, which takes went in, and where was it cut?
2. What triggered the 9:16 → 16:9 switch and the two cast changes on 4 Dec — client feedback or an internal call?
3. Why was 8aGjJJZIrU chosen for the upscale rather than the later dtR16raXSL?
4. How was the pack label handled in the end — replaced in post, or accepted as generated?
5. Was a real shoot of the peel an option? The A-0107 clip suggests footage existed.
6. Were the Phase A multi-shot nodes abandoned on purpose, or just never signed off?
7. Is the "absorbed translucent" mask the client-approved look of the product, or a workaround for the white-out?
8. Do the lip-gloss and cherry-blossom items belong to another project (Slowmaxx Launch or a different client)?
9. Who approves a take, and where is that recorded?
