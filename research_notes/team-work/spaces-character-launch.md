# Team work review: character and launch Spaces (Magnific)

Reviewed 2026-12-12, read-only. Nothing was generated, edited or moved, and no credits were spent.

How to read this file:
- **Observed** = I looked at the output (image, or a 6-8 frame contact sheet of the video). Contact sheets are small and silent: fine flicker, audio, lip-sync and small label text were NOT checked unless stated.
- **Inferred** = deduced from prompt text, node wiring or prompt changes, not seen in pixels.
- Credits come from the Magnific cost lookup per creation id. Dates are creation dates (UTC).
- Verdicts judge the output and the method, not the person.

Correction to an early assumption: the nodes labelled "(HD)" on the POD and Juicy boards do not hold 1080p re-generations. The creations in them are **Magnific Precision video upscales to 2160x3840**, costing 2,963-5,630 credits each and 750-935 MB per 4-5 s clip.

---

## 1. Character Bible Character 01 x Ducati Monster (a35d2291)

### Summary
A clean, agent-built board (metadata `platform: mcp`, with a "Workflow - Read Me" node) made in about 26 minutes on 2026-12-02. 11 generations, 9,965 credits. The reference sheets are strong. The two key shots that were run lose the character's face. Key Shots 3 and 4 were never run.

### Workflow as run
6 face photos + outfit ref + layout sample + 8 bike refs -> GPT 2.6 sheets at 4K / max quality / high thinking (character bible, headshot angles, expressions, 4 outfit sheets, vehicle bible, turnaround) -> key shots that use the generated sheets (shot-angle ref + Character Bible + Turnaround + Vehicle Bible) as references, NOT the raw face photos.

### Examples
| Creation | Type | Model + settings | Date | Prompt excerpt | What I saw | Verdict | Rule | Credits |
|---|---|---|---|---|---|---|---|---|
| rgI89goxtc Character Bible | image | GPT 2.6, 3:2, 4K, max | 2026-12-02 10:10 | "Copy the page layout... of @img7 exactly... The woman is exactly the person in @img1-@img6. Preserve her face precisely: rounded face... exactly three small moles" | Observed (1024px): face matches the reference photo (rounded face, moles, hair, heart chain); every label spelled correctly | GOOD | Raw photos as direct refs + a layout sample + named, countable face features gives a faithful sheet | 940 |
| VXPyHlOMMU Headshot Angles | image | GPT 2.6, 16:9, 4K | 2026-12-02 10:14 | (5 head angles of the same woman) | Observed: 5 views, identity consistent, moles present; panels butt together with no gutters | GOOD | Same as above; ask for gutters if the sheet will be cropped | 940 |
| cpJ7uSN0eP Expression Set | image | GPT 2.6, 4K | 2026-12-02 10:14 | (6 expressions) | Observed (512px): 6 expressions as asked, same person | GOOD | - | 940 |
| 9ZKb4BjNYZ Vehicle Bible | image | GPT 2.6, 4K | 2026-12-02 10:00 | (bike views + spec bar) | Observed: labels correct, Ducati shield and "DUCATI MONSTER" wordmark correct. Spec bar "890 cc V2, 111 hp, 91 Nm, 175 kg dry" not fact-checked by me | GOOD as a sheet | Any numbers a model writes on a sheet must be checked against the real spec before reuse | 940 |
| UPECdvVwny Biker Look Turnaround | image | GPT 2.6, 4K | 2026-12-02 10:19 | "...not narrow, not angular... never long" | Observed: outfit right, 4 views; face slimmer, more angular and glamorised than the photos, hair wavier. Inferred: the defensive "not narrow, not angular" text shows drift was expected, and it still drifted | IMPROVABLE | Negative wording does not hold a face; put the best raw face photo first in the refs and crop it large | 940 |
| KLBXe8rkqp Key Shot 2 Container | image | GPT 2.6, 3:4, 4K | 2026-12-02 10:25 | "Static key shot. Match the camera angle of @img1 exactly: camera at waist height, straight-on and level, parked bike in pure right-side profile" | Observed (1024px): composition, bike and outfit good; the woman has a slimmer, longer, model-like face and hair past the shoulders. Not the reference person | WRONG on identity (IMPROVABLE as a frame) | A multi-panel bible sheet is a weak identity ref: faces are tiny in it. Feed 1-2 raw face photos into every hero shot | 940 |
| IfA2NVvtvE Key Shot 1 Night Bridge | image | GPT 2.6, 3:4, 2k | 2026-12-02 10:23 | (riding shot on a bridge at night) | Observed (512px): helmet on, face mostly hidden; long hair streaming behind although the prompt says shoulder-length; bike correct with wordmark | IMPROVABLE | A helmet-on shot cannot test identity; hair length was ignored | 565 |

