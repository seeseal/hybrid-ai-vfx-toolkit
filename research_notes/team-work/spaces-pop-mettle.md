# Team work review: POP Eye Patch (Yellow, Pink, FOOH) and Mettle Eyeshadow Spaces

Reviewed 2026-12-12, read-only (no generations, edits or credits spent). Method: board state + node prompts + creation metadata/history, then frames of videos and previews of images.

Conventions used below
- **Observed** = seen in the output frames/preview. **Inferred** = deduced from prompt or history changes, not seen.
- Video frames were viewed as small contact sheets (3-5 frames per clip, about 190 px wide each). Fine label text, flicker and frame-to-frame warping could NOT be judged reliably at that size; where a label reading is given it is marked as small-frame reading.
- Credits are the `credits` value in each creation's metadata. Totals are sums of the items I listed, not account-level totals.
- Verdicts judge the output and the method, not the person.

---

## Space A - POP Treats Eye Patch Yellow Film (a35cbca7-aa8b-431e-ac14-84a76146c9af)

### Summary
Real footage is the base, which matches the SOP. The film was finished (page 09 documents a 19-clip edit: 17 AI clips + 2 raw studio clips). The main waste was starting with the wrong tool: Seedance reference-to-video was used on shots whose value is the real performance, it regenerated the person, and the team then moved to video-modify, which kept her. One 1-second shot (Clip 03) took 17+ video attempts.

### Workflow as run
Real white/grey-background studio clips of the model + real product photos -> GPT 2.6 "bibles" (model sheet, air-hostess sheet, product sheet, cabin plate, all 4K max) -> per clip a 9:16 4K plate still + Seedance 2.5 generator (4 s, 480p draft) using the real clip only as performance/camera reference, with a 3,000-5,500 character 10-section prompt -> for problem shots switched to video-modify on the real clip (Seedance 2.5 480p, then Kling 4 at 1080p) -> Blender playblasts as camera guides for dome reveal, fly-out, intro -> Topaz upscales of 480p drafts AND separate 1080p Seedance re-renders.

