# AOF Stick - Video Ad: review of the Magnific project

Project reference: 0780d773-a191-42bc-a945-2ed073d61d96. Reviewed 2026-12-12, read-only (no generations, no credits spent by this review).

## Summary

1. The project holds only 9 still images and no videos, no Spaces/boards, no comments, no tags. Despite the name "Video Ad", there is no video work here to judge.
2. Everything was made in one 65-second burst on 2026-12-01 (05:44:23 to 05:45:28 UTC): 1 uploaded packshot, 1 upscale, 4 generated foundation swatches, 3 background removals.
3. It is an asset-prep run (clean packshot cutout + swatch elements for compositing), not a shot-generation run. Total charged: 729 credits.
4. Output quality of what exists is good: label text survived the upscale, swatches match the brief. No clear failure was observed.
5. There are no iteration chains (no prompt/model/setting was changed and re-run), so "what went wrong" evidence is thin; the main findings are about method and cost, not broken outputs.

## Workflow as actually run

Observed from metadata, timestamps, reference fields and matching seeds (no board exists to confirm intent):

1. Upload packshot `Tdy8MMQVNR` (500x500 PNG, `AOF_Stick_packshot.png`, upload metadata says platform "mcp", i.e. uploaded through a connector, not the web UI).
2. Upscale it 4x with Magnific v2 (sublime) -> `3zxcZcwREY` (2000x2000), 10 s after upload.
3. Generate swatches with GPT 2.6 at 2K, 1:1, using the original 500 px upload as the image reference (not the upscale): two prompts, two seeds each, all four launched within 3 s.
   - Prompt A "single round swatch ... warm tan beige shade matching the foundation in the reference" -> `iGrWR0x3uK`, `gOf9U6sSXO`
   - Prompt B "large circular swirl of light beige ... lighter and paler than the reference foundation shade" -> `KLBS1Jekqp`, `Cq0kujoEEy`
4. Remove background on three picks, about 47 s later:
   - `bxdlKIt5Y2` from the upscaled packshot (same family, 2000x2000)
   - `O6HZP1Synm` from `iGrWR0x3uK` (same seed 689109)
   - `hunqaMpvqL` from `Cq0kujoEEy` (same seed 520811)

Not present: character/product sheets, look frames, any video model, any edit or video upscale. The lineage tool returned no edges for the upload, so parent/child links above are inferred from family ids, seeds, dimensions and the `references` field, not from a lineage graph.

Inferred (not observed): the cutouts were meant for compositing in an editor outside Magnific (motion graphics / end card). The speed and the "mcp" platform tag suggest a scripted or agent-driven run rather than hand work in the UI; only the upload is explicitly tagged that way.

## Inventory

| Type | Count | Model / tool | Credits each | Credits total |
|---|---|---|---|---|
| Upload (image) | 1 | upload | 0 | 0 |
| Image upscale | 1 | Magnific v2 (sublime), 4x | 180 | 180 |
| Text-to-image with image reference | 4 | GPT 2.6, 2K, 2048x2048 | 135 | 540 |
| Background removal | 3 | Remove Background | 3 | 9 |
| Video | 0 | - | - | 0 |
| Audio | 0 | - | - | 0 |
| Spaces / boards | 0 | - | - | - |
| **Total** | **9** | | | **729** |

Date range: 2026-12-01 05:44:23 to 05:45:28 UTC (single session). Credits are from `creations_cost` (net of refunds) and match the per-item metadata.

## Examples

All nine assets were viewed. Packshot images viewed at 1024 px, swatches at 512 px; none at full resolution, so fine edge/alpha quality is not confirmed.