Not viewed: the four outfit sheets (nVUgG2xYQD, Do9PVTJpcl, dtiNpMZXSL, lJahLjYgv9).

### Workflow critique
- **Identity chain is wired the wrong way round.** Observed: the sheets fed directly by raw photos hold the face; the two outputs fed only by generated sheets do not. The key shots are the deliverable, and they are the weakest link.
- **4K / max quality on the first pass.** 10 of 11 generations at 940 credits. No low-res draft exists for any sheet or shot. The one 2k shot cost 565. A 1k draft pass would have exposed the face drift for a fraction of the cost.
- **No iteration history.** One generation per node. So "attempts per accepted result" cannot be measured here; it also means the drifted key shot was not retried.
- **Half the key shots never ran** (City Wall, Forest Road have no creation).
- Good: every prompt lives in its own named text node; nodes and panels are named and numbered; a read-me explains run order. This is the best-organised board of the six.
- Minor: uploaded face photos are still called IMG_77xx.

### Open questions
- Was the turnaround / key-shot face accepted by anyone, or is this board a test?
- Is the vehicle spec bar meant to be accurate? Nobody appears to have checked it.

---

## 2. "Dynamic Character Portraits Collection" (a3532939) - actually the SUGAR POP eye-patch heist cutscenes

### Summary
The Space name does not describe its content. 162 nodes across several pages: cast and product look bibles, storyboard lookdev stills, Blender playblasts, and many Seedance 2.5 video attempts in a GTA-style cutscene look. For the 30 creations I priced: 41,400 credits. The board shows a clear learning curve: 20-second multi-shot generations failed on product behaviour, then 4-second single-shot clips with the real product photo fixed it.

### Workflow as run
(a) 2026-11-27: script text -> Assistant LLM writes the prompt -> Seedance 2.5, 15-20 s, 720p draft, 4-5 image refs. (b) 2026-12-01: character sheets + set + product refs -> nano-banana 1k lookdev stills (50 credits each) -> one hand-written ~1,400-word, 8-shot Seedance prompt at 20 s / 480p -> then the same story split into 4-6 s single-shot clips, some with first and last frames.

