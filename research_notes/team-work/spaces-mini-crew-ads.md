# Team work review: mini-crew ads, Rice Water, Trousseau (4 Magnific Spaces)

Review date 2026-12-12. Read-only: nothing on Magnific was generated, edited, moved, renamed or tagged; no credits spent.
Convention: **[SEEN]** = observed in the output frames/images I viewed. **[INFERRED]** = deduced from prompts, timestamps, lineage or the credit ledger. Credits are from the creation cost ledger. Frame checks were done on sampled frames (contact sheets of 6-16 frames plus a few full-size frames), not on continuous playback, and audio was not listened to.

Credit totals found: Quench Gel 10,100 / SUGAR crayon 20,015 / Rice Water 26,860 / Trousseau 19,350 = 76,325.

---

## Space 1 - Quench Ultra Light Gel Moisturizer Mini Crew Video Ad (a35aea24)

### Summary
One 10 s first/last-frame Seedance shot, accepted on the first draft. Cheapest and cleanest run of the four (10,100 cr, no rejected video). The one real miss is the product itself: the gel reads as pink whipped cream and as round "pads" on the skin, because the texture fix was applied to a frame that never feeds the video.

### Workflow as run
Product marketing image (700 px, with a speech bubble, not a clean packshot) + third-party AI style image + gel texture photo -> Nano Banana 2.1 1k Frame 1/2/3 -> Seedance 2.5 480p draft (first = F1, last = F3) -> HD 1080p. All 2026-12-01 07:05-07:21 UTC.

### Examples
| id | type | model + settings | prompt excerpt | what I saw | verdict | rule | cr |
|---|---|---|---|---|---|---|---|
| eI6aCncdqL | image, Frame 1 | NB 2.1, 1k 768x1376 | "five women in white lab coats ... jar label square to camera" | [SEEN] Label legible and correct (Quench / Made in Korea / Ultra Light Gel Moisturizer / With Cherry Blossom ...), 5 crew, clean composition. Pink band under lid where the real jar has a white/translucent one. | GOOD | A legible label in the start frame is what keeps it legible for 10 s. | 50 |
| UPEiZIPwny | image, Frame 2 v1 (not on board) | NB 2.1, 1k | "gel is light, clear and watery like a jelly, not a thick cream" | [SEEN] Gel rendered as clear transparent jelly - wrong product texture. The prompt asked for exactly that; the brief was wrong, not the model. | WRONG | Describe product texture from the real product/texture photo, not from the product name ("gel"). | 50 |
| O6H20Urynm | image, Frame 2 v2 | NB 2.1, 1k, + texture ref | "opaque milky white ... NOT clear" | [SEEN] Opaque white cream - fix worked. But 6 crew instead of 5 and "With" slightly garbled. This frame is "LD only": it feeds nothing into the video. | IMPROVABLE | A fix only counts if it lands on an input the video generator actually receives. | 50 |
| p8NvEXxehw | image, Frame 3 | NB 2.1, 1k | end state, lid back on | [SEEN] Usable end frame. [INFERRED] generated 07:07 from the OLD Frame 2 and never regenerated; board wiring shows new F2 -> F3, so the board misstates lineage. | IMPROVABLE | Regenerate downstream frames after an upstream fix, or mark them stale. | 50 |
| LwhPAj5swO | video draft | Seedance 2.5, Draft 480p, 10 s | same as HD | NOT VIEWED. | - | - | 2000 |
| bxdgAKM5Y2 | video final | Seedance 2.5, 1080p, 10 s, first/last frame | "crew scoops the gel ... never pink ... melts into skin" | [SEEN] Face consistent, label legible all 10 s, lid off/on logic plausible, 5 crew at end (4 visible mid-shot). Gel in jar is pale PINK whipped cream (prompt: "never pink"); on cheeks it appears as perfect round discs that turn translucent rather than swiped cream; end skin has wet glossy patches; a petal lands in the hair. | GOOD overall, IMPROVABLE on product texture | Put the product-texture reference into the first frame (or the video refs); a negative in text ("never pink") did not hold. | 7900 |