### Examples
| id | type | model + settings | date | prompt excerpt | what I saw (observed) | verdict | rule | credits |
|---|---|---|---|---|---|---|---|---|
| jUmXleALD0 | video (real source, Clip 03) | upload | 2026-12-02 | n/a | Model reclines side-on in grey chair; pyramid of 5 flat yellow jars; bare arm with dark sleeve places top jar | reference | - | 0 |
| rgIdfVExtc | video | Seedance 2.5 generator, reference mode, 480p draft, 4 s | 2026-12-02 | "@vid1 = Performance and camera reference... Transfer exactly: the model, seated, notices the products arriving" | Camera and pose of the source ignored: frontal seated composition, a different-looking woman, 5 tall jars instead of flat ones, hostess arm in pink; lettering on headrest | WRONG | Reference-to-video regenerates the person and the framing. If the real performance matters, do not use it. | 960 |
| fHcc2n6CDY | video | Seedance 2.5 video-modify on the real clip + Blender playblast, 480p | 2026-12-02 | (modify prompt, cabin set + logo wall) | Real face, pose and jar pyramid kept; cabin, window and "POP Treats" wall added. Arm still bare although prompt asked for a uniform sleeve; white dish/table largely remain | GOOD (with gaps) | Modify the real clip to change the world; expect it to keep things you asked it to change on the subject. | 1440 |
| 9ZkYIL0NYZ | video | Kling 4 video-modify, 1080p | 2026-12-02 | short prompt (about 300 chars in the first Kling try) | Performance kept; single hero jar on pink plate. Jar taller than the real squat jar; label only roughly "POP" (small-frame reading) | IMPROVABLE | A product swapped in by a video model loses its proportions; composite or track the real pack for hero product. | 1320 |
| u5Mgbz0QLD | video | Seedance 2.5 from edited start frame, 1080p (final rework of Clip 03) | 2026-12-03 | short (about 1.2-1.5k chars) | Single jar, flatter proportions, label small and soft; face consistent with source; arm still bare | IMPROVABLE | Fix the start frame as a still first, then animate; short prompts were enough here. | not recorded |
| 1l8BnMir4r | video | Seedance 2.5 generator, 480p (Clip 08 attempt 1 of 5) | 2026-12-02 | long template, 3.2k chars | Starts with a patch already on, applies to the other eye than the source, face drifts, text in background | WRONG | Do not grow the prompt to fix a structural problem; attempts 2-5 grew to 5.2k chars. | 960 |
| hunzzPUvqL | video | Seedance 2.5 video-modify of real Clip 08, 480p | 2026-12-02 | (background swap) | Real face and hands kept exactly, background swapped. Background lettering appears to include "SUGAR" which the prompt forbade (small-frame reading, not verified at full size) | GOOD on identity | One modify did what 5 generator attempts did not. Negative text rules are not reliable: check every frame for stray lettering. | 960 |
| VX48sGfMMU | video | Seedance 2.5 generator, 1080p (Clip 08 used in edit per page 09) | 2026-12-03 | long template | Action direction correct, pink tufted wall with POP Treats; face is a lookalike, not the real model | IMPROVABLE | The edit seems to use the regenerated-face version while a real-face version existed. | not recorded |
| UPEhbDkwny | video | Seedance 2.5 generator, 480p (Clip 01) | 2026-12-02 | "never the word SUGAR" in negatives | Plausible profile shot; seat lettering shows "SUGA..."; identity regenerated | IMPROVABLE | "Never write X" in a long prompt gets ignored; remove the word from reference images instead. | 960 |
| tCzqRhqmZJ | video | Seedance 2.5, 1080p, with Blender playblast (Dome reveal v3) | 2026-12-03 | - | Cloche lifts, fog, jar revealed, front label legible at small size; jar taller than real; hand and handle acceptable in sampled frames | GOOD | Product-only reveal with a 3D camera guide is where pure generation works. | 1200 for the draft versions |
| VXP2QVuMMU | video | Seedance 2.5, 6 s, 480p (End fly-out v2) | 2026-12-02 | - | Starts on modified real frame, pulls out through window to pink jet; a cut-like jump near 2.5 s | IMPROVABLE | Long continuous transitions hide a jump; split into two shots and cut on purpose. | 1800 |
| cpJiwJJ0eP | video | Seedance 2.5 video-modify (patch removal) | 2026-12-02/03 | - | Real face kept, patch peeled, cabin background; skin goes warm/orange | GOOD (grade needed) | Modify shifts skin tone; plan a grade pass against the raw clip. | 1200 |
| ksoMosS16B | image | GPT 2.6, 16:9, 4K max (product sheet) | 2026-12-02 | - | Front label correct ("SUGAR POP / COLLAGEN EYE PATCH / With Glutathione + Kojic Acid / Net Quantity: 90 g (60 patches)") and matches the real jar photo. Back-label small text looks invented | GOOD | Build a product sheet from real photos and proof the label once; never trust back-label small print. | not recorded |

### Workflow critique
- **Wrong tool first.** Clips 01-05 were each generated twice in reference mode (2 x 960 cr each); Clip 08 had 5 generator attempts (4,800 cr) before one modify (960 cr) kept the real face. Evidence: history 2026-12-02 07:21-10:26.
- **Clip 03 chain.** 2 generator runs, 4 Seedance modifies, 3 Kling modifies at 1080p, 2 Topaz upscales, 4 draft re-gens + one 1080p, plus about 10 still edits of the start frame. At least 17 video attempts for a shot that occupies about 1 s of the edit.
- **Prompt length.** 3,000-5,500 character templates; observed disobedience on the items most stressed (no "SUGAR" lettering, uniform sleeve). When prompts got short (page 10 rework, 1.2-1.5k; first Kling modify about 300 chars) results were not worse.
- **High resolution before look lock.** Bibles and plates at 4K max on day one; Kling modifies at 1080p while the shot was still unresolved.
- **Two upscale routes.** On 2026-12-03 about 10 clips were Topaz-upscaled twice (two sizes) and several were also re-rendered natively at 1080p. Pick one.
- **Naming.** Rework page has nodes called "Image Generator"/"Video Generator" and creations named from prompt text. Page 09 itself says the version of Clip 05 used in the edit is unconfirmed.
- **Good practice worth keeping.** Draft at 480p first; bibles from real photos; Blender playblasts for camera; an edit-decision page.
- **Thin evidence.** I did not view plates, clips 02/04/05/09-12, intro, jet orbit, end slate or montage 1-3. "Used in the edit" comes from the page-09 text, not from the final film, which is not in Magnific.