### Examples
| Creation | Type | Model + settings | Date | Prompt excerpt | What I saw | Verdict | Rule | Credits |
|---|---|---|---|---|---|---|---|---|
| xStR73gjfW Mission at Home Full Cut | video | Seedance 2.5, 20 s, 480p, 9:16, video ref + 5 image refs | 2026-12-01 12:56 | "FULL CUT - 20.0s... Inputs: motion/camera/cut ref @vid1, man @img1, woman @img2, set @img3, pink product @img4, yellow jar @img5. 8 shots" | Observed: the eye patch pulled from the jar stretches like stringy pink slime (3.8 s); big open-mouth laugh at 16.3 s; jar label legible; a UI-style frame at the end | WRONG (product physics) | Never let the model invent how the product looks or behaves: give it a photo of the real item | 4,800 |
| 9ZKpHXjNYZ Full Cut v2 | video | Seedance 2.5, 20 s, 480p, 5 image refs, no playblast | 2026-12-01 13:14 | "FULL CUT v2... Script A, no playblast... 8 shots. Total 20.0 seconds" (about 1,400 words, many CRITICAL blocks) | Observed: stretching and mugging gone, staging held. But patches are clear/translucent gel in the jar and on faces, and the background turns to sunset at 9.2 s. Inferred from the prompt: it says "OPAQUE... never translucent" and "night in every shot", so both locks were ignored | WRONG on product, IMPROVABLE overall | A long prompt with many CRITICAL locks gets partly ignored; each fix by wording cost another 4,000 credits | 4,000 |
| IfAjbwAtvE CLIP 3 She Patches Him | video | Seedance 2.5, 4 s, 480p, single shot, adds real patch photo as @img5 | 2026-12-01 13:34 | "1 continuous shot. Total 4.0 seconds, no cuts. Real-time, no slow motion" | Observed: patch is the opaque pink teardrop of the real product photo; faces and outfits consistent. Only one patch is on by the last sampled frame. Node shows status "failed" although the creation exists | GOOD | One shot, one action, 4 s, real product photo as a ref: fixed in one try what two 20 s runs could not | 800 |
| iGra9hB3uK CLIP C Rooftop Reveal | video | Seedance 2.5, 6 s, draft, first frame + last frame | 2026-12-01 19:44 | "Start exactly on the first frame (R2)... and end exactly on the last frame (R3)" | Observed: continuous move, character consistent, phone set down, case opens with light | GOOD | Approved stills as first and last frame give control over both ends of a shot | 1,200 |
| tCGJynxmZJ Something More | video | Seedance 2.5, 20 s, 480p, 6 shots, 13 refs | 2026-12-01 19:20 | "6 shots. Total 20 seconds... every cut is motivated, a match cut or a light transition" | Observed: story beats present; a smeared whip-blur frame at 9.2 s; one character's hair changes (bun vs ponytail); her eyes look yellow-lit at 17.5 s | IMPROVABLE | 13 refs and 6 shots in one run: continuity slips between shots. Split first | 4,000 |
| KLXlx5ikqp Operation: Limited Drop | video | Seedance 2.5, 20 s, draft, Assistant-written prompt | 2026-11-27 12:41 | "A 20-second, 9:16 cinematic heist trailer rendered in open-world crime-game realism: neon-soaked Miami streets" | Observed: lead consistent early but a different-looking face at 16.3 s; storefront reads "SUGAR POP Treats"; end card reads only "Treats / LIMITED EDITION DROP. COMING SOON" (brand half missing) | IMPROVABLE | Do not ask a video model for the end card or logo; add brand text in the edit | 4,000 |
| LwhZCjBswO lookdev still LD 02c | image | nano-banana, 1k | (not fetched) | (lookdev frame) | Observed: opaque pink patches, good identity | GOOD | 1k stills at 50 credits are the right place to lock a look | 50 |

Not viewed: the four other clip attempts in the "Full Cut Drafts" list (w4uc2VF7EI, 79Q0qHEJAL, lJazxtLgv9, hunl8BKvqL), clips A, B, D, most lookdev stills, four of the five character sheets, the playblasts, and all audio/dialogue.

### Workflow critique
- **Exploration was done at the most expensive unit.** Evidence: first-day list = 4 attempts at 15-20 s = 15,000 credits (Cqcb6WdEEy 3,000; xSIUfvtjfW, 6AkGyzYiJO, KLXlx5ikqp 4,000 each), plus Do48ffopcl 3,000. On 2026-12-01 two more 20 s full cuts (8,800) before the first 800-credit clip test. The 800-credit clip is what solved the product.
- **The real product photo arrived late.** Inferred from the input lists: the full cuts name "pink product" and "yellow jar" but no patch photo; CLIP 3 adds "patch @img5". Observed: that is the run where the patch looks right.
- **Over-long prompt.** About 1,400 words, 8 shots, 7 dialogue lines. Two of its hard locks (opaque patch, night) were observed broken.
- **Character sheets as identity refs.** Observed on the one sheet I opened (ovZkLw3829): dense multi-panel page, tiny faces, props including a pistol. Face changes inside 20 s runs are consistent with that, but I cannot prove the sheet is the cause.
- **Board hygiene.** Space name is wrong for the content. Panels are labelled "OLD (superseded)", "NOT RUN" - but some "NOT RUN" generators do hold creations, and a node with status "failed" holds a good clip. Labels cannot be trusted.
- Sound parts: cheap 1k lookdev stills, Blender blocking as a motion ref, a "Full Cut Drafts - all versions" list as version history, first/last-frame clips.

### Open questions
- Which clip set is the accepted cut? Nothing is marked final.
- Was dialogue/lip-sync judged? I could not check audio.

---

## 3. Phone POD Launch P1 (a30c9e0f)

### Summary
Background replacement for live-action phone-grip footage: the shot model stays, the studio background becomes a pastel 3D-illustrated city. 14 panels POD-12 to POD-25, each: source clip + background still -> text brief -> Assistant (mostly Gemini 3.8 Flash) -> Seedance 2.5 draft -> list of attempts -> some upscaled to 4K. Priced: 49,816 credits (36 draft videos about 37,440; 2 upscales 5,926; background images about 6,300). Dates 2026-10-23 to 2026-10-27.