### Workflow critique
- Attempts per accepted result: 1 draft -> 1 HD. Good.
- Credits on rejected outputs: 50 (F2 v1). Negligible.
- [INFERRED] Texture reference never reached the video generator: the video only received F1 (lid closed, no gel visible) and F3. The gel look was therefore left to the text prompt, which the model did not obey.
- "LD only" middle frame costs little but creates false confidence: it was fixed, the video was not.
- Product reference is a 700 px marketing image with a graphic bubble, not a packshot. Label came out fine here; evidence is one run, so this is a risk, not a proven fault.
- Prompt on the HD node is stored twice back to back (also seen on every other HD in these Spaces). [INFERRED] may be a recording artefact of the draft->HD step; worth confirming whether the generator receives the doubled text.

### Open questions
- Was the pink gel / round-disc application noticed and accepted, or missed?
- Is the third-party "CANON jar" AI image cleared for use as a style reference?

---

## Space 2 - SUGAR Matte As Hell Crayon, Scarlett O'Hara, Mini Workers (a35adcc1)

### Summary
Same template as Space 1, but an orientation error in the 50-credit start frame was carried into a 2,000-credit draft and a 7,900-credit HD before being fixed. 9,900 of 20,015 credits (49%) went to that rejected pair. The fix itself (a single targeted image edit) is the best technique example in the review. The approved final still has a figure floating in mid-air that was visible in its draft.

### Workflow as run
Product packshot (500 px) + third-party AI style image (visible creator watermark, male workers, glossy lips) -> NB 2.1 1k Frame 1/2/3 -> Seedance 2.5 draft (first/last) -> HD -> crayon found reversed -> NB edit of Frame 1 -> new draft -> HD. All 2026-12-01 06:27-06:53 UTC.

### Examples
| id | type | model + settings | prompt excerpt | what I saw | verdict | rule | cr |
|---|---|---|---|---|---|---|---|
| hunqWPDvqL | image, Frame 1 | NB 2.1, 1k | "One crayon only, logo readable" | [SEEN] 5 women, strong composition. Crayon tip on the left / end cap right, so the SUGAR logo reads tip-to-cap = reversed vs the packshot. Prompt never stated orientation. | WRONG | Check product orientation/logo direction against the packshot on the still, before any video credit is spent. | 50 |
| 79Q3siqJAL | image edit of Frame 1 | NB 2.1 edit, 2k 1536x2752 | flip crayon end-to-end, keep everything else | [SEEN] Crayon flipped, tip right, logo correct; everything else identical. | GOOD | One targeted edit beats a re-roll: change one thing, keep the approved rest. | 65 |
| lJa4EPpgv9 | image, Frame 2 (LD only) | NB 2.1, 1k | half-painted lips | [SEEN] 6 workers instead of 5. Feeds nothing. | IMPROVABLE | Count the crew in every keyframe. | 50 |
| yiq2KCfPW9 | image, Frame 3 | NB 2.1, 1k | crayon upright, celebration | [SEEN] 5 workers, logo orientation correct, matte red lips. | GOOD | - | 50 |
| SyCNHnIUb8 | video draft v1 | Seedance 2.5 Draft 478x856, 10 s | "[00:02-00:04] together they heave the crayon up ..." | [SEEN] Crayon flips/rotates awkwardly ~2.1 s (start frame reversed, end frame correct, so the model has to turn it); crew multiplies to ~8 around the crayon base 2.9-7.9 s, back to 5 at end. | WRONG | Start and end frames must agree on every object's orientation, or the model invents a transition. | 2000 |
| P3bAsLp42C | video HD of v1 | Seedance 2.5 1080p, 10 s | same | [SEEN] Same motion and same faults as the draft. [INFERRED] HD bought ~5 min after the draft. | WRONG | HD repeats the draft's motion. Never upgrade a draft that shows a fault. | 7900 |
| xStJKbhjfW | video draft v2 | Seedance 2.5 Draft, 10 s | same prompt, corrected first frame | [SEEN] Logo correct throughout, crew stays 5. Forewoman leaves the scissor-lift and floats beside the lips ~5.9-7.0 s; crayon snaps from angled to upright in ~0.2 s at ~7.6 s; lips fully red by ~4.6 s while the tip is touching one spot. | IMPROVABLE | Review the draft frame by frame against the prompt's own "no floating figures" line before upgrading. | 2000 |
| cpJBYcT0eP | video final HD | Seedance 2.5 1080p, 10 s | same | [SEEN] Same as draft v2 incl. floating forewoman and crayon snap. [INFERRED] HD fired ~30 s after the draft finished - not enough time to review 10 s. | IMPROVABLE | Leave a review gap between draft and HD; write down what was checked. | 7900 |