### Open questions
- Was the Clip 08 in the delivered film the regenerated-face version or the modify version?
- Why was reference mode tried first for every clip: a template habit, or a belief that modify could not change the set?
- Was the "SUGAR" lettering fixed in post?

---

## Space B - POP Collagen Eye Patch Pink Film backdrops (a350cabe-e405-4ef3-a8b8-d94d214e861f)

### Summary
The soundest workflow of the four: real studio clips, one AI background plate per location, one background-swap per clip at 720. Most swaps I viewed keep face, hands and performance. Problems: the swap also changes things on the subject (nail colour, skin warmth, hair accessories), one clip was retried 9+ times and drifted off intent, and 1080 runs cost 3x without looking better in what I saw.

### Workflow as run
About 36 real studio clips (model in pink sweater, grey background) -> Nano Banana Pro 9:16 1k background plates built from one MASTER plate + colour ref + the clip's start frame as camera reference -> one Swap Anything (switchx-video, 720) node per clip with a shared 850-1,900 character prompt per location -> outputs collected in per-location lists. Three Seedance generator attempts came first and were abandoned. Intro: Blender playblast + stills + Seedance 5 s fly-in.

### Examples
| id | type | model + settings | date | prompt excerpt | what I saw (observed) | verdict | rule | credits |
|---|---|---|---|---|---|---|---|---|
| 9ZbxXj7NYZ | video | Seedance 2.5 generator, 480p | 2026-11-26 | - | Extreme sideways close-up of a regenerated face lying down, cartoonish cloud room | WRONG | Same lesson as Yellow: generator regenerates the person. Abandoned after 3 tries (2,880 cr). | 960 |
| P3HKpSm42C | video (real source EyePatch_04) | upload | - | n/a | Close-up, hands to cheeks, pale pink nails | reference | - | 0 |
| iGk6e0d3uK | video | switchx-video 720 (first mirror swap) | 2026-11-27 | "Replace only the background with ... Keep her exactly as filmed" | Face and performance preserved, cloud ring-mirror behind. Nails turned blue/teal, skin warmer | IMPROVABLE | "Keep her exactly" is not enforced on small details; check nails, jewellery, product colour. | 480 |
| gOaHK3bSXO | video | switchx-video 720 (latest of 9+ tries on the same clip) | 2026-11-30 | - | Background is now a window with blue sky, not a mirror; yellow flower clips appear in her hair; nails blue-grey; sweater shifted peach; yellow cast | WRONG vs intent | After 3 failed retries stop re-rolling: change the plate or mask, or cut the shot. Try 9 was further from the brief than try 1. | 480 |
| u50E9PhQLD (source JNuwHPfOq4) | video | switchx-video 720 | 2026-11-27 | - | Patch-peel close-up; face, patch, fingers and hair clips match source frame for frame in the 4 sampled frames; dressing-room background with ring mirror | GOOD | Close-ups with a simple edge (face against plain wall) are the reliable case for swap. | 600 |
| MByVJINDCm (source LwtanbeswO) | video | switchx-video 720, 7 s (balcony) | 2026-11-27 | - | Performance kept; the black studio chair she leans on is replaced by a balustrade ledge that her arms rest on plausibly; flower vase added | GOOD | Props the subject touches can be re-dressed if the plate offers a matching surface at the same height. | 720 |
| KLXaoCPkqp | video | switchx-video 1080, 7 s (same balcony clip) | 2026-11-30 | - | Sharper, but the black office chair stays in the cloud-palace balcony and reads as a studio prop | IMPROVABLE | 3x the cost and the less convincing of the two. Lock the look at 720, then pay for 1080 once. | 2160 |
| SyfbtiRUb8 | video | switchx-video 1080, 4 s (hall, laptop) | 2026-11-30 | - | Typing hands and laptop intact, cloud-lounge background sits behind her correctly; cheeks/skin look more saturated than in the 720 clips | GOOD (grade) | - | 1440 |
| w4CUaPu7EI | video | switchx-video 720 (bedroom, lying with phone) | 2026-11-27 | - | Face, phone and gesturing hand intact; yellow tufted headboard; bedding edge believable | GOOD | - | 480 |
| YMSnlXFWeC | video | switchx-video 720 (cafe selfie) | 2026-11-27 | - | Full seated figure, arm raised with phone; sofa and cafe built around her; scale and seat contact plausible in sampled frames | GOOD | Wide shots work when the plate was built from that clip's own start frame. | 600 |
| gOaEyR6SXO | video | Seedance 2.5, 5 s, 480p (intro fly-in, Blender guide) | 2026-11-26/27 | - | Flight to a cloud tower, through an arch to a bedroom with a tiny pink-clad figure; consistent world; figure is generated and too small to judge | GOOD for a stylised intro | Fully generated is fine where no real person has to be recognised. | 960-1200 |