### Workflow as run
Live-action clip as Seedance video reference + generated pastel background still -> LLM-written prompt -> Seedance 2.5, 9:16, 4 s, draft -> pick -> Magnific Precision upscale to 2160x3840.

### Examples
| Creation | Type | Model + settings | Date | Prompt excerpt | What I saw | Verdict | Rule | Credits |
|---|---|---|---|---|---|---|---|---|
| iGCn2HV3uK POD-23 attempt 1 | video | Seedance 2.5, 4 s, draft, video ref | 2026-10-26 14:11 | "Cinematic candid selfie photograph captured on an ARRI camera with a 35mm f/1.2 lens, focusing sharply on the playful, expressive young woman from @vid1" | Observed: model, pose, top, hand and finger gestures all hold; background is a pink train interior with blossom outside | GOOD (foreground) | Video reference keeps the performer and the motion; you are only choosing a background | 1,200 |
| 1lcSB8Hr4r POD-23 attempt 5 | video | Seedance 2.5, 4 s, draft | 2026-10-26 14:34 | "A close-up, dynamic selfie shot matching the camera angle and playful energy of @vid1... subtle fisheye effect" | Observed: the six sampled frames show the same woman in the same poses at the same times as attempt 1. Only the background differs (station concourse) | IMPROVABLE (method) | Five 1,200-credit videos to pick a background. Pick the background as a still first, then run the video once | 1,200 |
| lJpJuOYgv9 POD-17 attempt 1 | video | Seedance 2.5, 4 s, draft | 2026-10-26 13:22 | "matching the dynamic three-quarter angle and pose of the woman in @vid1... holding a pastel purple phone with a pink grip up to her ear" | Observed: model and phone with pink grip hold; fairground background; she walks out of frame at the end (as the source presumably does) | GOOD | - | 960 |
| s7DcUxkl8e POD-17 4K | video upscale | Magnific Precision, 2160x3840 | 2026-10-27 09:49 | "Video upscale" | Observed: same action on a city-street background, clean at contact-sheet size; hair clips visible | GOOD at this size | Upscale only the picked take | 2,963 |
| SydODGjUb8 POD-12 attempt 3 | video | Seedance 2.5, 4 s, draft | 2026-10-26 12:31 | "She wears an aqua halter top and clean light-wash jeans, seamlessly tailored with no black clip on the waistband" | NOT viewed. Inferred: the prompt is being used to paint out a styling clip from the shoot | (not judged) | A wardrobe fix belongs in clean-up, or needs checking frame by frame | 1,080 |

Not viewed: 31 of the 36 drafts, the second upscale (cp1qunV0eP), all background stills.

### Workflow critique
- **Attempts per shot:** 36 drafts across about 17 lists, so about 2 per shot; POD-17 and POD-23 took 5 each, POD-24 took 4. Reasonable, if each retry fixed a real fault.
- **But the one chain I compared (POD-23) retried only to change the background.** Observed: foreground identical across attempt 1 and 5. That is 4,800 credits of video spent on a decision a still would settle. Evidence is one chain; I did not compare the other long chains.
- **Photo language in a video prompt.** The LLM-written prompts say "photograph", "snapshot", "captured on an ARRI camera at f/1.2". Inferred: these words add nothing when a video reference already fixes camera and motion. No harm observed.
- **Prompts are regenerated by the Assistant on every run**, so two attempts differ in wording that nobody chose (attempt 5 gained "subtle fisheye effect"). That makes it impossible to say what change caused what result.
- **Naming.** Every creation is called "Seedance 2.5" or "Video upscale"; nodes are "Video Generator #9", "List #22"; the master list holds duplicates (one clip three times). The picked take per shot is not marked.
- Sound parts: draft at 480p before upscaling; a list per shot keeps history; POD-nn panel names tie back to the shot list.

### Open questions
- What did the rejected attempts fail on? Nothing on the board records the reason.
- Is 2160x3840 required for delivery? Each upscale is about 750 MB.

---

## 4. Phone POD Launch P2 (a314bb95)

### Summary
Continuation of P1 (POD-26 to POD-32) plus end-slate and playblast material. Priced: 73,783 credits: 29 draft videos about 28,440 and 13 high-cost finals about 45,343 (the ones I opened are Precision upscales at 2,963 or 4,563 each). Dates 2026-10-26 to 2026-10-27.