### Workflow critique
- Attempts per accepted result: 2 drafts + 2 HDs for one accepted video.
- Credits on rejected outputs: 9,900 of 20,015 (49%). The fault was visible in a 50-credit still.
- [INFERRED] The orientation clause was added to a text node after the fact but Frame 1 was fixed by image edit; fine, but the text node no longer describes what generated the frame.
- First frame is 2k, last frame 1k after the edit - mixed resolutions into one first/last pair. No visible harm in sampled frames; thin evidence.
- 500 px packshot is small for a hero product; logo held up, but there is no detail to spare.
- Style reference is someone else's AI image with a visible creator watermark; the prompt then has to fight it ("no men", "matte").
- Ten-second single shot with four timed beats and five characters: the model compressed/garbled the beats (colour floods ahead of the stroke). Two 5 s shots would give more control. This is a judgement, not tested.

### Open questions
- Was the floating forewoman seen and accepted?
- Rights to the watermarked style reference.

---

## Space 3 - Quench Rice Water Face Wash AI Video (a3431085)

### Summary
Best single asset of the review (9:16 HD: accurate label, clean rice -> water -> foam). Most expensive Space (26,860 cr) because two extra drafts with longer prompts were worse than the first, and a separate square pipeline was bought whose HD shows a visible tube scale pop that was already in its draft. The concept closely follows another brand's ad used as video reference.

### Workflow as run
Clean packshot (1096x1701) + frames and a 7 s clip of another brand's rice-water ad -> NB 2.1 1k K1/K2/K3 -> Seedance 2.5 multi-reference + video-reference drafts x3 -> HD of v1 -> K1-K3 outpainted to 1:1 (Flux) -> square draft -> square HD; plus a 4 s "Shot 2" foam wipe into a key visual. 2026-11-19 10:32-11:42 UTC.

