# Dream Cover - Video Ad - 2 : review notes

Project reference: f431bb72-c026-471e-9381-b7d9f06f9dc6 (Magnific). Reviewed read-only on 2026-12-12. Nothing was generated, edited, tagged or moved; no credits spent.

How to read this: "SEEN" = observed by looking at the output. "INFERRED" = deduced from prompts, timestamps or metadata, not confirmed by the team. All images were viewed at 512 px preview (four at 1024 px), not at full resolution, so fine edge quality and micro-texture are NOT verified.

## Summary

1. Despite the name, the project contains NO video and NO Spaces board: 18 still images only (5 uploads, 13 generated/edited), made 2026-12-09 06:29 to 2026-12-10 05:12 UTC. Total charged: 1,221 credits.
2. What was actually done is layer preparation: a flattened static ad (SUGAR Dream Cover SPF15 compact, 9:16 and 1:1) was taken apart into a clean background plate, isolated product elements and a powder-burst FX element, presumably for animation elsewhere (INFERRED; the animation step is not in this project).
3. Two methods were tried. Day 1: edit the whole poster ("remove everything, keep the background"). Day 2: crop each element, then ask Nano Banana Pro to isolate that one element on a flat contrasting background. The day-2 method worked for 3 of 4 elements.
4. The clearest failure is the hero compact (JNbpbvBOq4, 1lmAmDmr4r): asked to remove five things, the model removed one, in both seeds. No retry exists in the project.
5. Nothing is tagged, liked, commented or status-marked, and names are auto-generated or duplicated, so the project itself does not say which outputs were accepted.

## Workflow as actually run

Source (uploads): flattened JPG ads, 1080x1920 (KL85wTDkqp) and 1080x1080 (gOEl68vSXO).

Day 1 (2026-12-09), whole-poster edits:
- Background plate: Ideogram 4.5 with the poster as reference, prompt "Remove the woman, both black compact powder cases, the white sponge ... Keep only the empty white and light-grey faceted geometric background". 9:16 at 06:30 (s7fLN5ol8e), 1:1 at 09:27 (w4HO1Vb7EI).
- Powder burst FX element on black, Nano Banana Pro text-to-image, 2 seeds, 768x1376 (s7fLi1gl8e, fHTajt7CDY).
- Retouch (Nano Banana Pro precise, masked replace) on the 1:1 poster to erase the "Comes with a Sponge" callout from the swatch (Xm280xJBfo).

Day 2 (2026-12-10, everything between 05:12:08 and 05:12:45):
- Three crops of the poster uploaded: hero compact 1600x1600 (UPFVFWowny), tray compact 1391x1600 (lJEcEzkgv9), sponge+swatch 1414x1600 (8azlzjrIrU).
- Remove Background on both full posters (CqMyMJ6EEy, p8313kjehw).
- Nano Banana Pro edits, one crop as reference each, "keep only X ... plain flat uniform [grey/white] background": hero compact x2 seeds (JNbpbvBOq4, 1lmAmDmr4r), tray compact (w4HMHad7EI), swatch (rghGhozxtc), sponge (iGLtL113uK).
- Powder burst v2, 2048x2048, reworded prompt (4R1B15s9Aa).

Lineage facts (from creations_lineage): KL85wTDkqp has no recorded children in the lineage graph; Xm280xJBfo has parent gOEl68vSXO. References listed in metadata give the other parent links above. Uploads and the retouch carry `platform: mcp` / `source: mcp` in metadata, i.e. these were driven through an AI connector rather than the web UI (checked on 3 assets only).

Not in the project: any video generation, upscale, a cut-out of the woman on her own, logo/text layers, and any cut-out (alpha) versions of the isolated elements.

## Inventory