### Workflow as run
Same as P1. POD-31&32 has 13 unique drafts in one list for a two-person shot.

### Examples
| Creation | Type | Model + settings | Date | Prompt excerpt | What I saw | Verdict | Rule | Credits |
|---|---|---|---|---|---|---|---|---|
| iGCXOJO3uK POD-31&32 attempt 1 | video | Seedance 2.5, 4 s, draft, video ref | 2026-10-27 05:12 | "two fashionable young women interacting seamlessly with a smartphone, echoing the candid poses, styling, and camera framing from @vid1" | Observed: both women consistent through a pull-back; phone with floral grip clear in the opening close-up; hands plausible; pastel city behind | GOOD | Two-person shots hold when driven by the source video | 960 |
| dtSKZBMXSL POD-31&32 4K | video upscale | Magnific Precision, 2160x3840 | 2026-10-27 06:23 | "Video upscale" | Observed: a different action (bag handling) from the same set-up; both women consistent, no warping at this size | GOOD at this size | - | 2,963 |
| 3zEELYKREY "Final" (node status failed) | video | Seedance 2.5, 5 s, draft | 2026-10-27 13:25 | "compositing the photorealistic model and pink smartphone from @vid1 into the vibrant, pastel 3D-illustrated cinema boulevard environment of @img1" | Observed: model steady; phone back shows a flower-shaped grip with a logo, too small to read; "CINEMA" sign spelled correctly; floating petals. The prompt calls a video a "commercial still" | GOOD at this size; logo unverified | Check the grip logo at full size before sign-off | 1,080 |
| rg0MPDMxtc | video upscale | Magnific Precision, 2160x3840 | 2026-10-27 14:55 | "Video upscale" (source node prompt begins "In @vid1, seamlessly replace t...") | Observed: extreme lip close-up on a plain off-white background. No illustrated background visible in six frames | UNCLEAR | I did not read the full source prompt, so I cannot say what was meant to be replaced | 4,563 |

Not viewed: 27 drafts, 11 finals, all stills, playblasts and end-slate frames.

### Workflow critique
- **13 drafts in one list (POD-31&32)** = 12,480 credits before upscaling. The list mixes more than one action (observed: attempt 1 and the upscaled take show different actions), so this is partly two shots sharing a list, not 13 retries of one. The board does not separate them.
- **More credits went to upscaling than to generating** (45,343 vs 28,440). Two entries in the same list were both upscaled (s7DGfzyl8e and dtSKZBMXSL, 2,963 each). If only one is used, the other is waste; I cannot tell which.
- **Two nodes named "(HD)" show status failed** yet hold creations; one creation is named "Final" at draft resolution. Status and names are unreliable.
- Same naming and regenerated-prompt issues as P1.

### Open questions
- Which upscales shipped?
- What was rg0MPDMxtc meant to change?

---

## 5. Juicy Glaze V2 (a30ae6b3)

### Summary
Lip-glaze launch film pieces: live-action model clips with the studio background replaced by an origami sakura-lake world, a macro product shot, a butterfly loop, an 8 s hero shot, and a test to widen the vertical master to 16:9. Priced: 51,284 credits. Dates 2026-10-22 to 2026-10-23; widen test 2026-12-04.

### Workflow as run
Source clip as video ref + origami background still -> long "SEEDANCE 2.5 - ..." brief -> Assistant (Gemini 3.8 Flash) -> Seedance 2.5, 9:16, 4 s, draft -> Precision upscale to 4K. Macro shot from first frame + last frame. 16:9: master -> clip splitter (0-5.2 s test) -> Aleph 2 video-modify "extend left and right".