### Examples
| id | type | model + settings | prompt excerpt | what I saw | verdict | rule | cr |
|---|---|---|---|---|---|---|---|
| dt4QHDtXSL / gOmRG4HSXO / VX7au8WMMU | images K1-K3 | NB 2.1, 1k | "tube ~1/3 of frame height" / "48%" | [SEEN] Label accurate and legible incl. "With Hyaluronic Acid and Ceramides". K1 tube ~40% of height (asked ~1/3), K3 ~60% (asked 48%). | GOOD | A clean high-res packshot gives the best label fidelity; percentages in prompts are not obeyed - fix framing by crop/outpaint. | 150 |
| O6EndpWynm | video draft v1 | Seedance 2.5 Draft, 10 s | "slow steady dolly push-in" | NOT VIEWED (its HD was). | - | - | 2040 |
| YMlIG60WeC | video HD of v1, 9:16 | Seedance 2.5 1080p, 10 s, multi-ref + video ref | ~2.2k chars, rice rain -> water crown -> foam | [SEEN] Clean rice rain, water spiral/crown, foam bed; label legible; tube stable. Crown passes in front of the logo ~5.4 s (prompt forbade); push-in ends with tube ~75% of height near the top edge. | GOOD | The shortest prompt of the three produced the accepted result. | 9180 |
| Xm9F3WSBfo | video draft v2 | Seedance 2.5 Draft | adds "SUBTLE ... NEVER larger than half the frame height" | [SEEN] Tube appears to jump left/larger/tilted ~5.65 s; ends ~55% height. | WRONG | Adding capitals and negatives did not fix framing and introduced a jump. | 2040 |
| gOmR5DZSXO | video draft v3 | Seedance 2.5 Draft | ~3.8k chars, adds rice -> rice water -> foam transformation | [SEEN] Rice pile present from frame 1 then vanishes by ~4.4 s; thick opaque ribbon covers the label ~6.9 s. Label spelling not judgeable at draft res. | WRONG | Each added beat is another thing to go wrong in 10 s. | 2040 |
| 0eUvoMcTfW (+ xSBN7rajfW, VX7fIDTMMU) | image outpaint to 1:1 | Flux outpainting | extend background | [SEEN] (0eUvoMcTfW) clean square, label intact. | GOOD | Outpaint keyframes to change aspect; do not regenerate the product. | 390 |
| lJtRNLqgv9 | video draft, 1:1 | Seedance 2.5 Draft, 10 s | ~3.5k chars, "tube never moves" | [SEEN] Dead beat ~2.9-3.8 s; tube scale pops much larger ~6.0-6.3 s, leans with the foam ribbon ~7.1 s, smaller again by ~7.9 s. | WRONG | - | 2040 |
| JNCnJ7vOq4 | video HD, 1:1 | Seedance 2.5 1080p, 10 s | same | [SEEN] Same scale pop and lean as its draft. | WRONG | Same lesson as SUGAR: the draft already showed it. | 9180 |
| 1ldPTCUr4r | video draft, Shot 2 | Seedance 2.5 Draft, 4 s | foam wipe revealing key visual | [SEEN] Foam fills frame then reveals a key visual that contains a real talent's face and a price; mid-transition the face is distorted through the foam and the price text is garbled before resolving. | IMPROVABLE / risk | Do not let a video model animate real talent or price text; do that reveal in the edit with the real KV. | 800 |

### Workflow critique
- Attempts per accepted 9:16 result: 3 drafts -> 1 HD. [INFERRED] v1 was upgraded after v2 and v3 were rejected, so 4,080 cr of drafts bought nothing; each used a longer prompt than the last.
- Square version: 390 + 2,040 + 9,180 = 11,610 cr for an HD with a visible scale pop. The Space README says the 9:16 cannot be cropped because the push-in ends too tight. [INFERRED] a wider 9:16 end frame, or generating at a ratio that survives both crops, would have avoided the second pipeline.
- README states outpaints cost "40 credits each"; the ledger says 130 each.
- Framing percentages and several negatives ("never hides the logo", "tube never moves") were not obeyed in the outputs I viewed.
- The motion concept is a close recreation of another brand's ad supplied as video reference. Originality/rights question for the owner; I make no legal judgement.
- Shot 2 node is set to 720p but the creation is a 480p draft.

### Open questions
- Is the square HD in use? If so the scale pop at ~6 s needs a decision.
- Is the talent contract clear for AI-animated likeness (the README itself raises this)?
- Is recreating the reference ad's sequence acceptable to the brand?

---

## Space 4 - Trousseau Box Skincare Video Ad (a332a622)

### Summary
Storyboard-driven 8 s, four-setup ad built from 11 image references in one Seedance generation. Product labels and the model end shot come out well. But the board bought two full HDs (6,320 each) five days apart that look near-identical in sampled frames, and the node named "(zip fixed)" is an HD of the unfixed draft: the draft that actually shows the zip opening was never upgraded. 19,350 cr total.

### Workflow as run
5 packshots + trousseau packshot + brand ad photo of the model + illustrated storyboard + 2 reference ads + brief -> NB 2.1 lookdevs (two rounds) -> prompt-generator node (LLM) -> Seedance 2.5 8 s 9:16 drafts with 11 image refs -> HD -> last frame split -> end cards (Ideogram 4.5 and one other). 2026-11-11 (round 1 and 2, HD, end cards) and 2026-11-16 (two more drafts, second HD).

