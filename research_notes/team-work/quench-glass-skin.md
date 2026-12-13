# Quench - Glass Skin Serum Video Ad: review of the real Magnific work

Reviewed 2026-12-12, read-only (nothing generated, edited, tagged or moved; 0 credits spent).
Project reference `7be8e94e-dee2-48d4-93d7-9ac487bd4bea`. Related unfiled Space `a368f9db-ff7e-4558-b166-d179373f7c10` ("Quench - Snail Mucin Serum swirl").

Legend: **[SEEN]** = observed by viewing the image / video frames. **[META]** = read from metadata, lineage or board. **[INFERRED]** = my reading of why; not proven.

## Summary

1. The project folder holds only 8 items: 4 uploaded 500 px marketing stills of the Cherry Blossom Glass Skin Serum and their 4 Magnific upscales. There is no video, no generated image and no Space filed in it, despite the name "Video Ad".
2. The only actual video work found is in the unfiled Space, and it is for a different SKU (96% Snail Mucin Collagen Boost Serum): 3 snail-shaped gel stills, 2 Seedance 2.5 drafts and 1 finalized 1080p clip.
3. Everything was made on 2026-12-08 between 06:13 and 07:20 UTC. Total charged: 9,445 credits (630 in the project, 8,815 in the Space).
4. The finalized clip (`ksIDN2816B`) has an accurate bottle and fully legible label, but still misses the framing brief it was regenerated for (headline space at top) and has an abrupt scale jump mid-transformation.
5. The sample is very small (1 shot, 2 attempts, 1 finalize). It supports a few concrete rules but is too thin for attempt-rate or model-choice conclusions.

## Workflow as actually run

Project folder (Glass Skin Serum) [META]:
- 06:13:31-06:13:34 - 4 stills uploaded (3 at 500x500, 1 at 675x1200). Names follow a pattern: `Quench_GSS_<subject>[_clean]`.
- 06:13:43-06:13:48 - each one upscaled once with Magnific v2 (sublime), 4x for the 500 px images (to 2000x2000, 180 credits each) and 2x for the 675x1200 one (to 1350x2400, 90 credits). No prompt, no second attempt, no settings variation.
- Nothing downstream: none of the 8 items is a parent of any generation I could find. Whether they were meant as video references is unknown.