### Workflow critique
- **Retries per accepted result.** EyePatch_04: at least 9 swaps; EyePatch_24: 5; EyePatch_20: 4; EyePatch_02, 11, 16: 3 each. Most other clips: 1.
- **Scratch page.** "Page 2" has 15 unnamed "Swap Anything #n", Text #1-12 and assistant nodes; some clips (17, 18) were run there while their named nodes on the location pages stayed empty. Named nodes with no output: 01, 03, 17, 18, 19, 21, 22, 23, 25, 29, 33, 35, 36.
- **Prompts.** Early prompts (1.6-1.9k) were shortened to 850-1,030 in the 06:49 batch with no visible loss. Scratch prompts are casual asks to an assistant ("make the skin smooth and spotless"), which invites the skin changes seen.
- **Resolution/cost.** 720 = 480/600/720 cr by length; 1080 = 1,440/2,160. Plus Magnific precision upscales to 2560x4551 and 3840x6827 of some clips: two enlargement routes again.
- **Thin evidence.** I viewed 9 of roughly 50 swaps and no FINAL BG plate still on its own. Edge quality (hair, sweater fuzz) and flicker cannot be judged from contact sheets. I do not know which takes went into the final film.

### Open questions
- Which EyePatch_04 take was used, if any?
- Is the blue nail colour acceptable to the brand, or was it fixed in grade?
- Were the 13 never-run clips dropped from the edit or handled elsewhere?

---

## Space C - POP Collagen Eye Patch Marine Drive FOOH (a350a6ce-1034-4172-b883-840ab4dcea87)

### Summary
A 50-minute exploration on 2026-11-26, not a finished piece. The method contradicts the SOP: there is no real footage and no real location plate. Everything at Marine Drive is generated, which is why it reads as CG. The label work is good.

### Workflow as run
3 real product phone photos + 1 FOOH reference image -> AI keyframes K1/K3/K4 (Nano Banana Pro 1k) and K2 (gpt-2-mini 1k), K2 "patch fix" at 4K max -> Seedance 2.5 reference-to-video, 12 s, 480p draft, run twice (prompt v1, then v2) -> an AI "clean backdrop" still for Blender. A prompt v3 is wired but has no output on the board.

### Examples
| id | type | model + settings | date | prompt excerpt | what I saw (observed) | verdict | rule | credits |
|---|---|---|---|---|---|---|---|---|
| 3z1FvHDREY | image (K2) | gpt-2-mini, 1k, max | 2026-11-26 | - | Giant open tub on the promenade, cloudy gel inside | reference for the pair | - | 325 |
| s7mdDREl8e | image (K2 v2 patch fix) | gpt-2-mini, 4K max | 2026-11-26 | - | Only the inside changed (stacked pink patches); label correct and matching the real tub ("SUGAR POP COLLAGEN EYE PATCH With PDRN + 6 Peptides, Net Quantity: 90 g (60 patches)"). Tub is about 3 person-heights, not the "five storeys" asked; scene has a stylised CG look; geography invented | GOOD edit, IMPROVABLE use | A targeted one-change edit works. Do not pay for 4K on a keyframe that feeds a 480p draft. | 940 |
| p84Uwy8ehw | video (v1) | Seedance 2.5 reference-to-video, 12 s, 480p draft | 2026-11-26 | crane up + push-in | Lid lifts, bubbles, patch rises; label stays legible; tub seems to change size early in the move; people mostly static; patch is a thick slab | IMPROVABLE | - | 2400 |
| LwteIGGswO | video (v2) | same, prompt v2 (4,684 chars) | 2026-11-26 | "JAR IS RIGID ... PEOPLE ARE ALIVE" | Locked frame, tub stable, lid tumbles off, patch rises earlier; patch still thick; little movement in people in sampled frames | IMPROVABLE | Locking the camera fixed the wobble; shouting constraints did not fix the patch or the crowd. | 2400 |
| lJhXQtYgv9 | image (clean plate) | gpt-2-mini 2k | 2026-11-26 | - | Same view without the tub; people and taxi baked in; it is a still | IMPROVABLE | An AI still is not a plate: no parallax, no real light to match. | 565 |
| 0e7Lu49TfW | image (K1) | Nano Banana Pro 1k | 2026-11-26 | - | Most phone-like image of the set; patches look like pink blobs low on the cheeks | IMPROVABLE | - | 0 |