Timeline [INFERRED from timestamps/lineage]: 11-11 07:01 lookdevs round 1 -> 07:07 draft 0elfZFOTfW -> 07:15-07:17 lookdevs round 2 -> 07:19 draft TdgEpu2VNR -> 07:24 HD 1lD6UOgr4r (from Tdg; not on the current board) -> 07:30 last frame 6AFeVOOiJO -> 11:54 end card bx0iFdL5Y2. 11-16 04:38 draft ksDfskK16B (prompt identical to Tdg) -> 05:40 "Zip Fix Test" draft iGqU54b3uK -> 05:44 HD JNarQgdOq4, whose lineage parent is ksDfskK16B, not iGqU54b3uK.

### Examples
| id | type | model + settings | prompt excerpt | what I saw | verdict | rule | cr |
|---|---|---|---|---|---|---|---|
| mEixmezhJQ | image, Lookdev 2 (box open, products) | NB 2.1, 1k, 7 refs | "each product reproduced exactly as shown" | [SEEN] All five products present, labels legible and plausible ("Bravocado SPF 50+ PA++++ Sunscreen Gel", "Brightening Pink Clay Mask", "Mon Cherry Moisturising Gel"); bag matches the boxy packshot. Fine print not checked against real packs. | GOOD | Lock multi-product label accuracy in a still with every packshot attached, then reference that still. | 0 (ledger) |
| xSeiamAjfW | image, round-1 lookdev | NB 2.1, 1k | same idea | [SEEN] Rounder bag, charm on the wrong side, gel label reads "Ultra Light Moisturising Gel" (different from round 2). Superseded. | IMPROVABLE | - | 50 |
| u5zUER8QLD | image, Lookdev 3 (model end slate) | NB 2.1, 1k | "same face, hair ... holding the trousseau" | [SEEN] Close match to the brand ad photo of the model; bag is the rounded shape from that photo, not the boxy packshot. | GOOD with a caveat | Two references that disagree (boxy packshot vs rounded bag in the ad photo) produce a product that changes shape between shots. Pick one. | 0 (ledger) |
| 0elfZFOTfW | video draft 1 | Seedance 2.5 Draft, 8 s | storyboard beats | [SEEN] Round-1 look: different hand skin tone, lid a different shape with handle on it, charm on the right, different background on the model shot. | WRONG (correctly rejected) | - | 1600 |
| TdgEpu2VNR | video draft 2 | Seedance 2.5 Draft, 8 s | same prompt, round-2 lookdevs | NOT VIEWED (its HD was). | - | - | 1600 |
| 1lD6UOgr4r | video HD, 11-11 | Seedance 2.5 1080p, 8 s, 11 refs | "An elegant hand ... glides the zip open in one smooth ... motion" | [SEEN] Hero -> zip close-up with hand -> lid opens -> products -> model. Charm is a solid Q letter at ~1.0 s and a plain ring at ~1.7 s. Bag looks to hover above the surface at ~6.4 s. Products and model fine at contact-sheet scale. | IMPROVABLE | - | 6320 |
| ksDfskK16B | video draft 3, 11-16 | Seedance 2.5 Draft, 8 s | text identical to draft 2 | [SEEN] Same structure; dark solid Q charm at 1.1 s becomes a silver ring by 2.3 s; light rays behind box at 5 s. | IMPROVABLE | Re-running an unchanged prompt is a re-roll, not an iteration; say which it is. | 1600 |
| iGqU54b3uK | video draft "Zip Fix Test" (named "(HD)", is Draft res) | Seedance 2.5 Draft, 8 s | adds "ZIPPER MECHANICS, shown correctly: a real two-sided toothed zipper ..." | [SEEN] Hand pinches the charm at 1.6 s and a dark open gap is visible along the zip at 2.0-2.4 s - the zip does read as opening. Rest of the clip comparable. | GOOD (as a test) | When a test fixes the fault, upgrade THAT draft. | 1600 |
| JNarQgdOq4 | video final HD, 11-16 | Seedance 2.5 1080p, 8 s, 11 refs | original "glides the zip open" wording; no zipper-mechanics paragraph | [SEEN] Full-size frame at 2.2 s: the hand pulls the charm off the left end while the zip teeth still look closed along their whole length, then a cut to the lid already lifting. Charm changes from dark solid Q (1.1 s) to silver ring (2.3 s). Light rays behind the box 4.8-5.3 s. Bag is boxy in shots 1-3 and rounded/oval in the model shot; it appears to hover at ~6.3 s. Model shot at 7.95 s is clean: face, hand and tag hold up. Product label spelling NOT checked at full size. | IMPROVABLE | Verify by lineage, not by node name, which draft an HD came from. | 6320 |
| bx0iFdL5Y2 | image, end card | Ideogram 4.5, 2k 1440x2560, refs: last frame + reference ad | add logo, offer copy, CTA | [SEEN] Copy spelled correctly ("Don't Miss This Beauty Freebie!", "Exclusive Pink Trousseau FREE", "On orders above Rs 1699", "SHOP NOW"); model and bag preserved. Built on the 11-11 HD's last frame; the 11-16 final's last frame is near-identical in composition. | GOOD | Short, exact copy on a still via a text-capable image model works; keep text out of the video model. | 80 |
| aFZljrBfSh | image, end card alt | 608x1080 | "EXCLUSIVE PINK TROUSSEAU FREE" + bow + SHOP NOW | [SEEN] Clean, correct spelling, matches the storyboard copy. Low resolution for a deliverable. | GOOD | - | 80 |