Unfiled Space (Snail Mucin) [META, from lineage + board connections]:
1. 06:50:59-06:51:01 - uploads: product packshot `u5Dzo2xQLD` (1500 px), serum texture blob `huW3D6bvqL`, a frame from a competitor-style reference clip `UPQtK81wny`.
2. 06:51:15-16 - GPT 2.6 (2k, quality medium, 9:16), one prompt, 3 seeds in a batch, refs = texture + puddle frame: `IfzNTW3tvE`, `xSheuCMjfW`, `UPQtKbPwny`. `IfzNTW3tvE` was chosen as the opening frame.
3. 06:52:17 - reference clip uploaded: `rgmpuIFxtc` (5 s, 720x1280, another brand's serum puddle turning into a bottle).
4. 06:53:58 - Seedance 2.5, Draft (480x854), 7 s, 9:16, no music. Refs: @Image1 = snail still, @Image2 = packshot (typed "product"), @Video1 = reference clip. Result `0ePl2f4TfW`.
5. 07:17:28 - same model/settings/refs, prompt edited only for framing. Result `4Rku0Ox9Aa`.
6. 07:19:48 - draft `4Rku0Ox9Aa` finalized to 1080p: `ksIDN2816B` (lineage `sourceCreationId: 4Rku0Ox9Aa`, same draftId).
7. No edit, upscale, grade or sound step after that. No approval tags or comments on anything.

Other facts [META]: uploads and the image generations carry `platform/source: mcp`, i.e. they were driven through a connector/agent rather than typed in the web UI. The board contains a text node pointing to "video_prompt_snail_to_bottle.md in the project folder"; I did not find that file on Magnific.

## Inventory

| Where | Type | Count | Model / tool | Credits |
|---|---|---|---|---|
| Project | Image upload | 4 | upload | 0 |
| Project | Image upscale | 4 | Magnific v2 (sublime), 3 at 4x, 1 at 2x | 630 |
| Project | Video / generated image / Space | 0 | - | - |
| Space | Image upload | 3 | upload | 0 |
| Space | Video upload | 1 | upload (reference clip) | 0 |
| Space | Generated image | 3 | GPT 2.6, 2k, medium, 9:16 | 405 |
| Space | Video draft | 2 | Seedance 2.5, Draft 480p, 7 s | 2,880 |
| Space | Video final | 1 | Seedance 2.5, 1080p, 7 s (finalize of draft) | 5,530 |
| **Total** | | **18 creations** | | **9,445** |

Board: 1 page, 20 nodes (12 creation nodes, 5 image-generator, 2 video-generator, 1 text), 13 connections. The 5 image-generator nodes resolve to only 3 unique creations (three nodes all point at `IfzNTW3tvE`).
Date range: 2026-12-08 06:13:31 to 07:20:52 UTC (about 67 minutes).

## Examples

All 18 creations were viewed. Images at 512 px, or 1024 px where label text mattered; videos as 16-frame contact sheets plus full-size frames and a dense pass on 3.3-4.5 s for the final.

| # | Creation id | Type | Model + settings | Date (UTC) | Prompt excerpt | What I saw [SEEN] | Verdict | Reusable rule | Credits |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `ksIDN2816B` | Video, final | Seedance 2.5, 1080p, 7 s, 9:16, 24 fps, refs: start image + product + motion video | 12-08 07:19 | "The bottle must match @Image2 exactly: shape, proportions, black dropper, label layout, colours and the 'Quench' logo. Do not redesign or invent label text." | Hold frame (6.6 s): dome bottle, black collar + bulb, teal leaf panel, and every label line reads correctly ("Quench / MADE IN KOREA / 96% Snail Mucin Collagen Boost Serum / With Niacinamide and Hyaluronic Acid / Hydrates, repairs and rejuvenates skin / 30 ml"). No flicker in the 5-7 s hold. | GOOD (product fidelity) | A clean, high-res packshot passed as a "product" reference plus a locked-off hold gives a legible label at 1080p; judge label text only at final resolution. | 5,530 |
| 2 | `ksIDN2816B` | same | same | same | "bottle height about 55% of the frame, dropper bulb tip no higher than 30% down from the top edge ... top 30% of the frame stays empty" | Dropper tip sits about 18% down from the top; bottle is about 65% of frame height. The top 30% is not empty. | WRONG (vs its own brief) | Percent-of-frame instructions in text were not obeyed; if a headline zone matters, enforce it with a start/end frame or by reframing in the edit, not with numbers in the prompt. | (same) |
| 3 | `ksIDN2816B` | same | same | same | "One continuous take, no cuts. Smooth, stabilised camera." | Between 3.83 s and 3.97 s the bottle drops sharply in scale and the label begins in the same step; it reads as a pop. I sampled at ~0.15 s spacing, so I cannot say if it is a hard cut or a very fast pull-back. Also: the black cap wipes on diagonally over a glass dropper (3.5-3.7 s) and the snail's eye stalks simply vanish by 1.5 s rather than flowing in. | IMPROVABLE | Asking one take to go overhead, tilt, push in, then pull back in 2 s invites a jump; give the transformation one camera move, or cut on purpose. | (same) |
| 4 | `4Rku0Ox9Aa` | Video, draft v2 | Seedance 2.5, Draft 480x854, 7 s | 12-08 07:17 | "finished Quench bottle centred in the LOWER 70% of the frame ... same small, low framing" | Frame-for-frame the same clip as #1 at lower resolution: same framing miss and same scale pop are already visible in the draft. Label lines are recognisable but soft. | IMPROVABLE | Check the draft against the one thing you changed before paying to finalize; here the framing fix had not landed and that was visible at 480p. | 1,440 |
| 5 | `0ePl2f4TfW` | Video, draft v1 | Seedance 2.5, Draft 480x854, 7 s | 12-08 06:53 | "EYE-LEVEL front / 50mm / settling / finished Quench bottle centred, label facing camera ... Keep empty space at the top of the frame for a headline added later." | Bottle fills the frame: tip about 13% from the top, height about 71%. Label at 6.6 s reads "MADE IN ROREA" and a garbled "Niacinamide" line; a dark teardrop icon that is not on the real label appears on it. Bottle forms with an open threaded neck and the dropper pops on afterwards. Background drifts from even blue to a white-to-deep-blue gradient. | WRONG | "Keep empty space at the top" as a single sentence was ignored; and never read label accuracy off a 480p draft (some of this garble may be resolution, some invention: the teardrop icon is invention). | 1,440 |
| 6 | v1 `0ePl2f4TfW` -> v2 `4Rku0Ox9Aa` | Iteration pair | identical model, refs, duration, resolution | 06:53 -> 07:17 | Added: "pulled back", "LOWER 70%", "bottle height about 55%", "tip no higher than 30%", plus the same idea repeated in 07 CONTINUITY and 08 NEGATIVE | Framing moved only from ~13%/71% to ~18%/65%. The transformation itself changed a lot (glass dropper now grows out of the gel; label forms earlier and cleaner). | IMPROVABLE | A prompt-only regeneration re-rolls the whole clip; you cannot change one property and keep the rest. Stating the same constraint three times bought about 5 points of framing. | 1,440 for the retry |
| 7 | `IfzNTW3tvE` | Image (opening frame) | GPT 2.6, 2k (1520x2688), quality medium, seed 902346, refs: texture + puddle frame | 12-08 06:51 | "poured so its outline forms a cute, clean snail silhouette: a round spiral shell on the right ... two small eye stalks ending in round droplets" | Clear blue-tinted gel snail, readable spiral, bubbles, stray droplets, tail drip, even soft-blue ground, no text. Snail sits mid-frame with empty space above. Matches the prompt closely. | GOOD | A concrete shape description plus a real texture reference and a composition reference gave a usable hero still on the first batch. | 135 |
| 8 | `xSheuCMjfW`, `UPQtKbPwny` | Image variants | same, seeds 915863 / 855170 | 12-08 06:51 | (same prompt) | Both are near-duplicates of #7: same pose, same layout, only the big bubble and droplets move. | IMPROVABLE | Three seeds of a tightly specified prompt gave one idea three times; vary the prompt (pose, angle, thickness) if you want real options, otherwise run one. | 270 |
| 9 | `IfzNTW3tvE` prompt vs refs | Prompt hygiene | - | - | "exactly like the texture of the second reference ... like the third reference" | [META] Only two references were attached (img1 = texture, img2 = puddle frame). The prompt's numbering is off by one. Output was fine anyway. | IMPROVABLE | Number references in the prompt exactly as attached; an off-by-one that happens to work once will not always. | - |
| 10 | `rgmpuIFxtc` | Reference video (upload) | 5 s, 720x1280, 30 fps | 12-08 06:52 | "@Video1 motion only ... Do NOT copy its bottle, label, text overlays or colours." | Another brand's ad with burnt-in "NEW SERUM / NAD + ACIDO HIALURONICO" captions; puddle rises into a frosted bottle with a white dropper. None of its text, bottle or white dropper leaked into either Seedance output. | GOOD | A motion-only video reference with an explicit "do not copy" list worked: the timing carried over, the foreign branding did not. Still check rights before using someone else's ad as a reference. | 0 |
| 11 | `u5Dzo2xQLD` | Product reference (upload) | 1500x1500 packshot on white | 12-08 06:50 | - | Sharp front-on packshot, all label copy legible. | GOOD | Start from the cleanest front-on packshot available; this is the single input that made #1 work. | 0 |
| 12 | `IfzN1yetvE` (from `1ltDNZ4r4r`) | Upscale pair | Magnific v2 sublime, 4x, 500 -> 2000 px | 12-08 06:13 | (none) | Bottle, cap and blossoms are crisper. The small line under the logo reads "MADE IN KOREA" in the source but looks like "HADE IN KOREA" in the upscale at the 1024 px preview. Larger label lines are intact. | IMPROVABLE | A 4x upscale of a 500 px image re-draws small type; zoom on the smallest text line before using an upscale as a product reference. (Not checked at full 2000 px.) | 180 |
| 13 | `P3KCTvP42C` (from `rgmp62axtc`) | Upscale pair | same, 4x | 12-08 06:13 | (none) | Face identity, eyes, lips and nails held. Skin gained visible pore/grain texture that the smooth source did not have. A soft smudge beside the ear (present in the source, looks like a retouched-out earring) is preserved, not fixed. | IMPROVABLE | Upscaling adds texture and keeps source retouch damage; for a "glass skin" claim decide whether added pores are wanted, and fix source defects before upscaling. | 180 |
| 14 | `8aG9k4QIrU` (from `SyuIG0XUb8`) | Upscale pair | same, 4x | 12-08 06:13 | (none) | Ingredient graphic with baked-in copy ("CHERRY BLOSSOM", "PANTHENOL", "HYALURONIC ACID" + body text). Headline and body copy stayed correct and sharper; gel and bottle look clean. | GOOD (as an upscale) | Large, high-contrast baked text survives a 4x upscale. But a still with baked copy is a poor video reference. | 180 |
| 15 | `aF0ZsZgfSh` (from `1ltDNAOr4r`) | Upscale pair | same, 2x, 675x1200 -> 1350x2400 | 12-08 06:13 | (none) | Before/after split with baked "DRY SKIN OFF / GLASS SKIN ON" UI. Overlay text is intact. The flaky "dry" half looks more cracked than the source. The tiny bottle's label is unreadable in both source and upscale. | IMPROVABLE | Upscaling exaggerates texture in a claims image; a before/after must not be altered by a tool after the fact. | 90 |
| 16 | Board text node "Video prompt - snail to bottle" | Board hygiene | - | - | "@Video1 = ...ref_serum_puddle_frame... reference clip, motion only" | [META] The note names the still frame as @Video1, while the generator nodes are wired to the real clip `rgmpuIFxtc`. The v1 generator node is set to 720p but its output `0ePl2f4TfW` is a 480p Draft. | IMPROVABLE | Board notes and node settings drifted from what was actually run; trust lineage, and update the note when the wiring changes. | - |

Not viewed / not checked: audio of any clip (prompt asks for foley, `withSoundEffects` is false; I did not listen), the 2000 px full-resolution upscales (previews only), frame-by-frame motion (sampled stills only, so subtle flicker or warping between samples could be missed). No hands or faces appear in the video work; the only face is the still in #13.

## Is the workflow itself sound?

Judged on method, not on any one prompt. Evidence is thin throughout: one shot, two drafts, one finalize.

1. **The project and the work do not line up.** Evidence: project "Glass Skin Serum Video Ad" = 8 stills, 0 videos, 0 Spaces (`spaces_list` returned none); the only video work is for the Snail Mucin SKU in a Space with no project. Either the Glass Skin video was never started on Magnific, was made elsewhere, or was filed somewhere I was not pointed to. Better method: one project per deliverable, Space filed in it, outputs saved to it. I cannot tell which of the three explanations is true.

2. **Upscaling low-res marketing stills as the first step.** Evidence: `IfzN1yetvE`, `P3KCTvP42C`, `8aG9k4QIrU`, `aF0ZsZgfSh` - 630 credits, all within 20 seconds of upload, none used downstream. Sources are 500 px web images, two with baked-in copy. The upscale changed small label type (#12) and skin texture (#13, #15). Better: get the original packshot / layered artwork from the brand (as was done for Snail Mucin with the 1500 px `u5Dzo2xQLD`), and upscale only an asset that already has a job to do. Whether these four were waste depends on an intended use I cannot see.

3. **Finalizing before the look was locked.** Evidence: v2 draft `4Rku0Ox9Aa` already showed the framing miss and the scale pop, and it was finalized 2 min 20 s later for 5,530 credits (59% of all credits spent). Drafts cost 1,440 each, so one more draft was about a quarter of the price of the finalize. Better: write down 3-4 pass/fail checks for the shot (framing, label, continuity, background) and finalize only a draft that passes all of them. Caveat: I do not know whether the team accepted `ksIDN2816B`; if the headline zone was dropped as a requirement, the finalize was reasonable.

4. **Using prompt text to control composition.** Evidence: v1 -> v2 added the framing rule in three places; measured result moved from ~13%/71% to ~18%/65% against a 30%/55% target (#6). Better: control framing with inputs, e.g. an end frame composed with the bottle small and low (first/last-frame mode), or generate slightly wide and reframe/scale in the edit, or generate on a taller canvas. Evidence is one pair only; a third attempt might have landed.

5. **Long structured prompt (about 3,500 characters, 10 sections) with several asks competing.** Evidence: section 09 ranks product accuracy first and the model delivered that; items lower in the list (single continuous take, droplets drawn into the bottle, background and light unchanged) were only partly met in both attempts (#3, #5). Constraints are repeated in 05, 07 and 08. I cannot show that a shorter prompt would have done better: there is no short-prompt control. Honest reading: the structure did not hurt product fidelity, and repetition did not buy compliance.

6. **One 7 s clip asked to do too much.** Evidence: snail wobble, collapse, rise, glass forming, cap forming, label wipe, tilt from overhead to eye level, push in, pull back and a 2 s hold. The weak moments are exactly the joins (1.5 s stalks vanish, 3.5-4.0 s cap wipe + scale pop). Better: two generations with a planned cut or match-cut (gel collapse/rise, then bottle settle), or first-frame = snail still and last-frame = a composed packshot frame so the model only interpolates. Inferred, not tested here.

7. **Model choice.** Seedance 2.5 with image + product + video references produced an accurate label at 1080p (#1), so there is no evidence it was the wrong model. No other model was tried, so there is also no evidence it was the best one. GPT 2.6 for the opening still worked first time (#7). Too thin to judge further.

8. **Attempts per accepted output.** Video: 2 drafts for 1 finalized clip; 1,440 credits (the v1 draft) went to a rejected output, 15% of the total. Images: 3 generated, 1 used; 270 credits on near-identical unused variants (#8). These ratios are fine in isolation. The larger cost risk is point 3, not the retry count.

9. **Missing references.** There was no end-frame / composition reference for the final packshot framing, which is the property that failed twice. The image prompt refers to a "third reference" that was not attached (#9). The bottle packshot is front-on only; nothing covers the side text column, and the outputs show only a partial side column. Better: add a composed end frame and, if the bottle turns, a second angle.

10. **Real footage vs generation.** A gel snail turning into a bottle cannot be shot practically, so generation is a sensible choice for the transformation. The last 2 s (static bottle on blue, the part where label accuracy matters most) is a plain packshot; compositing the real packshot or a real product plate over the generated hold would remove the label risk entirely. Not tried here; it is a suggestion, not a finding.

11. **Naming and versioning.** Uploads are named well (`Quench_GSS_*`, `01_quench_snail_mucin_bottle`, `ref_*`). Generated outputs are not: all three videos are called "Product: Quench 96% Snail Mucin Collagen Boost Serum" and all three stills "Top-down product photo"; the two drafts are told apart only by id and timestamp. No tags, review status, likes or comments mark which output was accepted. Better: rename on accept (`QSM_snail-to-bottle_v02_final`), mark rejected drafts, file the Space in the project.

12. **Third-party reference clip.** `rgmpuIFxtc` and `UPQtK81wny` are another brand's ad with its captions. Nothing leaked into the output (#10), but using a competitor's ad as a motion reference is a rights/brand question for the team, not something I can settle from the files.

13. **Drafts expire.** [META] Both drafts carry `draftHdDeadline` 2026-12-22 (06:54 and 07:17 UTC). After that a draft cannot be finalized and would have to be regenerated. Relevant only if v1 or v2 is still wanted in HD.

## Patterns

- What worked was input quality: clean packshot as product reference, real texture reference, motion-only video reference with an explicit do-not-copy list (#1, #7, #10, #11).
- What failed was controlling layout with words: one sentence (v1) and then three numeric restatements (v2) both missed the headline zone (#2, #5, #6).
- A prompt-only retry re-rolled the whole clip rather than adjusting one property (#6).
- Draft resolution is good enough to judge framing, motion and continuity, and not good enough to judge label text (#4, #5 vs #1).
- Upscaling re-draws fine detail: small type, skin texture, flaky-skin "before" (#12, #13, #15).
- The expensive step (finalize, 59% of spend) came 2 minutes after a draft that visibly missed the reason for the retry.
- Records drifted: project name vs content, board note vs wiring, node setting vs output, prompt reference numbers vs attachments (#9, #16, workflow point 1).

## Open questions for the team

1. Where is the Glass Skin Serum video work? Was it made outside Magnific, in another project, or not started?
2. What were the four Glass Skin upscales for (video references, deliverables, a test)? Were any used?
3. Is the Snail Mucin Space part of this job or a separate one that should have its own project?
4. Was `ksIDN2816B` accepted and delivered? Was the headline zone at the top still a requirement, and if so how was it solved (reframe in edit, smaller type, something else)?
5. Was the scale pop around 3.8-4.0 s noticed, and was it cut around in the edit?
6. Was any sound added afterwards? (`withSoundEffects` is false on the final; I did not listen to the audio track.)
7. Who drove the uploads and image generations through the connector (`source: mcp`), and is that the team's normal route?
8. Is there clearance to use the other brand's clip `rgmpuIFxtc` as a motion reference?
9. Does `video_prompt_snail_to_bottle.md` exist somewhere, and is it the version actually used?
10. Do you still want v1 or v2 in HD? The draft finalize window closes 2026-12-22.