| Id | Type | Model + settings | Date | Prompt excerpt | What I saw | Verdict | Reusable rule | Credits |
|---|---|---|---|---|---|---|---|---|
| `Tdy8MMQVNR` | Upload | 500x500 PNG | 2026-12-01 | (filename only) | Black stick, vertical "SUGAR" wordmark + round logo, tan bullet on top, brush at base, S-shaped tan swoosh behind, soft floor shadow, white background. Small and slightly soft. | IMPROVABLE | Start from the brand's original high-res packshot; a 500 px web image is a weak master for a video ad. | 0 |
| `3zxcZcwREY` | Upscale | Magnific v2 (sublime), 4x -> 2000x2000 | 2026-12-01 | none | Wordmark "SUGAR" and logo are crisp and correctly spelled, product shape unchanged, swoosh texture and brush bristles sharper, no invented detail visible at 1024 px. | GOOD | A precision upscaler kept label text intact here; always re-read the label after any upscale. | 180 |
| `bxdlKIt5Y2` | Background removal | Remove Background, 2000x2000 | 2026-12-01 | none | Clean cutout, but the swoosh is kept attached to the stick; floor shadow is gone. Product alone is not isolated. | IMPROVABLE | Decide what the "subject" is before cutting out: if the stick must move separately from the swoosh, the swoosh has to be removed or masked, not kept. | 3 |
| `iGrWR0x3uK` | Image gen | GPT 2.6, 2K, 1:1, seed 689109, ref = packshot | 2026-12-01 | "A single round swatch of foundation cream, thick creamy smear with visible brush-stroke texture and soft feathered dry-brush edges, warm tan beige shade matching the foundation in the reference..." | Round tan smear, believable creamy ridges, feathered dry-brush edge along the bottom, pure white background, no product or text. Shade looks close to the packshot bullet by eye. | GOOD | Short prompt that names shape, texture, edge, shade source, view, background and exclusions gets a usable element first try. | 135 |
| `gOf9U6sSXO` | Image gen | same, seed 569098 | 2026-12-01 | same as above | Same quality and shade, different stroke pattern. Equally usable; was not taken forward. | GOOD (unused) | Two seeds per prompt is a reasonable cap for simple elements; more would be waste. | 135 |
| `Cq0kujoEEy` | Image gen | GPT 2.6, 2K, 1:1, seed 520811, ref = packshot | 2026-12-01 | "A large circular swirl of light beige foundation cream forming a soft round disc, sweeping circular brushstroke texture with feathered dry-brush edges, lighter and paler than the reference foundation shade..." | Clean pale beige disc with a spiral, near-circular outline, feathered rim, white background. Paler than the product as asked. | GOOD | Relative colour instructions ("paler than the reference") worked with an image reference. | 135 |
| `KLBS1Jekqp` | Image gen | same, seed 65339 | 2026-12-01 | same as above | Same spiral idea but softer, hazier rim with small pale gaps inside the disc and a less even outline. Not taken forward. | IMPROVABLE | Very soft, feathered edges on white are the hardest thing to cut out later; prefer the variant with the cleaner rim. | 135 |
| `O6HZP1Synm` | Background removal | Remove Background, 2048x2048 | 2026-12-01 | none | Looks identical to its source at 512 px on a white viewer; feathered edge appears preserved. Alpha fringe could not be judged on a white preview. | IMPROVABLE (unverified) | Check every cutout over a dark and a coloured background before using it; white-on-white previews hide halos. | 3 |
| `hunqaMpvqL` | Background removal | Remove Background, 2048x2048 | 2026-12-01 | none | Same as above: outline preserved, pale beige on white, edge quality not verifiable at this size. | IMPROVABLE (unverified) | Pale subjects on white are high-risk for background removal; generate on a contrasting flat colour instead. | 3 |

No asset earned a WRONG verdict. Nothing observed was broken, misspelled, warped or off-brief.

## Patterns

Observed:
- Label fidelity was protected by never asking a generative model to redraw the product: the real packshot was upscaled and cut out, and only label-free elements (swatches) were generated.
- Prompts were short (about 45 words), concrete, and ended with explicit exclusions ("no product, no text"). All four outputs obeyed them.
- Batch of 2 seeds per prompt, one picked per prompt. No re-rolls.
- Image reference was used for colour matching and it worked by eye.