### Workflow critique
- Attempts: 4 drafts (6,400) and 2 HDs (12,640) for one deliverable. [SEEN] the two HDs differ little in sampled frames (same structure, same charm morph, same hovering bag; the later one adds light rays). The second round on 11-16 (9,520 cr) did not visibly improve the result.
- [INFERRED from lineage] The "(zip fixed)" final is an HD of draft ksDfskK16B (unchanged prompt). The zip-fix test iGqU54b3uK, which does show the zip opening, has no child. Either the wrong draft was upgraded or the name is wrong.
- Prompts for drafts 1-3 are textually identical apart from reference numbering: two of the three paid drafts changed nothing in the prompt (draft 2 changed the lookdevs; draft 3 changed nothing I can find).
- The prompt-generator's instructions say single locked-off shot, box opens by itself, no hands, no glow/god rays. The prompt actually used asks for a tight zip close-up, "an elegant hand", a return to the hero angle, a hard cut to the model and "a warm glow spills softly out" - under a header that says "static locked-off camera ... no camera movement". [SEEN] the model followed the beats (four setups, a hand, light rays), not the header. The instructions and the prompt disagree and nobody reconciled them.
- HD prompts are ~9.5-10k chars: the same prompt twice, with DIFFERENT @img numbering in each copy (copy 1: @img5 trousseau, @img6 model; copy 2: @img10 trousseau, @img9 model). [INFERRED] a wired generator prompt plus a node-stored prompt were both sent. If the generator reads both, product-to-reference mapping is ambiguous.
- Four camera setups, a hand, five labelled products and a human face in one 8 s generation is a lot to ask of one roll; each ~1-2 s beat has to be right at once. Generating per shot from the three lookdevs and cutting in an editor would let the zip shot be re-rolled alone (800-credit-class drafts instead of 1,600 + 6,320). Judgement, not tested here.
- Naming: at least five different assets share the name "Trousseau Ad - Seedance 2.5 Draft 8s 9:16 (HD)" (a 480p draft, both 1080p HDs, a frame-split still). Lookdev 1 node is set to 2k; the creation is 1k.
- The model reference is a brand ad photo of a real person and the video regenerates her likeness.

### Open questions
- Which HD is the deliverable, and was the zip-fix draft meant to be the one upgraded?
- Is the talent cleared for AI-generated likeness?
- Which bag shape is correct - boxy (packshot) or rounded (ad photo)?
- Round-2 lookdevs show 0 credits in the ledger; unclear why (free uses?).

---

## Cross-Space patterns