### Examples
| Creation | Type | Model + settings | Date | Prompt excerpt | What I saw | Verdict | Rule | Credits |
|---|---|---|---|---|---|---|---|---|
| gODgFvVSXO main list attempt 1 | video | Seedance 2.5, 4 s, draft, video ref + bg still | 2026-10-22 13:08 | "In @vid1, replace the plain studio background with the origami landscape from @img2, subtly animating gentle water ripples, swaying cherry blossoms" | Observed: model, hair, top, tube and charm hold through a head-back laugh; background is the origami lake; pink-glazed croissant on a plate. Tube text too small to read | GOOD | "Replace only the background, keep everything else" + video ref works first time | 1,080 |
| rgcltqXxtc 4K of the same shot | video upscale | Magnific Precision, 2160x3840, 748 MB | 2026-10-22 15:42 | "Video upscale" | Observed: same performance as attempt 1 frame for frame; slightly different mountain/sky | GOOD at this size | - | 4,563 |
| 79B4SWwJAL main list last entry | video | Seedance 2.5, 4 s, draft | 2026-10-22 15:53 | "Seamlessly replace only the cupcake in the..." | Observed: a different model and clip; she holds the tube and a whipped iced drink with chocolate drizzle; identity and hands hold; at 1.7 s her thrust-forward hand and the drink enlarge strongly (looks like source motion, not checked against source) | GOOD at this size | Swapping one prop while keeping the rest is workable when named narrowly | 1,080 |
| XmSHacuBfo / 4Rm0Du09Aa macro | video + upscale | Seedance 2.5, 5 s, first + last frame; then Precision 4K, 935 MB | 2026-10-23 05:55 / 06:09 | "THICK, GLOSSY LIQUID EXTRUSION... the thick, caramel-brown lip gloss slowly oozes out of the applicator" | Observed (upscale only): the dollop SHRINKS from a large curl to a small bead over 5 s, the opposite of "oozes out"; nozzle and tube stable; label reads "03 KAAPI" upside down | IMPROVABLE | If the first and last frames are in the wrong order the motion runs backwards. Either reverse in the edit (free) or swap frames before spending 5,630 on an upscale | 1,000 + 5,630 |
| nVbI84zYQD butterfly | video | Seedance 2.5, 1:1, 5 s, 720p | 2026-10-23 06:03 | "Keep the butterfly hovering in a fixed position against a pure solid black background" | Observed: pink origami butterfly flaps in place on clean black, no colour bleed. Loop point not checked | GOOD | Black-background elements for compositing are a cheap, reliable use | 2,200 |
| 1lI0aq4r4r 16:9 widen test | video-modify | Aleph 2, 1920x1078, 5 s | 2026-12-04 10:13 | "Reframe this vertical 9:16 beauty commercial to a horizontal 16:9 frame by extending the scene to the left and right. Keep the original centre picture untouched" | Observed: the centre 9:16 strip is unchanged and sharp; both sides are soft, blurred landscape with hard vertical seams. On the cream product cards the sides show mountains and trees that do not belong to the card | WRONG | Out-painting a multi-shot edit as one clip fails at every cut. Widen shot by shot from the stills, or rebuild the 16:9 layout in the edit | 2,925 |

Not viewed: 8 of 11 main-list drafts, two other 4K upscales (s7MUcpzl8e, ksYLdka16B), the macro drafts, the 8 s hero (ovwxlfO829, 3zC8SbPREY, KLniztgkqp at 6,320), the first butterfly.

### Workflow critique
- **Main list: 11 drafts across 5 generators** (about 11,500 credits) for what appears to be 5 different source clips, so about 2 per clip. Acceptable.
- **Upscale before the motion was checked** on the macro shot (observed reversed motion in a 5,630-credit file). Evidence is one clip, and I saw only the upscale, not the brief's intent beyond the quoted line.
- **The widen test was a cheap, correct way to find out** (5.2 s test before the 25 s run; the full run has no creation). Good discipline; the method itself does not work.
- **Upscales are 750-935 MB each** for 4-5 s. Check that the edit actually needs 2160x3840.
- Same auto-naming as the POD boards.

### Open questions
- Is the macro shot meant to play in reverse?
- How will the 16:9 version be made now that the widen test failed?

---

## 6. Juicy Glaze PreBuzz (a30a585d)

### Summary
A 12 s teaser that must hide the product (candies instead of lip glaze), with four on-screen lines and a "COMING SOON" end card. 9 nodes, one list of 11 unique creations. Priced: **58,630 credits**, the most expensive deliverable of the six Spaces per second of film. Dates 2026-10-22 to 2026-10-23.

### Workflow as run
Brief text + storyboard / look image -> two long prompt text nodes -> Assistant (GPT) -> Seedance 2.5, 9:16, 10-12 s, draft (2,400 each) -> 1080p render (9,480) -> Seedance video-modify to remove or replace text and logo (12,960 each) -> Precision upscale (8,830).