Inferred:
- Elements were generated on pure white and then background-removed, which suggests compositing outside Magnific.
- The selected items (`iGrWR0x3uK`, `Cq0kujoEEy`) were chosen within about 47 s, so the pick was fast and possibly automatic.

Not present, so no lesson can be drawn from this project about them: video models, motion prompts, hands, faces, character consistency, flicker, lighting continuity, video upscaling.

## Is the workflow itself sound?

Evidence is thin: 9 assets, one session, no retries, no video. What can be said:

1. **Low-res master.** The whole chain starts from a 500x500 packshot (`Tdy8MMQVNR`) and spends 180 credits (25% of the project) upscaling it (`3zxcZcwREY`). The upscale looks faithful, but 2000 px is still small for a full-frame product shot in a 1080p/4K ad, and an upscaler can only guess at detail. Better method: obtain the brand's original print/e-commerce master first; upscale only as a fallback, and verify the label at 100%.
2. **Final resolution before the look was locked.** All four swatches were generated at 2K, 135 credits each (540 credits, 74% of the project), before any choice was made. Two of the four (`gOf9U6sSXO`, `KLBS1Jekqp`, 270 credits, 37% of project spend) were not taken forward. Better method: explore at the lowest resolution or a cheaper model, then render only the chosen variant at final size. Caveat: I did not check what a lower-resolution GPT 2.6 render would cost, so the saving is not quantified.
3. **Attempts per accepted asset.** 2 attempts per accepted swatch (4 generated, 2 used); 1 attempt for the upscale and each cutout. That is efficient. No sign of prompt-fighting or over-long prompts.
4. **Generating on white, then removing white.** Pale beige with feathered edges on a pure white background is a worst case for background removal (`O6HZP1Synm`, `hunqaMpvqL`). I could not see a defect at preview size, but could not rule one out either. Better method: generate on a flat contrasting colour, or request a transparent background directly if the model supports it, then check over dark.
5. **Reference choice.** The swatches referenced the 500 px upload although the upscale already existed 2 s earlier. For colour matching this is harmless; noted only because references should normally point at the best master.
6. **Model choice.** A general image model for simple texture elements gave good results first try, so no evidence it was the wrong model. Whether a cheaper model would have done the same job is untested here.
7. **Real asset vs generated.** The swatches are invented textures and, for prompt B, an invented shade ("lighter and paler than the reference"). In a cosmetics ad a swatch can read as a shade claim. Photographing a real swatch of the real product would be safer for shade accuracy. Whether this matters depends on how the swatch is used; unknown from the project.
8. **Naming and versioning.** Names are the upload filename or the first words of the prompt: three different assets are all called "AOF_Stick_packshot", and the two seeds of each prompt share one name. No tags, review status, likes or comments mark which were selected; the selection had to be reverse-engineered from seeds. Better method: name by role and version (e.g. packshot_master, packshot_cutout_v1, swatch_tan_v1_pick) and mark picks with a status or tag.
9. **No record of the downstream work.** A project called "Video Ad" contains no video, no board and no brief. Either the video was made elsewhere or it was not made. This cannot be judged; it is a traceability gap, not a quality failure.
10. **Text/image-to-video vs real footage, prompt length vs model, wrong video model:** no evidence at all in this project. Cannot judge.

## Open questions for the team

1. Where is the actual video work for this ad (another project, another tool, an editor)? This project has only stills.
2. The project is named "AOF Stick" but the packshot label reads "SUGAR". Is this the right product and file?
3. Is a higher-resolution original packshot available from the brand?
4. Was the swoosh meant to stay attached to the stick in the cutout `bxdlKIt5Y2`?
5. Is the paler swirl (`Cq0kujoEEy`) meant to represent a real shade, and has the brand approved generated swatches standing in for real product?
6. Were the cutouts checked over a dark background, and did the feathered edges survive?
7. Was this run made by a person in the UI or by an automated/agent workflow? Who picked the two swatches, and on what criteria?
8. Why 2K for all four swatches before picking?