| Type | Count | Model / tool | Credits each | Credits total |
|---|---|---|---|---|
| Upload | 5 | - | 0 | 0 |
| Image edit, whole poster -> background plate | 2 | Ideogram 4.5 | 270 | 540 |
| Text-to-image FX (powder burst) | 3 | Google Nano Banana Pro (slug imagen-nano-banana-2) | 75 | 225 |
| Image edit, crop -> isolated element | 5 | Google Nano Banana Pro | 75 | 375 |
| Retouch (masked replace) | 1 | Retouch precise, Nano Banana Pro, 1k | 75 | 75 |
| Remove Background | 2 | remove-background | 3 | 6 |
| Video | 0 | - | - | - |
| Spaces boards | 0 | - | - | - |
| **Total** | **18** | | | **1,221** |

Date range: 2026-12-09 06:29:28 to 2026-12-10 05:12:45 UTC. Comments 0, likes 0, tags 0 on every item.

## Examples

All credits from creations_cost. Dates UTC.

| # | Creation id | Type | Model + settings | Date | Prompt excerpt | What was SEEN | Verdict | Reusable rule |
|---|---|---|---|---|---|---|---|---|
| 1 | w4HO1Vb7EI | Background plate from 1:1 poster | Ideogram 4.5, 1080x1080, ref gOEl68vSXO, 270 cr | 12-09 09:27 | "Remove the woman, both black compact powder cases, the white sponge ... Keep only the empty white and light-grey faceted geometric background ... Same framing." | Clean empty faceted white/grey background, crisp facet lines, no ghost of woman/product/text at 512 px. | GOOD | For a background plate, name every object to remove and name what stays; say "same framing". |
| 2 | s7fLN5ol8e | Background plate from 9:16 poster | Ideogram 4.5, 1080x1920, ref KL85wTDkqp, 270 cr | 12-09 06:30 | Same prompt as #1 | All objects and text gone. Facets survive only at corners and edges; the centre is washed to near-flat white with faint soft mottling. Flatter than the source background. | IMPROVABLE | Check the plate against the source before use: where large objects were removed the model tends to fill with blur, not structure. |
| 3 | w4HMHad7EI | Isolated tray compact | Nano Banana Pro, 1856x2304 (4:5, 2k), ref lJEcEzkgv9, 75 cr | 12-10 05:12 | "Remove the beige powder swatch on the left, the other compact, all text and the dashed line. Keep only the open black compact with the lifted powder tray ... Plain flat uniform light grey background, no shadow." | Swatch, text, dashed line, second compact all gone. Single compact on flat grey, straight edges, mirror + lifted tray + white sponge compartment intact, embossed powder visible. Checked at 1024 px. Reflection detail not compared pixel-for-pixel with source. | GOOD | One element per crop, fully visible in the crop, flat contrasting background = clean isolation in one shot. |
| 4 | rghGhozxtc | Isolated powder swatch | Nano Banana Pro, 1856x2304 (4:5, 2k), ref 8azlzjrIrU, 75 cr | 12-10 05:12 | "Keep only the beige powder swatch smear ... Complete the part that was hidden: the smear continues diagonally up to the right as one solid band and finishes in a natural, crumbly, tapered powder end ... No holes." | Solid diagonal swatch on white, grainy texture, crumbly tapered end inside frame, no hole where the sponge was. | GOOD | When an element is partly hidden, describe exactly how the hidden part should be completed and where it ends. |
| 5 | iGLtL113uK | Isolated sponge | Nano Banana Pro, 1024x1024 (1k), ref 8azlzjrIrU, 75 cr | 12-10 05:12 | "Keep only the round white makeup sponge, centred and large ... Clean smooth unbroken outline all the way round. Plain flat uniform mid grey background, no shadow." | Clean white disc, complete outline, flat mid-grey background. Surface is very smooth, little visible foam texture at 512 px. | GOOD | Put a white object on mid grey (not white) so it can be keyed cleanly. |
| 6 | JNbpbvBOq4 | Isolated hero compact, seed 1 | Nano Banana Pro, 2048x2048 (2k), ref UPFVFWowny, 75 cr | 12-10 05:12 | "Remove the round white sponge, the beige powder swatch, the woman's hair, the second compact and all text. Keep only the one large open black compact, in exactly the same position ... complete the left side of the square black tray ..." | Only the second compact was removed. Still present: white sponge (now a large white shape behind/under the compact), hair bottom right, dashed line and cut-off text at bottom, a strip of swatch. Background is a grey-to-white gradient, not flat. Compact itself: tray corner and full round pan were completed and the S emboss is kept, but new slot/notch shapes appear on the tray edges that are not in the source. Checked at 1024 px. | WRONG | If the first output ignores most of a multi-removal instruction, do not reroll the same prompt; split the job (mask-erase the clutter first, then isolate). |
| 7 | 1lmAmDmr4r | Isolated hero compact, seed 2 | Same as #6, 75 cr | 12-10 05:12 | Same prompt as #6 | Same failure as #6, with more of the swatch still visible bottom left. Sponge, hair, dashed line, text all remain. | WRONG | Two seeds failing the same way means the prompt/method is the problem, not the seed. |
| 8 | 4R1B15s9Aa | Powder burst v2 | Nano Banana Pro, 2048x2048 (2k), text only, 75 cr | 12-10 05:12 | "A burst of fine peach-beige face powder exploding outward from the centre, the whole cloud fully inside the frame with a wide empty margin on every side ... Plain pure black background." | Cloud is centred with margin all round (the fix worked), but the model drew a literal black bevelled picture frame around the image. Colour is pinker/peach than v1. | IMPROVABLE | Avoid the word "frame" when you mean image edges; say "nothing touches the edges of the image". Crop the border before use. |
| 9 | fHTajt7CDY | Powder burst v1, seed 2 | Nano Banana Pro, 768x1376, text only, 75 cr | 12-09 06:32 | "A burst of fine loose beige face powder (warm sand-beige ... about #DDA77F) exploding outward from the centre ... isolated on a plain solid pure black background" | Cloud is off-centre and runs off the right edge and bottom-right corner; would show a hard cut edge when scaled or moved in a comp. Large crumbs rather than fine powder. | WRONG | FX elements on black must sit fully inside the image; state the margin explicitly. |
| 10 | s7fLi1gl8e | Powder burst v1, seed 1 | Same as #9, 75 cr | 12-09 06:32 | Same prompt as #9 | Centred star-shaped burst, fine particles, pure black background; cloud tips come close to left/right edges. | GOOD (usable, tight margins) | Generate FX elements in 2+ seeds and pick; they vary a lot in composition. |
| 11 | Xm280xJBfo | Retouch: erase callout from 1:1 poster | Retouch precise (Nano Banana Pro), 1080x1080, 1k, masked replace, parent gOEl68vSXO, 75 cr | 12-09 09:29 | "continuous beige loose powder swatch smear texture, no text, no lines" | "Comes with a Sponge" label and dotted line are gone, swatch texture continuous, rest of the poster unchanged. | GOOD (result) / see workflow note | Masked retouch with a short "what should be here" prompt is the right tool for removing one small thing. |
| 12 | p8313kjehw | Remove Background on 1:1 poster | remove-background, 1080x1080, 3 cr | 12-10 05:12 | (no prompt) | One cut-out containing woman + both compacts + sponge + swatch together. Logo and headline removed, but the "Comes with a Sponge" label is still there, so the tool was run on the original upload, not on the retouched #11. | IMPROVABLE | Remove Background gives one foreground blob, not layers; and feed it the cleaned version, not the original. |
| 13 | CqMyMJ6EEy | Remove Background on 9:16 poster | remove-background, 1080x1920, 3 cr | 12-10 05:12 | (no prompt) | Same single blob: woman, compacts, sponge, swatch. All text gone. Swatch is cut by the image edge as in the source. | IMPROVABLE | Useful as a quick woman+product matte, not as a layer separation. |