1. **HD repeats the draft.** In every pair I compared (SUGAR v1, SUGAR v2, Rice Water square, Trousseau ksD -> final) the HD had the same motion and the same faults as its 480p draft. Three HDs (7,900 + 9,180 + part of 6,320) were bought on drafts that already showed the fault, often within seconds to minutes of the draft finishing.
2. **Cheap stills were not checked hard enough.** The reversed crayon was visible in a 50-credit image and cost 9,900 credits downstream. Crew counts drifted (6 instead of 5) in middle frames in both mini-crew Spaces.
3. **Fixes landed where the video could not see them.** Gel texture fixed in an "LD only" frame; orientation clause added to a text node; zip fix proven in a test draft that was not the one upgraded.
4. **Longer prompts did not buy obedience.** Framing percentages, "never pink", "no floating figures", "never hides the logo", "tube never moves", "static locked-off camera" were all violated in outputs I viewed. In Rice Water the shortest prompt won; v2 and v3 added text and got worse.
5. **Conflicting inputs.** Start vs end frame disagreeing on orientation (SUGAR), packshot vs ad photo disagreeing on bag shape (Trousseau), generator instructions vs final prompt disagreeing on hands/cuts/glow (Trousseau), doubled prompts with two reference numberings (HD nodes).
6. **Reference quality tracks label quality.** The clean 1096x1701 packshot (Rice Water) and full packshot set (Trousseau lookdev 2) gave the most accurate labels. The 500 px and 700 px marketing images worked but with no margin.
7. **Third-party material as reference.** Other people's AI images (one watermarked) as style refs; another brand's ad as motion ref; real talent photos regenerated or animated. These are owner decisions on rights and brand risk.
8. **Board hygiene.** Names do not identify what an asset is ("(HD)" on drafts, "(zip fixed)" on an unfixed take), superseded assets stay wired, README credit figure wrong, node settings differ from what was generated.
9. **What worked and is worth keeping.** Keyframe-first with first/last frame (Quench Gel accepted on draft 1); targeted single-change image edit (crayon flip); outpainting keyframes for a new aspect ratio; end-card text on a still via a text-capable image model; reusing one prompt skeleton across two products.

Evidence limits: one run per technique, sampled frames only, no audio, three drafts not viewed (LwhPAj5swO, O6EndpWynm, TdgEpu2VNR). The "per-shot generation would be cheaper" and "review gap" points are my judgement from the above, not something the boards tested.

---

## Downloaded examples

All from URLs returned by creations_get. Images are the ~1024 px preview (saved with .png extension; the bytes are JPEG). Videos are the mp4 preview re-encodes (0.5-1.1 MB each).

| path | verdict |
|---|---|
| I:\VLPL\VT\SOP\team-work-assets\sugar-crayon\hunqWPDvqL.png | WRONG - Frame 1 with reversed crayon (before) |
| I:\VLPL\VT\SOP\team-work-assets\sugar-crayon\79Q3siqJAL.png | GOOD - targeted edit, crayon flipped (after) |
| I:\VLPL\VT\SOP\team-work-assets\sugar-crayon\P3bAsLp42C.mp4 | WRONG - 7,900-cr HD of the faulty draft (crayon flip, crew multiplies) |
| I:\VLPL\VT\SOP\team-work-assets\quench-gel\UPEiZIPwny.png | WRONG - gel as clear jelly (before) |
| I:\VLPL\VT\SOP\team-work-assets\quench-gel\O6H20Urynm.png | IMPROVABLE - texture fixed, but 6 crew and frame feeds nothing (after) |
| I:\VLPL\VT\SOP\team-work-assets\rice-water\YMlIG60WeC.mp4 | GOOD - 9:16 HD, best asset |
| I:\VLPL\VT\SOP\team-work-assets\rice-water\JNCnJ7vOq4.mp4 | WRONG - square HD with tube scale pop ~6 s |
| I:\VLPL\VT\SOP\team-work-assets\trousseau\JNarQgdOq4.mp4 | IMPROVABLE - "(zip fixed)" final; zip does not visibly open, charm morphs, bag shape changes |