### Examples
| Creation | Type | Model + settings | Date | Prompt excerpt | What I saw | Verdict | Rule | Credits |
|---|---|---|---|---|---|---|---|---|
| nVqNjCPYQD draft | video | Seedance 2.5, 12 s, draft, storyboard as @img2 | 2026-10-22 05:54 | "Follow the visual progression of storyboard @img2, replacing every visible cosmetic product with candy to maintain complete product secrecy" | Observed: three lip-glaze tubes rise from the basket with "Juicy Glaze" readable on them; no candies; last 3 s is an empty pink paper card | WRONG | A reference image beats the sentence that contradicts it. If the product must stay secret, the product must not be in any reference | 2,400 |
| ovUT5AY829 1080p | video | Seedance 2.5, 12 s, 1080p, 26 MB | 2026-10-22 06:40 | "Use @img2 as the visual reference for the world, composition, lighting and picnic styling: an enchanting origami landscape" | Observed: basket opens, three jelly candies, no product. Supers: "The Juiciest Treats" correct, **"Your next absession"** misspelled (checked at 5.0 s and 5.6 s), "A LOT OF CHARM." correct, "COMING SOON..." correct, logo roughly right | WRONG as a final (typo), GOOD on secrecy | Never render campaign copy inside the video model. Add supers and logo in the edit | 9,480 |
| jU0HB7rLD0 | video-modify | Seedance 2.5 modify, 12 s, 1080p | 2026-10-22 06:59 | "remove all text and logo" | NOT viewed (node shows "processing"). Inferred: run 19 minutes after the typo render, to strip the baked-in text | (not judged) | Paying to remove text you paid to generate: specify "no text" up front | 12,960 |
| rgc4rQYxtc draft | video | Seedance 2.5, 12 s, draft | 2026-10-23 05:42 | "Create a 9-second, high-energy CGI teaser for Juicy Glaze by Sugar Pop Treats, set in a dreamy origami picnic world" | Observed: three glossy jelly capsules float from the basket, pink splash ring, no text anywhere; the last 2-3 s is a featureless pink swirl. Prompt says 9 s, generator is set to 12 s | IMPROVABLE | Match the duration in the prompt to the generator setting, or the model pads the end | 2,400 |
| ovwb1u4829 | video-modify | Seedance 2.5 modify, 12 s, 1080p | 2026-10-23 06:08 | "replace the logo in the end with @img1" | Observed: wrapped origami candies, ribbon-banner supers all spelled correctly incl. "Your next obsession"; "A LOT OF CHARM." banner is covered by a paper flower at 8.3 s; end card with POP Treats logo and candies on a shelf | IMPROVABLE | A logo swap is a 2-minute edit job, not a 12,960-credit regeneration | 12,960 |
| gOpZcjvSXO | video upscale | Magnific Precision, 1440x2560 | 2026-10-23 06:14 | "Video upscale" | Observed: same frames as ovwb1u4829 at contact-sheet size | Same as above | - | 8,830 |

Not viewed: 4RtlCzn9Aa (first 10 s draft, 0 credits recorded), JNBx1gXOq4, rgWQOfExtc, w4dr8JK7EI, LwV6kCBswO, jU0HB7rLD0.

### Workflow critique
- **Credits by purpose** (from the cost lookup): 7 drafts = 14,400; one 1080p render = 9,480; two text/logo modify passes = 25,920; one upscale = 8,830. **44% of the spend went on fixing or replacing baked-in text and logo.**
- **1080p before the copy was checked.** The 9,480-credit render carries a spelling error, so it cannot ship as is.
- **The brief conflicts with itself.** Inferred from the text nodes: the brief lists four supers; one prompt says "Absolutely no text"; outputs exist both with and without text. The team was deciding inside the video model whether text is baked in.
- **Secrecy leak on the first draft** (observed) because the storyboard reference shows the product.
- List holds one creation twice; three nodes still show "processing" although their creations exist.
- Sound part: drafts at 480p first; the look (origami picnic) is consistent across every run I viewed.

### Open questions
- Which version shipped, and with whose supers?
- Was the 12,960-credit modify price known before running it twice?

---

## Cross-Space patterns