### Workflow critique
- **No real plate.** FOOH is believable because the background is real handheld footage and only the object is CG. Here the location, people, light and camera are all generated. The storyboard note "real label tracked in post" shows the intent to finish in 3D, but nothing real was shot to track onto.
- **Cost order.** 4,800 cr on two 12 s drafts and 940 cr on a 4K keyframe before any 4-5 s test.
- **Impossible specifics.** "1 mm sheet" and "five storeys" were ignored in every output viewed.
- **Good practice.** Versioned prompt nodes (v1/v2/v3), an "All Video Versions" list, draft-first.
- **Inferred, not observed:** v1's jar wobble and frozen crowd are deduced partly from what the v2 prompt added; the size change in v1 I did see, faintly.
- **Thin evidence.** Only 2 videos exist. K2b/c/d and K3/K4 were not all viewed at size.

### Open questions
- Is a real Marine Drive plate planned? If yes, the right next step is shoot or source it, track it, and render the tub in Blender with the real label.
- Was prompt v3 ever run elsewhere?

---

## Space D - Mettle Eyeshadow With Model AI (a33ebde4-e95c-413c-95d4-ea39292b788c)

### Summary
A fully generated job: no real footage, AI models, real product photos as the only real input. That is a deliberate departure from the SOP (the Space name says so). It is the best organised board (numbered panels, every node named, "awaiting approval" gates), and the draft discipline is good. Product fidelity is where it fails: the palette changes colour, the embossed logo garbles when small, and a pan behaves like a sticker.

### Workflow as run
7 real product photos + 2 reference videos + face/outfit mood images -> 26-shot storyboard -> two AI models (A dusky, B fair) as Nano Banana Pro identity stills (2k) and 3x3 grids (4k) -> 29 Seedance 2.5 clips, 4 s, draft, mostly straight from references with 3,300-4,600 character prompts, all fired in three batches within 26 minutes on 2026-11-17 -> next day: product clips P01-P11 with a still first (Nano Banana 2k) and a short prompt (750-930 chars), and one clip (18) re-done as still -> draft -> 4K.