Viewed but not listed as examples: the five uploads (KL85wTDkqp, gOEl68vSXO, UPFVFWowny, lJEcEzkgv9, 8azlzjrIrU). All 18 items in the project were looked at.

## Iteration chains

- Powder burst: v1 (12-09, 2 seeds, 768x1376) -> v2 (12-10, 1 seed, 2048x2048). Changed: colour wording "warm sand-beige ... #DDA77F" -> "peach-beige"; added "whole cloud fully inside the frame with a wide empty margin on every side ... thinning out to nothing well before the edges"; dropped "studio high-speed photography, crisp particle detail"; resolution and aspect raised. SEEN result: margin fixed, picture-frame artifact introduced, colour shifted pinker. Three variables changed at once, so the cause of each difference cannot be isolated.
- Element extraction method: day 1 whole-poster edit (Ideogram) -> day 2 crop-per-element edit (Nano Banana Pro). This is a change of method, not of prompt wording.
- Hero compact: 2 seeds of one prompt, identical settings. No prompt change between them.
- Background plate: same prompt, 9:16 then 1:1. Not an iteration, a second format.
- No other shot was regenerated.

## Patterns

Wins
- Crop -> single element -> flat contrasting background works first time when the element is whole or nearly whole in the crop (#3, #4, #5).
- Prompts that say how to finish hidden parts ("finishes in a tapered end", "no holes") got exactly that (#4).
- Background colour chosen per element for keying: grey for the black compact, white for the swatch, mid grey for the white sponge, black for the powder.
- Short masked retouch for a small removal worked cleanly (#11).

Recurring problems
- Long multi-removal prompts on a crowded crop are partly ignored (#6, #7): five removals requested, one delivered.
- "Exactly the same position/angle" is not honoured when the model has to invent occluded geometry; it also invents hardware detail (notches on the tray in #6/#7).
- Composition words are taken literally ("inside the frame" -> a drawn frame, #8).
- Large removed areas are filled with blur rather than pattern (#2).
- Outputs that miss the brief stay in the project unmarked next to the good ones.

## Is the workflow itself sound?

Each point: evidence, what a better method would be, and how solid the evidence is.

1. Rebuilding layers from a flattened JPG with generative edits.
   Evidence: every generated asset here exists only to undo the flattening of KL85wTDkqp / gOEl68vSXO (13 generations, 1,221 credits). The hero product, the most important layer, is the one that failed (#6, #7), and where it "succeeded" the model invented parts of the product.
   Better: ask for the layered source (PSD/AI) or the original pack shots first. For a real product, an invented tray edge or changed emboss is a brand-accuracy risk that no prompt removes.
   Evidence strength: strong that this is what happened; UNKNOWN whether the layered file was requested and unavailable.

2. Everything on day 2 was fired at once, with no look between steps.
   Evidence: 3 uploads, 2 remove-backgrounds and 6 generations all carry timestamps 05:12:08 to 05:12:45 on 12-10 (37 seconds). The two hero-compact seeds were launched together and failed identically (150 credits). No corrective attempt follows.
   Better: run one element, look, then run the rest; for the risky element run 1 seed at 1k first.
   Evidence strength: strong for the timing; whether a retry happened outside this project is unknown.

3. Attempts per accepted output cannot be measured.
   Evidence: 0 tags, 0 likes, 0 comments, no review status on all 18 items. By my viewing, 5 of 13 generated outputs clearly meet their prompt (#1, #3, #4, #5, #11), 3 are usable with caveats (#2, #8, #10), 2 are plain Remove Background blobs (#12, #13), 3 miss it (#6, #7, #9).
   Credits on outputs that visibly miss the brief: 225 (#6, #7, #9). If #11 was indeed unused (see point 5) and #8 needs redoing, up to 375 of 1,221 (about 31%). This is my reading of the images, not the team's accept/reject decision.
   Better: mark accepted/rejected in the tool (status or like) at the time.

4. Model choice for the background plate.
   Evidence: Ideogram 4.5 cost 270 credits per plate, 540 total, 44% of project spend, for two images. The same kind of edit on Nano Banana Pro cost 75 here. The 9:16 result (#2) lost most of the facet structure.
   Better: test the cheaper edit model on the plate first, or build the plate from a stock/vector faceted background.
   Evidence strength: thin. Nano Banana Pro was never tried on this task in the project, so there is no like-for-like comparison of quality.

5. A paid retouch that the next step did not use.
   Evidence: Xm280xJBfo removed the "Comes with a Sponge" label (75 cr). The next day's Remove Background on the 1:1 (p8313kjehw) still shows that label, so it was run on the original gOEl68vSXO. The 9:16 poster never got the equivalent retouch.
   Better: decide the method before spending; once crops-per-element was chosen the retouch was unnecessary.
   Evidence strength: medium. It was SEEN that p8313kjehw contains the label; that the retouch was abandoned is INFERRED.

6. Resolution: 2k outputs from small crops.
   Evidence: the crops are uploaded at about 1400-1600 px but come from 1080 px posters in which the hero compact spans very roughly half the width (my estimate from the image, not measured). Hero compact and swatch/tray were generated at 2k; the sponge at 1k. The failed hero pair cost the same 75 each at 2k.
   Better: prove the isolation at 1k, then regenerate or upscale only the accepted one. Note that detail above the source resolution is invented by the model.
   Evidence strength: medium; the crop upscale method is not recorded, and 1k vs 2k cost the same 75 credits in this data, so the saving would be time, not credits.

7. Over-long prompt fighting the model.
   Evidence: the hero prompt (#6/#7) is about 100 words with five removals, a geometry completion and seven "stays identical" items; it failed. The prompts that worked (#3, #4, #5) are 50-70 words about one element in a less crowded crop.
   Better: reduce what the model must remove: crop tighter, or mask-erase sponge/hair/text first (the retouch tool already worked for this in #11), then isolate.
   Evidence strength: medium. One failing case, and the crop is also the most occluded one, so length and occlusion are confounded.

8. Naming and versioning.
   Evidence: four different assets are all called "Dream-Cover-Compact-1080x1080" (upload gOEl68vSXO, background plate w4HO1Vb7EI, retouch Xm280xJBfo, cut-out p8313kjehw); three are called "Dream-Cover-Compact-1080x1920". The sponge is named "Remove the powder swatch" (iGLtL113uK) and the hero compact "Remove the round white sponge", i.e. named after what is NOT in the image. No folders, no version numbers.
   Better: rename on creation: element_format_version (e.g. DC_bgplate_9x16_v1, DC_sponge_v1).
   Evidence strength: strong.

9. Project scope does not match its name.
   Evidence: "Video Ad - 2" holds 0 videos and 0 Spaces. The animation, the woman layer and the text/logo layers are not here.
   Evidence strength: strong that they are absent; whether video was made in another tool or project is unknown, so the video stage (text/image-to-video vs real footage, flicker, hands, label warping) cannot be judged at all from this project.

10. Missing references.
    Evidence: the two-seed powder v1 and the v2 are text-only; colour was given as a hex code in v1 and as words in v2, and the two versions do not match in hue (SEEN). No crop of the actual swatch was passed as colour reference.
    Better: attach the isolated swatch (rghGhozxtc) as the colour reference for the FX element.
    Evidence strength: medium (colour judged by eye at preview size).

## Open questions for the team

1. Where was the video made, and with what (motion-graphics comp of these layers, or an AI video model)? None of it is in this project.
2. Which outputs were actually used? In particular: was either hero compact (JNbpbvBOq4 / 1lmAmDmr4r) used, fixed by hand, or replaced?
3. Was the layered PSD or the original pack shots requested before rebuilding layers with AI?
4. Why Ideogram 4.5 for the background plates rather than the 75-credit edit model? Was the cheaper one tried elsewhere?
5. Was the retouch Xm280xJBfo used for anything?
6. How were the isolated elements cut out (no alpha versions exist here), and how was the woman separated?
7. Is the invented detail on the product (tray notches, regenerated emboss/reflection) acceptable to the brand, or must product pixels come from the original only?
8. Was the day-2 batch run by an automated agent in one go? If so, who reviewed the results and when?
