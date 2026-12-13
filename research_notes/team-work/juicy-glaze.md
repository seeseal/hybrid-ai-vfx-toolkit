# Juicy Glaze - review of real Magnific work

Project reference `5e0a13bd-a0d7-4007-8f4c-abf18bad42e7`. Reviewed read-only on 2026-12-12. Nothing was generated, edited, tagged or moved; no credits spent.

How to read this: "SAW" = I opened the image and looked. "INFERRED" = deduced from prompt wording or metadata only. Views were 512 px ("low") or 640-800 px ("medium") previews, so the three-line fine print on the tube ("02 / JAMUN / RUSH", about 10 px tall) could NOT be verified in any hero image. The large "Juicy Glaze" script and the "POP" logo could.

## Summary

1. 48 assets, all still images, all made in one sitting (2026-12-09, 09:30 to 11:06 UTC): 8 uploads, 36 Nano Banana 3 text-to-image, 1 precise retouch, 3 change-camera. No video, no audio. 2,820 credits charged in total.
2. The work moved through six phases: generic concepts with no character, reference sheets, on-character concepts, a yellow/low-angle exploration, four chained edits, and a rebuild inside the Space. Each phase restarted the scene instead of narrowing it.
3. What clearly worked: reference sheets (character, product, bag) held face, bag and tube identity well across about 25 images; single-purpose edits (hair only, tube-size retouch) did exactly what was asked.
4. What clearly did not work: describing size in centimetres and ratios (the tube never became the "16 cm by 2 cm" slim tube), describing camera angle in words (low angle / worm's-eye mostly came back eye-level), and limb-by-limb pose choreography (the tube kept hanging off the end of the bag instead of over its front).
5. There is no record of which image was accepted: 0 likes, 0 comments, no review status, auto-generated names. The "final" is my inference from what was reused downstream.

## Inventory

| Type / tool | Count | Model | Settings seen | Credits each | Credits total |
|---|---|---|---|---|---|
| Upload (product cutout, bag mock-up, 3 bag photos, retouched character sheet, real-hands scale photo, product sheet) | 8 | none | 2000 to 2720 px | 0 | 0 |
| text-to-image | 36 | Google Nano Banana 3 (`imagen-nano-banana-3`) | all "2k"; 1817x2272 (4:5) heroes, 2720x1530 sheets, 1752x2336 headshots; 0 to 5 image references | 65 | 2,340 |
| retouch | 1 | `retouch-precise-nano-banana-pro` | 2k, 1817x2272 | 75 | 75 |
| change-camera | 3 | `change-camera` (variant "sunburst") | 2k, output 1536x2048 (3:4, smaller than the 4:5 source) | 135 | 405 |
| Total | 48 | | | | 2,820 |

Date range: 2026-12-09T09:30:13Z to 2026-12-09T11:05:52Z (about 96 minutes). Videos: none. Space: one ("Juicy Glaze", already written up).

Spend by phase (my grouping, from timestamps and reference links):

| Phase | Time (UTC) | Paid items | Credits | Reused downstream? |
|---|---|---|---|---|
| A. Generic concepts, no character lock (4 prompts x 2 seeds) | 09:31 | 8 | 520 | None reused |
| B. Reference sheets (2 headshots, full body, 2 three-panel sheets, product sheet, bag sheet) | 09:33 to 09:35 | 7 | 455 | Yes, heavily |
| C. On-character concepts (3 prompts x 2 seeds) | 09:45 | 6 | 390 | 1 of 6 (u5pqJpJQLD) |
| D. Yellow backdrop / low-angle exploration | 09:50 to 10:03 | 7 | 455 | 1 of 7 (KLIxaDLkqp) |
| E. Edits: 2 multi-change edits, 1 retouch, 1 hair edit, 1 change-camera | 10:13 to 10:19 | 5 | 405 | Chain Td9e > 6Aj2 > MB6X > DoiB |
| F. Space rebuild: 5 heroes + 2 change-camera | 10:27 to 11:05 | 7 | 595 | w4H4 > ksts0 / eIRI7 |

## Examples

Verdict key: GOOD = output matches the ask and is usable as a teaching example; WRONG = output contradicts the ask or reality; IMPROVABLE = usable idea, avoidable flaw.

| # | Creation id | Type | Model + settings | Date (UTC, 2026-12-09) | Prompt excerpt | What I SAW | Verdict | Reusable rule | Credits |
|---|---|---|---|---|---|---|---|---|---|
| 1 | eIRBTKSdqL | t2i | NB3, 2k 4:5, 4 refs (cutout, mock-up, 2 bag photos) | 09:31 | "A young Indian woman in her early twenties with long dark wavy hair... wears the exact orange pebbled-leather fanny pack... Clipped to the bag's silver zipper pull is the exact SUGAR POP Juicy Glaze..." | Clean ad photo; bag and tube recognisable; tube held near the bag, "Juicy Glaze" readable. Woman is a generic face with no reference. | IMPROVABLE | Do not explore hero concepts before the character exists; every one of these faces is throwaway. | 65 |
| 2 | hucfoJ7vqL | t2i | same | 09:31 | "Candid street-style fashion photograph... walks toward the camera mid-stride on a sunny city street" | Different woman from #1. Tube tiny at this framing; label unreadable; bag strap attaches via a clip that the bag sheet does not show. | IMPROVABLE | A full/three-quarter figure makes a 12-16 cm product unreadable; decide the product's minimum size in frame first. | 65 |
| 3 | iGLZPFR3uK | t2i | same | 09:31 | "Close-up product-in-use advertising photograph... Tight crop" | Best product read of the whole project: tube large, "SUGAR POP / Juicy Glaze" crisp, charm correct, one hand, 5 fingers, bag tag on ball chain. Tube is thick (about 1:4.5), matching the cutout, not the real-hands photo. | GOOD (for label) | For label legibility, crop tight; the label holds when the tube is more than about a quarter of frame height. | 65 |
| 4 | 8azme3vIrU | t2i | same | 09:31 | "Authentic Gen-Z mirror selfie..." | Third different woman. Tube reads "Juicy Glaze" un-mirrored inside a mirror reflection (physically it should be reversed). | WRONG (physics) | Mirror-selfie + readable label is a contradiction; either accept reversed text or drop the mirror. | 65 |
| 5 | kstjjzz16B | t2i (3-panel character sheet) | NB3, 2k 16:9, refs: full-body + headshot | 09:35 | "A three-panel character reference sheet composed as one horizontal frame..." (1,055-word prompt) | Front and back full-body plus close-up; outfit, bob, glasses consistent. The face in the small front full-body panel is smeared/blurred. | IMPROVABLE | Small faces in multi-panel sheets smear; give the face its own large panel and do not let a small face panel exist. | 65 |
| 6 | 3zsAB7AREY | upload ("Character sheet - retouched") | 2000x1125 | 09:45 | n/a | Same sheet with the head removed from the front full-body panel, so the only face is the clean close-up. Used as img1 in 19 later images. | GOOD | Remove (do not keep) a degraded face from a reference; one clean face beats two conflicting ones. | 0 |
| 7 | N2x39uM6D9 / 4R13o0X9Aa | t2i product sheet, then re-uploaded copy | NB3, 2k 16:9, ref: cutout | 09:33 / 10:25 | "Product reference sheet, photoreal, one horizontal frame divided into four equal panels" | Four panels: front, side, charm alone, in-hand. "SUGAR POP", "Juicy Glaze", "02 JAMUN RUSH" all spelled correctly at 1024 px. Tube is thick like the cutout; in the hand panel it is about hand-length. The two ids look identical. | GOOD (text) / IMPROVABLE (shape) | A product sheet reproduces label text well, but it also bakes in the cutout's proportions; check it against a real photo before using it as "truth". | 65 / 0 |
| 8 | UPFO8downy | upload ("Product scale reference - real hands") | 2000x1371 | 09:53 | n/a | Real hands holding three real tubes: tubes are long and slim, clearly slimmer than the cutout and the generated product sheet. Low-quality, soft photo with two other shades in it. | IMPROVABLE | The references disagree with each other about tube shape; the model followed the sharp cutout/sheet, not the soft real photo. Shoot one clean real photo of the single hero tube in a hand. | 0 |
| 9 | s7CSLttl8e | t2i bag sheet | NB3, 2k 16:9, refs: 3 bag photos | 09:33 | "Prop reference sheet... four equal panels" | Four views of the orange bag incl. one with a hand for scale; round orange tag on a chain visible in every panel. | GOOD | A prop sheet with a hand in one panel is a cheap, effective scale anchor. | 65 |
| 10 | u5pqJpJQLD | t2i | NB3, 2k 4:5, 5 refs | 09:45 | "The woman from the character sheet, waist-up, leans slightly toward the camera... Real-world scale, kept exact: she is about 165 cm tall; ...tube is about 12 cm long and 2.5 cm wide" | Face matches sheet (bob, fringe, glasses, beauty mark, dome earrings). Bag crossbody correct. Tube pinched in right hand, about hand length but thick. Top-fifth headline space present. | GOOD | Sheet references lock identity; this is the first image where character, bag and product all hold together. | 65 |
| 11 | 9Zr3d3INYZ | t2i | same refs | 09:46 | "full body head to toe... her other hand lifts the tube slightly so its label faces the camera" | Full body correct, but the tube is in her hand while the charm (ring, bow, pom-pom) hangs separately from the bag: product split in two. Tube a few pixels wide, label unreadable. | WRONG | "Lift the tube" + "stays clipped" at full-body scale breaks the product apart; keep the product static when it is small. | 65 |
| 12 | 4R1ie309Aa | t2i (second seed of #11) | same | 09:46 | same prompt | Tube and charm held up in the air beside her shoulder, not attached to the bag at all; bag worn as belt bag with only its own tag. | WRONG | Same prompt, second seed, different failure: the instruction itself is unstable, not the seed. | 65 |
| 13 | vQ0Eyiia47 | t2i | NB3, 2k 4:5, 5 refs | 09:50 | "Low camera angle looking up at her from chest height, 35 mm lens, close, the frame tilted slightly... yellow studio backdrop" | Eye-level, straight-on, no tilt. Outfit, pose (hands framing face), yellow backdrop, bag and tube all as asked. Tube thick. | IMPROVABLE | Camera angle given in words was ignored while wardrobe and backdrop were obeyed. | 65 |
| 14 | EbDH2aquuO | t2i | same + real-hands photo swapped in for product sheet | 09:53 | "Dramatic low camera angle: the camera is below her chest, looking steeply up, 24 mm lens... tube is long and slim, about 16 cm long and only about 2 cm wide, roughly eight times longer than it is wide" | Still eye-level and straight. Tube still roughly 1:5, not 1:8. Hands over the eyes rather than framing them. | WRONG (vs prompt) | Stronger adjectives ("dramatic", "steeply") and numbers (cm, ratios) did not move the result. Stop escalating words; change the method. | 65 |
| 15 | lJEwq0Xgv9 | t2i | same refs | 10:03 | "Worm's-eye view: the camera is low at her waist, pointing steeply up at her, so we see under her chin, 24 mm lens" | Eye-level again; no under-chin view. Hair slicked back as asked; bag, tube good; strong image in its own right. | IMPROVABLE | Third prompt asking for a low angle, third eye-level result (see #13, #14). | 65 |
| 16 | UPFOKW4wny | t2i | same refs | 10:03 | "Worm's-eye view... She is turned three-quarters away, looking down at the bag... lifting a pair of pink-tinted rectangular sunglasses out of the bag" | Mild low angle only. Action reads naturally: zip open, glasses coming out, hair clips, patchwork jacket. Tube and charm correct and sharp. Hands plausible. | GOOD | An action with a clear physical purpose (taking something out of the bag) produces more believable hands than a posed "hold the tube to camera". | 65 |
| 17 | JNb4rI7Oq4 | t2i | same refs | 10:03 | "She sits on a low glossy lilac cube... holds the orange fanny pack up by its strap" | Charm colours drifted: bow and pom-pom are pale pink, not hot pink. Tube hangs below the bag. Character still recognisable under headscarf and aviators. | IMPROVABLE | When wardrobe is pastel, the product's accent colours drift toward it; restate product colours or protect them with a later retouch. | 65 |
| 18 | KLIxaDLkqp | t2i | same refs | 10:03 | "From the fingers of one hand the orange fanny pack dangles by its strap... she holds it from her fingers, not wearing it" | Both hands are at her jaw holding nothing; the bag hangs from a strap that goes behind her arm with no visible support. Hair in braids, no fringe, no glasses: she reads as a different person to me than the sheet (subjective). Tube is slimmer here than in most others. | WRONG (physics) | A pose that needs both hands on the face cannot also hold a bag; check that every object has something holding it. | 65 |
| 19 | 4R133JB9Aa | t2i used as edit | NB3, refs: #18 + cutout + real-hands | 10:13 | "Edit the first image. Make these changes in one pass and keep everything else exactly as it is... 6) Make the lip glaze tube and its charm about 15% smaller" | Scarf yellow, earrings yellow, wink, matte red lips: all applied; pose and framing preserved. Tube size unchanged to my eye. Unsupported bag from #18 inherited. | IMPROVABLE | Colour/expression changes survive a six-item edit list; the geometric change (resize) was dropped. | 65 |
| 20 | Td9eXzTVNR | t2i used as edit | NB3, refs: #10 + cutout + real-hands | 10:14 | "1) The silver metallic halter top becomes a bright sunflower-yellow halter top... 6) Make the lip glaze tube and its charm clearly smaller, about 20% smaller" | Yellow top, yellow earrings, wink (her right eye), matte red lips: all applied; face, glasses, bob preserved. Tube same size as in #10. | IMPROVABLE | Same finding as #19 on a second image: "N% smaller" inside a multi-change edit is ignored. | 65 |
| 21 | 6Aj2WnSiJO | retouch | retouch-precise-nano-banana-pro, 2k | 10:16 | "The same magenta SUGAR POP Juicy Glaze lip gloss tube and pink charm, redrawn about 20% smaller and slimmer... The space the old larger tube and charm covered is filled naturally" | Tube is visibly shorter and slimmer than #20; charm intact; "Juicy Glaze" still readable; no seam where the old tube was; everything else pixel-stable. | GOOD | Fix product scale with a masked retouch on the product only, after the scene is right. One 75-credit retouch did what two 65-credit prompt edits did not. | 75 |
| 22 | MB6XappDCm | t2i used as edit | NB3, ref: #21 | 10:18 | "Edit this image. Change only her hairstyle: ...two playful high space buns... Everything else stays exactly the same" | Hair changed to space buns with fringe; face, wink, glasses, top, bag, tube size and position unchanged. | GOOD | One change per edit, with an explicit "everything else stays" list, is reliable. | 65 |
| 23 | DoiBE6jpcl | change-camera | change-camera, 2k, out 1536x2048 | 10:19 | (metadata shows only the previous edit prompt; tool input "Change Camera") | Now a real low angle, three-quarter view. But output is 3:4 not 4:5 and lower resolution; buns asymmetric; top of tube logo no longer clean; face slightly different in structure. | IMPROVABLE | change-camera delivers the low angle that prompts could not, at 135 credits and with a format/resolution change; use it on purpose, early, not as a last step on a finished hero. | 135 |
| 24 | gOuJDwZSXO | t2i (Space, "Hero v5 rebuild") | NB3, 2k 4:5, 4 refs via @img tags | 10:27 | "MODEL: the woman from @img1... EXPRESSION: playful wink, her right eye closed... PRODUCT: ...Real scale as in @img3: a long slim tube about 16 cm by 2 cm, about the length of her hand. Do not enlarge the tube." | Section-by-section match: buns + fringe, wink on her right eye, matte red lips, lemon hoop earrings, crushed-satin yellow halter, bag crossbody over her right shoulder, pink gradient with glow at left. Tube about hand length, held by its crimp, "POP" and "Juicy Glaze" readable. Tube is roughly 1:6, slimmer than earlier but not 1:8. | GOOD | A sectioned prompt with @img tags naming what each reference controls gives the most complete match in the project. | 65 |
| 25 | P3kifsh42C | t2i (Space, "cheeky wink") | same, only EXPRESSION changed | 10:31 | "Wide open-lipped grin showing her top teeth, and the tip of her tongue poking out between her teeth at the right corner of her mouth" | Same scene, new expression: grin, tongue tip, wink. Teeth clean, 5 fingers. Tube slightly thicker than #24; bow sits above the ring. Head tilt not visible. | GOOD | Changing one labelled section and leaving the rest byte-identical gives a controlled variation. | 65 |
| 26 | 6AjAMAriJO | t2i (Space, "bag held up" v1) | same refs, new POSE section | 10:54 | "Both hands hold the orange fanny pack up in front of her stomach... The tube hangs straight down over the front of the bag with its cap end just above her right palm" | Joyful and natural. But: tube and charm hang off the left end of the bag, below it, not over the front; she appears seated; eyes both read as nearly shut. | IMPROVABLE | First attempt at a new pose: mood right, product placement wrong. | 65 |
| 27 | 3zsz8BFREY | t2i ("bag held up" v2) | same | 10:58 | "BODY (match precisely): she stands with her torso turned about 20 degrees toward frame-right... Avoid: ...tube hanging below the bag" | Tube still hangs below the bag end. Her forearm now lies along the top of the bag. The bag's own round orange tag on a ball chain appears. Bag looks oversized: wider than her shoulders (prompt no longer states bag size). | WRONG (vs prompt) | Adding "Avoid: X" did not stop X. Longer body choreography introduced a new problem (forearm on bag). | 65 |
| 28 | w4H4DcR7EI | t2i ("bag held up" v3) | same | 11:00 | "Her LEFT HAND ONLY grips the far frame-right END of the bag... (digits zero-two; J-A-M-U-N; R-U-S-H)... Avoid: ...(not 03, not BUSH, not JANUM)" | Left hand now grips the right end as asked; no extra tag. Tube STILL hangs below the left end of the bag, not over the front; tube longer than her hand; bag still wider than her shoulders. "POP" partly hidden behind the bow. Fine print not verifiable at my view size. | IMPROVABLE | Three prompts (386 > 572 > 648 words), the one instruction repeated in all three (tube over the front panel) never landed. | 65 |
| 29 | ksts0Jh16B | change-camera | orbit 32 degrees, 3:4, 1536x2048 | 11:04 | "ORBIT: the camera walks 32 degrees around the subject toward the left side of the original photo..." | Clear three-quarter/profile view as asked. Only one bun visible (plausible from this side). Laugh and bag grip preserved; tube and "Juicy Glaze" still readable. Aspect and resolution changed. | GOOD (as an angle test) | change-camera obeys explicit orbit degrees; good for exploring angles cheaply in concept, not for final pixels. | 135 |
| 30 | eIRI7v3dqL | change-camera | orbit 6 degrees, 3:4, 1536x2048 | 11:05 | "ORBIT: the camera moves 6 degrees around the subject toward the left side... (a small shift)" | Slight rotation from #28 as asked; the frame-left bun is larger than in the source, the right bun mostly hidden; small pale mark on her near shoulder; tube/bag relationship unchanged (still below the bag). Lower resolution than its source. | IMPROVABLE | A 135-credit, lower-resolution near-duplicate of a 65-credit image; a 6-degree change does not fix the problems the source had. | 135 |

Not viewed (so no claims about their pixels): gOuwxWOSXO, gOuwxV5SXO, dtZoVJ2XSL, nVJcZlSYQD (second seeds of phase A), vQ0Chyoa47, Xm28dgwBfo (headshots), UPFO7Ldwny (full body), ovGmmgi829 (other 3-panel seed), UPFOWFUwny, N2xRd4d6D9 (second seeds of phase C), and the uploads VXNpnteMMU, jUal5PDLD0, Td9DzmrVNR, 5j81uJ2Kxe.

## Iteration chains - exactly what changed

Chain 1, tube scale (INFERRED from prompt edits, then checked against what I SAW):
- u5pqJpJQLD: "about 12 cm long and 2.5 cm wide, a little shorter than her hand".
- EbDH2aquuO: product sheet reference removed, real-hands photo added; text becomes "about 16 cm long and only about 2 cm wide, roughly eight times longer than it is wide".
- lJEwvAYgv9 and the four 10:03 images: adds "never short or chubby", "thin flat crimped seal", "narrow rounded cap".
- 4R133JB9Aa / Td9eXzTVNR: "about 15% smaller" / "clearly smaller, about 20% smaller".
- 6Aj2WnSiJO: masked retouch "redrawn about 20% smaller and slimmer".
- SAW: the tube stayed thick through every prompt change; it only changed in the retouch (#21) and, partly, in the Space rebuild (#24).

Chain 2, camera angle: vQ0Eyiia47 "Low camera angle... 35 mm" > EbDH2aquuO "Dramatic low camera angle... steeply up, 24 mm, tilted about 15 degrees" > lJEwq0Xgv9 / UPFOKW4wny "Worm's-eye view". SAW: eye-level in the first three; mild low angle in UPFOKW4wny. A true low angle only appears from change-camera (DoiBE6jpcl).

Chain 3, the hero: u5pqJpJQLD (generate) > Td9eXzTVNR (6 changes) > 6Aj2WnSiJO (retouch tube) > MB6XappDCm (hair) > DoiBE6jpcl (camera). Then abandoned and rebuilt from scratch as gOuJDwZSXO with everything from the chain written into one sectioned prompt. SAW: the rebuild reproduces the chain's look (buns, wink, yellow top, yellow earrings, matte lips) in one generation.

Chain 4, "bag held up": 6AjAMAriJO (386 words) > 3zsz8BFREY (572 words: adds BODY/HEAD/ARMS blocks, "spelled J-A-M-U-N", "tube hanging below the bag" in Avoid) > w4H4DcR7EI (648 words: "LEFT HAND ONLY", "no other tags, keyrings", "not 03, not BUSH, not JANUM") > ksts0Jh16B (32 degree orbit) > eIRI7v3dqL (6 degree orbit). INFERRED: the "not 03, not BUSH, not JANUM" wording suggests someone saw those misspellings at full resolution in an earlier output; I could not confirm them at my view size.

## Patterns

Recurring problems
- Size by numbers does not work. Centimetres, ratios ("eight times longer than wide") and percentages ("20% smaller") were written into at least 12 prompts; in none of the images I viewed did the tube reach the stated 1:8 shape.
- The references contradict each other. The sharp cutout and the generated product sheet show a thick tube; the soft real-hands photo shows a slim one. The prompts ask for the slim one while supplying the thick one as the label reference. The model sided with the sharp image.
- Camera angle in words is weak. Three of four "low angle / worm's-eye" prompts returned eye-level.
- "Avoid:" lists do not prevent the listed thing ("tube hanging below the bag" is in the Avoid list of #27 and #28 and happens in both).
- Product at small scale falls apart or becomes unreadable (#2, #11, #12).
- Physics gaps when the pose and the prop compete for the same hands (#18, inherited by #19).
- Bag scale drifted large once the bag was held rather than worn and its size line was dropped from the prompt (#27, #28).
- The real bag's round orange tag: kept on purpose in phase A ("round orange leather tag on a ball chain"), then banned in #28 ("no other tags, keyrings"). The final therefore differs from the real bag. This looks like an unnoticed reversal, but only the team can say.

Recurring wins
- Sheets as references hold identity: the same woman, bag and tube across roughly 25 images, with wardrobe and hair freely changed.
- Removing the smeared face from the character sheet before reuse (#6).
- One-change edits (#22) and masked retouch for product scale (#21).
- Sectioned prompt with @img tags, then changing a single section for a variant (#24 > #25).
- Label headline text ("SUGAR POP", "Juicy Glaze") stayed correctly spelled in every image I could read it in. No garbled large text observed.
- Hands: no extra or fused fingers observed in any viewed image.
- Lighting and backdrop instructions (gradient direction, glow at left, headline space) were followed consistently.

## Is the workflow itself sound?

Did the outputs obey the long prompts? Partly, and predictably. Obeyed almost every time: wardrobe, hair, colours, backdrop, lighting mood, expression, which object is present, headline space. Not obeyed, or obeyed at random: numeric scale, lens/camera angle wording, left/right limb choreography, where exactly the product hangs, percentage resizes inside multi-change edits, items in "Avoid" lists. So the extra hundreds of words in the later prompts were mostly spent on the class of instruction the model does not follow.

1. Exploring before locking the character. Evidence: phase A, 8 images, 520 credits, four different generic women (SAW in #1, #2, #4), none reused. Better: build character/product/bag sheets first (phase B cost 455 and was the best-value spend in the project), then explore. Confidence: high.

2. Starting over instead of narrowing. Evidence: three scene restarts (phase C pink > phase D yellow > back to pink in E/F). Phase D: 7 images, 455 credits; only KLIxaDLkqp was reused, for one edit that was then dropped. Better: pick the look from cheap drafts, then iterate one variable at a time on the chosen frame. Confidence: medium; the yellow round may have been a deliberate client option that I cannot see.

3. Attempts per kept result. 40 paid generations. Images that anything downstream was built on: about 12. Plausible finals (my inference only): gOuJDwZSXO, P3kifsh42C, and one of w4H4DcR7EI / eIRI7v3dqL. That is roughly 13 paid generations per final, 940 credits each. Evidence is thin on which were truly accepted: there are no likes, comments, tags or statuses anywhere in the project.

4. Fighting the model with longer prompts. Evidence: chain 4 grew 386 > 572 > 648 words and the core fault (tube below the bag) survived all three; chain 1 escalated the scale wording five times with no visible effect until a retouch. The character-sheet prompts are 1,055 words. Better: after one failed re-prompt on geometry, switch tools (masked retouch, pose/composition reference image, change-camera) instead of adding words. Confidence: high.

5. Wrong tool for the job, then the right one late. Evidence: tube resize attempted twice by prompt edit (130 credits, no change) before the retouch fixed it (75 credits). Low angle attempted three times by prompt (195 credits) before change-camera did it (135 credits). Better: resize/reshape = retouch; camera move = change-camera or a rough pose/angle reference; expression/wardrobe/colour = prompt. Confidence: high.

6. Reference conflict and a missing clean reference. Evidence: #7 vs #8 above; no clean, single-tube, in-hand real photograph exists in the project; the pose for "bag held up" is described as "match precisely" but no pose reference image is attached (references are only character, bag, product, scale). Better: one sharp real photo of the hero tube in a hand, and a pose sketch or reference photo whenever the brief says "match precisely". Confidence: high for the tube; medium for the pose (the pose target may have existed outside Magnific).

7. Everything at 2k from the first draft. Evidence: all 36 text-to-image items are "2k" at 65 credits, including the 8 throwaway phase-A concepts and all second seeds. Whether a cheaper draft resolution exists for this model on this plan I did not check (that would need a pricing lookup, not the outputs), so the saving is unquantified. Better, if available: explore at the lowest resolution, re-run only the chosen frame at 2k.

8. change-camera as a final step. Evidence: all three change-camera outputs are 1536x2048 at 3:4, smaller than and a different shape from their 1817x2272 4:5 sources; eIRI7v3dqL (the Space's last output) is therefore lower resolution than the image it was made from, and inherits its faults. 405 credits total. Better: use change-camera to choose the angle early, then regenerate the hero at that angle; do not ship its output as the 4:5 master. Confidence: high on the facts, medium on intent (it may have been only an angle test).

9. Two seeds of everything. Evidence: phases A and C ran each prompt twice (14 images). Where I viewed both seeds (#11/#12) the two failed in different ways, which says the prompt was the problem. Better: one seed until the prompt is stable, then extra seeds for choice. Confidence: low to medium; I viewed only one pair.

10. No naming, versioning or decision record. Evidence: 25 of 36 generated names are sentence fragments from the prompt ("Clipped to the bag's silver zipper pull is"); three different prompts and two camera variants all share the name "Nano Banana 3 - bag held up"; "Hero v5 rebuild" exists but nothing is named v1 to v4; the product sheet exists twice (N2x39uM6D9 generated, 4R13o0X9Aa uploaded copy); 0 likes, 0 comments, no statuses. Better: name as shot_variant_vNN, heart or status the chosen frame, add a one-line comment on rejects saying why. Confidence: high.

11. Speed versus looking. Evidence: batches were fired seconds apart and the next phase started 2 to 4 minutes later; chain 4 went from v1 to v3 in under 6 minutes. That is fast enough that the full-resolution fine print may not have been checked each time. This is inference from timestamps; I cannot know what was reviewed on screen.

What I cannot judge: whether the client asked for the look changes; whether the final label fine print is correct (needs a full-resolution check by a person); whether a cheaper draft tier exists; which image was actually delivered.

## Open questions for the team

1. Which image was delivered or approved? Nothing in the project marks it.
2. Is the real tube slim (as in the real-hands photo) or thick (as in the cutout)? The two references disagree and every hero follows the cutout.
3. Was dropping the bag's round orange tag in the final "bag held up" images intentional? Earlier prompts asked to keep it.
4. Did "03", "BUSH" or "JANUM" actually appear on a label at full resolution, and in which creation? Please zoom the fine print on gOuJDwZSXO, P3kifsh42C, w4H4DcR7EI and eIRI7v3dqL before any of them ships.
5. Was the pose for "bag held up" taken from a reference photo? If so, why was it not attached as an image?
6. Were the change-camera outputs (3:4, 1536x2048) meant as finals or as angle tests?
7. Why was the edit chain (Td9eXzTVNR > 6Aj2WnSiJO > MB6XappDCm) abandoned for a rebuild? If the rebuild was better, that is a useful rule; if it was to get the work into the Space, the chain result may have been good enough.
8. Was the yellow-backdrop round (phase D) requested, or exploratory?
9. Is the bag meant to look as large as it does in w4H4DcR7EI (wider than her shoulders)?