### Examples
| id | type | model + settings | date | prompt excerpt | what I saw (observed) | verdict | rule | credits |
|---|---|---|---|---|---|---|---|---|
| Xm4qEzdBfo, w4vzRkZ7EI | images (real product) | uploads | - | n/a | Matte rose-brown lid with embossed monogram + "SUGAR"; open palette 6 x 3 pans with mirror | reference | - | 0 |
| YMsfHu8WeC | video (Clip 01) | Seedance 2.5 draft, 4 s | 2026-11-17 | long template (4,095 chars) | Push-in on closed lid; emboss and "SUGAR" clean when large. Lid starts near-black and ends light rose; real lid is one matte rose-brown | IMPROVABLE | Product colour drifts under moody lighting prompts; proof against the real photo. | 800 |
| LwoAcWvswO | video (Clip 02) | Seedance 2.5 draft | 2026-11-17 | 4,119 chars | Hand opens lid; cuts to pans. Pan layout and colours close to real; the action jumps between framings instead of one continuous opening | IMPROVABLE | - | 800 |
| jUB2ZZELD0 | video (Clip 05, Model B) | Seedance 2.5 draft | 2026-11-17 | 4,570 chars | Model B consistent across frames. Palette goes from black to pale pink within 4 s; logo text unreadable/garbled at this size; palette looks smaller than the real one in hand | WRONG on product | Small product in a model's hand is the weakest case for generation; composite the real pack or keep it large. | 800 |
| bxVNklZ5Y2 | video (Clip 24, Hero A) | Seedance 2.5 draft | 2026-11-17 | 3,662 chars | Model A holds palette at cheek, push-in; face steady, skin believable, eye look visible; palette colour close to real; text soft when small | GOOD draft | Slow push-in on a mostly static pose is what holds identity. | 800 |
| iGbBr1g3uK | video (Clip 07) | Seedance 2.5 draft | 2026-11-17 | 3,487 chars | Brush sweeps shimmer onto closed lid, eye opens; motion logical; skin texture looks synthetic and crawling at draft size (cannot confirm flicker from stills) | GOOD idea / IMPROVABLE | Macro skin needs the high-res pass before judging; do not judge texture on a draft. | 800 |
| 5jMNXM2Kxe | video (Clip 06) | Seedance 2.5 draft | 2026-11-17 | 3,400 chars | Finger presses the gold-peach pan; the pan surface slides away like a lid and shows a blue layer underneath. Powder does not behave like powder | WRONG | Material interaction (powder, liquids, peel) is unreliable; shoot it for real, 10 minutes with the actual palette. | 800 |
| 79a517VJAL -> dtPAp11XSL -> MB7Rg9aDCm | still -> draft -> 4K video (Clip 18) | Nano Banana 2k; Seedance draft (955-char prompt); Seedance 4K | 2026-11-18 | - | 4K result: lilac glitter lid, eye opens, look holds across frames, lashes and brow steady in the 4 samples | GOOD process | Still first, short prompt, draft, then one high-res render. This is the chain to copy. But 4K on a 9:16 social clip is 8.8x the draft cost. | 65 + 800 + 7040 |
| vQ2YrXea47 | video (Clip 29) | Seedance 2.5 draft 5 s, first + last frame stills | 2026-11-18 | 2,411 chars | Levitating closed palette, coloured powder bursts behind it; logo stays put; lid is mirror-chrome rose rather than the real matte | GOOD motion / IMPROVABLE finish | First and last frame control gives predictable VFX-style shots. | 1000 (+130 stills) |
| bxV8jX45Y2 -> LwoC2SIswO | image edits (Still L1) | retouch Nano Banana Pro; then GPT 2.6 1k | 2026-11-18 | "The two palettes are the same..." | v2: open and closed palettes standing, same height, pan colours plausible, logo correct, mirrored reflection consistent | GOOD | When one model will not fix a geometry issue, switch model rather than re-roll. | 0 + 80 |

### Workflow critique
- **Batching before proof.** 26 clips were launched within 26 minutes at 800 cr each (about 20,800 cr) before any one clip had been checked for product fidelity. One proof clip of each type (product only, product in hand, face only) would have exposed the colour and logo problems for 2,400 cr.
- **Generation gate skipped (inferred from panel titles).** Panel 6 says models "awaiting approval" and panel 7 "to build after model approval", yet all model clips exist. Either approval happened outside the board or the gate was skipped; the board does not say.
- **Prompt length.** Day-one prompts 3,300-4,600 chars; day-two product clips 750-930 chars with a still as first frame. The day-two method is cheaper to steer.
- **No real footage.** Acceptable only if the brand accepts AI models. Even then, product hero shots and anything touching the powder should be real or composited.
- **Good practice.** Numbered panels, every node named, real product photos from 7 angles, draft first, exactly one high-res render.
- **Thin evidence.** I viewed 9 of 37 videos and 3 images. Nothing shows which clips were approved or delivered. One version per node: I saw no retries, so "attempts per accepted result" cannot be computed.

### Open questions
- Did the client approve AI models, and were any of these clips delivered?
- Was 4K required by the deliverable spec?

---

## Cross-Space patterns