1. **Real photo in, right result out.** Observed in three Spaces: the face holds when raw face photos are direct refs (Space 1 sheets), the patch is right when the real patch photo is a ref (IfAjbwAtvE), and the performer holds when the live clip is the video ref (all POD and Juicy shots viewed). The failures are where the model had to work from a generated sheet (KLBXe8rkqp), from words only (xStR73gjfW, 9ZKpHXjNYZ), or from a reference that contradicts the words (nVqNjCPYQD).
2. **Short single shots obey; long multi-shot prompts do not.** 4-6 s single-shot clips were right at 800-1,200 credits. Every 20 s multi-shot run I viewed (four of them, 4,000-4,800 each) had at least one visible fault.
3. **Decisions are being made at the expensive step.** Background choice made with 1,200-credit videos (POD-23). Face fidelity discovered at 4K/max (Space 1). Copy errors discovered at 1080p (PreBuzz). Motion direction discovered after a 5,630-credit upscale (Juicy macro). The cheap step that would have caught each one exists on the same boards (1k stills at 50 credits, 480p drafts).
4. **Text and logos generated in-model are the single biggest waste found.** PreBuzz: one typo, 25,920 credits on text/logo modify passes. Space 2: half the brand name missing from an end card.
5. **Upscaling is a large share of spend and is not clearly tied to picks.** P2: 45,343 on finals vs 28,440 on drafts. Nothing marks which take was chosen before upscaling.
6. **Assistant-written prompts hide what changed.** On the POD boards each retry has freshly generated wording, so cause and effect between attempts cannot be read back. The hand-written prompts in Space 2 are versioned ("v2 - Script A, no playblast") and can be compared; they are also far too long.
7. **Names and statuses cannot be trusted.** "Seedance 2.5" / "Video upscale" as creation names on four boards; "(HD)" nodes holding 4K upscales; "failed", "processing" and "NOT RUN" nodes holding finished creations; a Space named "Dynamic Character Portraits Collection" holding a heist campaign; duplicates in lists. Space 1 (agent-built, named, numbered, with a read-me) shows the alternative.
8. **What is sound and worth keeping:** draft-then-finalise; a list per shot as history; first + last frame for controlled moves; video reference for background replacement; a short test clip before a long run (the Juicy widen test); cheap 1k lookdev stills.

Where the evidence is thin: I viewed about 35 of roughly 190 priced creations. Attempt counts and credits are complete for the lists I priced; reasons for rejection are never recorded on the boards, so "rejected" spend is an upper bound, not a measured figure. No audio was checked anywhere.

---

## Downloaded files

| Path | Verdict | Why it is instructive |
|---|---|---|
| I:\VLPL\VT\SOP\team-work-assets\character-bible\rgI89goxtc.jpg | GOOD | Character bible with faithful face (raw photos as refs). "Before" of the identity pair |
| I:\VLPL\VT\SOP\team-work-assets\character-bible\KLBXe8rkqp.jpg | WRONG on identity | Key shot made from sheets only: a different-looking woman. "After" of the pair |
| I:\VLPL\VT\SOP\team-work-assets\sugarpop-heist\xStR73gjfW.mp4 | WRONG | 20 s, 8-shot run: stretchy slime patch. "Before" |
| I:\VLPL\VT\SOP\team-work-assets\sugarpop-heist\IfAjbwAtvE.mp4 | GOOD | 4 s single shot with real patch photo: correct patch. "After" |
| I:\VLPL\VT\SOP\team-work-assets\phone-pod-p1\iGCn2HV3uK.mp4 | GOOD (foreground) | POD-23 attempt 1 |
| I:\VLPL\VT\SOP\team-work-assets\phone-pod-p1\1lcSB8Hr4r.mp4 | IMPROVABLE (method) | POD-23 attempt 5: same performance, only the background changed |
| I:\VLPL\VT\SOP\team-work-assets\juicy-prebuzz\nVqNjCPYQD.mp4 | WRONG | "Replace every product with candy" - shows the product |
| I:\VLPL\VT\SOP\team-work-assets\juicy-glaze-v2\1lI0aq4r4r.mp4 | WRONG | 9:16 to 16:9 widen: blurred, seamed sides |

Images are the ~1024px previews (JPEG data, saved as .jpg). Videos are the mp4 files returned by the creation lookup (0.4-7.8 MB). The PreBuzz 1080p render with the typo (ovUT5AY829) was not downloaded: 26.3 MB, over the 25 MB limit. Files were only checked by magic bytes; none was opened or run.