1. **Modify/swap on real footage keeps the person; reference-to-video replaces her.** Observed three times: Yellow rgIdfVExtc vs fHcc2n6CDY, Yellow 1l8BnMir4r vs hunzzPUvqL, Pink 9ZbxXj7NYZ vs any swap. Both POP films paid for this lesson separately (Pink on 11-26, Yellow on 12-02): it was not carried over.
2. **"Keep her exactly" still changes small things.** Nails, skin warmth, hair accessories, sweater hue (Pink); skin cast (Yellow). Needs a per-clip checklist and a grade against the raw clip.
3. **Long prompts and negative lists are not obeyed.** "No SUGAR text", uniform sleeve (Yellow); 1 mm patch, five storeys (FOOH). Shorter prompts with a prepared first frame did as well or better (Yellow page 10, Mettle P-clips and Clip 18).
4. **Product is the weak point of generation.** Jar proportions (Yellow), palette colour and logo (Mettle), powder physics (Mettle). Labels are right only on stills built from real photos (ksoMosS16B, s7mdDREl8e).
5. **High resolution too early.** 4K max stills on day one (Yellow, FOOH), 1080 swaps and Kling modifies on unresolved shots (Pink, Yellow), a 7,040 cr 4K clip (Mettle). Two enlargement routes used in parallel in both POP films.
6. **Re-rolling instead of changing the input.** Clip 03 (17+), EyePatch_04 (9+), Clip 08 (5). In each case the fix that worked was a different tool or a different input, not another roll.
7. **Batching before a proof clip.** Mettle 26 clips, Yellow clips 01-05 twice.
8. **FOOH without real footage.** The one case where the SOP rule matters most is the one where it was not followed.
9. **Board hygiene varies.** Mettle and FOOH are named and versioned; Yellow rework page and Pink "Page 2" are not, and Yellow's own edit page cannot say which version was used.
10. **What works and should be the default.** Real clip -> plate built from that clip's start frame -> swap/modify at 720/480 draft -> check subject details -> one high-res pass. For generated shots: real product photos -> proofed still -> short prompt -> draft -> one high-res render. Blender playblast for any designed camera move.

## Downloaded files (from creations_get URLs only; not opened or executed)
| path | what | verdict |
|---|---|---|
| I:\VLPL\VT\SOP\team-work-assets\yellow-film\rgIdfVExtc.mp4 | Clip 03, Seedance reference-mode generator | WRONG (before) |
| I:\VLPL\VT\SOP\team-work-assets\yellow-film\fHcc2n6CDY.mp4 | Clip 03, Seedance video-modify on real clip | GOOD (after) |
| I:\VLPL\VT\SOP\team-work-assets\yellow-film\hunzzPUvqL.mp4 | Clip 08, video-modify keeps real face | GOOD |
| I:\VLPL\VT\SOP\team-work-assets\yellow-film\ksoMosS16B.jpg | Product sheet, label correct | GOOD |
| I:\VLPL\VT\SOP\team-work-assets\fooh\s7mdDREl8e.jpg | K2 v2 keyframe, all-AI Marine Drive | GOOD edit / IMPROVABLE method |
| I:\VLPL\VT\SOP\team-work-assets\fooh\LwteIGGswO.mp4 | FOOH draft v2 (10.3 MB) | IMPROVABLE |
| I:\VLPL\VT\SOP\team-work-assets\pink-film\9ZbxXj7NYZ.mp4 | Seedance generator attempt | WRONG |
| I:\VLPL\VT\SOP\team-work-assets\pink-film\iGk6e0d3uK.mp4 | EyePatch_04 first swap | IMPROVABLE (before) |
| I:\VLPL\VT\SOP\team-work-assets\pink-film\gOaHK3bSXO.mp4 | EyePatch_04 ninth-plus swap | WRONG vs intent (after) |
| I:\VLPL\VT\SOP\team-work-assets\pink-film\MByVJINDCm.mp4 | Balcony swap 720, chair re-dressed | GOOD |
| I:\VLPL\VT\SOP\team-work-assets\mettle\5jMNXM2Kxe.mp4 | Clip 06 finger swipe, pan slides off | WRONG |
| I:\VLPL\VT\SOP\team-work-assets\mettle\jUB2ZZELD0.mp4 | Clip 05 Model B, palette colour drift | WRONG on product |

Images are the ~1024 px previews and arrived as JPEG. 12 files, about 24 MB in total (more than the 5-8 asked, to keep the before/after pairs intact). The real source clips (jUmXleALD0, P3HKpSm42C) were not downloaded.
