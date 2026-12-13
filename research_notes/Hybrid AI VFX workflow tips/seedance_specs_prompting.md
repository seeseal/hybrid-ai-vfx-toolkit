# Seedance 2.5 / Seedream 5.0 Pro / Nano Banana 2: specs, limits and prompting for footage-to-new-environment/lighting work (as of Dec 12, 2026)

Source note: "Higgsfield MCP (live)" means data I read directly from Higgsfield's connector in this session on 2026-12-12 (models_explore `get seedance_2_5` and `estimate_video_cost` quotes, plus image model search). These are live platform values, not marketing copy, but they can change. BytePlus ModelArk docs are the official ByteDance API docs.

## 1. Seedance 2.5 input limits, resolutions, durations, reference tagging

### Takeaway
Seedance 2.5 (released Jul 31, 2026) takes up to 30 images + 10 videos + 10 audio clips (50 total) per request. Reference video and audio can be up to 30 s combined. Each clip runs 2–30 s, or 4–30 s for edit mode. Videos must be mp4/mov at 24–60 fps and at most 200 MB. Output is 4–30 s at 480p/720p (8-bit) or 1080p/4K (10-bit HEVC). Tag references in the prompt as `@Image 1`, `@Video 1`, `@Audio 1`. On the official API, reference images/videos with real human faces cannot be uploaded directly. That matters a lot when the source is live-action footage.

### Cited Findings
**Release / model IDs**
- ByteDance Seed announced Seedance 2.5 on Jul 31, 2026, with 30 s per generation (2.0 was 15 s), multi-round extension, "up to 30 images, 10 video clips, and 10 audio clips," clay-render-based lighting ("lighting that follows light direction, color temperature, intensity, and shadow projection"), timestamp-level editing, green-screen, camera-perspective and reference-based editing. — [ByteDance Seed blog](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)
- Official known limitations: physical plausibility of complex motion still needs work, and scene stability is weaker when multiple subjects interact. — [ByteDance Seed blog](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)
- API model IDs: `dreamina-seedance-2-5-260628` (standard) and `dreamina-seedance-2-5-flash-261115` (Flash). — [BytePlus ModelArk Seedance 2.5 docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)

**Reference count limits (per request)**
- Seedance 2.5: 30 images / 10 videos / 10 audio / 50 total. 2.5 Flash: 10 / 5 / 5 / 20 total. 2.0 series (older): 9 / 3 / 3 / 15 total. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Total reference audio/video duration is up to 30 s on 2.5 (15 s on 2.0). — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- On 2.5, audio-only references are allowed. 2.0 needed an image or video alongside audio. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Higgsfield's implementation exposes the same caps: `image_references` max 30 (shared with `start_image` + `end_image`), `video_references` max 10, `audio_references` max 10. — Higgsfield MCP (live), models_explore `seedance_2_5`
- Higgsfield's guide recommends 1–8 distinct subjects in images, 1–5 subject videos of 5–10 s each, and for video editing a source video under 20 s with 1–5 reference images. It warns that "Stability may decrease as the number of materials grows." — [Higgsfield Seedance 2.5 Prompt Guide](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)

**Reference video specs (official API)**
- Formats: mp4 or mov. Codecs: H.264/AVC or H.265/HEVC. Audio: AAC/MP3 (mp4), and mov also accepts PCM. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Duration: 2–30 s per video for reference use, 4–30 s for editing, 30 s total across all videos. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Resolution: 480p–4K accepted. Width/height 300–6000 px. Aspect ratio between 0.4 and 2.5. Total pixels 407,696 (614×664) to 8,847,360 (4096×2160). Frame rate 24–60 fps. Max 200 MB per video. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Reference images: jpeg/png/webp/bmp/tiff/gif/heic/heif, 300–6000 px per side, aspect ratio 0.4–2.5, under 30 MB each, request body up to 64 MB. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Reference audio: wav/mp3, 2–30 s per clip, 30 s total, 15 MB per clip. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Higgsfield guide: images "no larger than 4K" each. — [Higgsfield Prompt Guide](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)

**Real-face restriction (important for live-action footage)**
- Official API: "Seedance-2.5 does not support directly uploading reference images or videos containing real human faces." — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Platforms enforce this differently. An Adobe Firefly user (Sep 2026) reported Seedance 2.5 in Firefly blocking fictional AI faces as "real," and said the same image and prompt worked on Higgsfield. — [Adobe Community thread](https://community.adobe.com/questions-404/seedance-2-5-firefly-is-having-issues-with-ai-generated-faces-it-categorises-ai-generated-faces-as-real-human-face-and-blocks-the-generation-1643856). EvoLink says its 2.5 docs support AI-generated realistic humans but that real people need separate checks. — [EvoLink](https://evolink.ai/blog/seedance-human-face-detected)
- Higgsfield's marketing says you can "reference a face once" and keep identity through shots. — [Higgsfield Seedance 2.5 on Higgsfield blog](https://higgsfield.ai/blog/seedance-2-5-on-higgsfield-2026). UNVERIFIED: I found no Higgsfield statement on whether real-person footage is accepted or blocked on 2.5.

**Output specs**
- Duration 4–30 s (or -1 = model chooses). 2.0 series: 4–15 s. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Higgsfield duration is 4–30 s, whole numbers, default 5. — Higgsfield MCP (live)
- Resolutions: 480p and 720p (8-bit), 1080p and 4K (10-bit, H.265/HEVC, which "some players may not support"). Flash: 480p/720p only. Default is 720p. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Output container: mp4 (default) or mov. mov is H.264 with yuv444p chroma and PCM audio. 2.0 series outputs mp4 only. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Aspect ratios: 21:9, 16:9, 4:3, 1:1, 3:4, 9:16, adaptive. Edit, extension and first-frame tasks are forced to `adaptive`, so output follows the source. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Higgsfield adds a `bitrate_mode` param (`standard` / `high`) and `generate_audio` (default true). — Higgsfield MCP (live)
- Conflict on 4K: Higgsfield's pricing guide calls 4K native, but its Japanese explainer says the model generates at 480/720/1080 with 4K as an upscale. — [Higgsfield pricing blog](https://higgsfield.ai/blog/seedance-2-5-pricing-2026); [Higgsfield JA blog](https://higgsfield.ai/ja/blog/seedance-2-5-on-higgsfield-2026). The official BytePlus API lists 4K as a 10-bit output resolution. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)

**Modes relevant to footage transformation**
- Omni reference covers reference-to-video, video editing and video extension. `omni_reference_task_type` = auto / edit / extend / reference. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Edit mode: source 4–30 s, duration locked to -1 (it matches the source), ratio adaptive. "Output may be up to 0.4 seconds shorter than the input." — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md). Higgsfield's guide says edits can differ by about 0.3 s and "can't guarantee frame-by-frame overlap." — [Higgsfield Prompt Guide](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)
- Higgsfield modes: `t2v`, `omni_reference`, `video_edit` (billed by the reference video's duration; duration and aspect_ratio are ignored), and `video_extension` (`extension_mode` forward/backward). `start_image`/`end_image` roles work only in omni_reference. — Higgsfield MCP (live)
- Fix for duration mismatch after editing: switch to Reference mode with a target duration, or set the input frame count to 8n+1. — [BytePlus Seedance 2.5 Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)

**Reference tagging syntax**
- Official: `@Image 1`, `@Video 1`, `@Audio 1` (examples also show `@Image1`, `@Video1`, and plain "refer to Image 1"). Numbering follows upload order. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md); [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)
- The Seed blog examples also use `@Clay Render 1` for clay-render lighting references. — [ByteDance Seed blog](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)

**Rate limits / retention (API)**
- Output URLs are retained 24 h (max 100 downloads). Task IDs are valid 7 days. 4K is limited to 15 RPM and 1 concurrent task. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)

### Inferences
- For a typical live-action plate the practical ceiling is one 30 s source clip, or several shorter clips summing to 30 s. Trim plates to the shot and transcode to H.264 mp4 at 24–60 fps under 200 MB before upload.
- Because edit/extend lock the aspect ratio to the source, set the final framing in the source plate (crop/letterbox first) rather than asking the model to reframe.
- The 10-bit HEVC 1080p/4K output may need transcoding before it plays back in some NLEs/players.
- The real-face rule is a live risk for actors in footage. Test one shot on the chosen platform before planning a whole sequence.

### Gaps
- Official per-file limits for Higgsfield uploads specifically (max MB, accepted codecs) were not found. I assumed they mirror the BytePlus limits, but that is unverified.
- No official statement on whether Higgsfield accepts real-person faces for Seedance 2.5.
- Output frame rate is not stated in the sources I read.

## 2. Pricing / credits on Higgsfield, draft and upscale

### Takeaway
On Higgsfield, Seedance 2.5 text-to-video costs 3 / 7 / 16 / 28 credits per second at 480p / 720p / 1080p / 4K (live quotes for a 10 s clip: 30 / 70 / 160 / 280 credits). 480p is always a "draft" that can be finalized later to 1080p or 4K without re-sending the prompt. This draft-then-finalize loop is the main cost-control lever.

### Cited Findings
- Live quotes for Seedance 2.5, t2v, 10 s: 480p = 30 credits, 720p = 70, 1080p = 160, 4K = 280. — Higgsfield MCP (live), estimate_video_cost, 2026-12-12
- Higgsfield's pricing blog (Oct 20, 2026, updated Nov 10) agrees: 10 s at 720p = 70 credits ($3.43 on the $49/1,000-credit entry plan), 10 s at 480p = 30 credits ($1.47). It gives no 1080p/4K figures. — [Higgsfield pricing blog](https://higgsfield.ai/blog/seedance-2-5-pricing-2026)
- A search snippet of the same Higgsfield guide quoted 1080p 8 s = 128 credits (about $6.27), which is consistent with 16 credits/s. — [Higgsfield pricing blog](https://higgsfield.ai/blog/seedance-2-5-pricing-2026)
- Minor conflict: Krea says 52 credits for 8 s at 720p, versus 56 implied by Higgsfield's 7 credits/s. Krea also says the Plus plan caps Seedance 2.5 at 1080p. — [Krea Higgsfield pricing](https://www.krea.ai/blog/higgsfield-pricing-explained-2026-unlimited-credits-and-real-monthly-costs)
- Higgsfield draft behaviour: "480p always creates a draft unless finalizing an existing draft with draft_job_id." `draft_job_id` finalizes "at 4K when selected, otherwise at 1080p." The final renders the draft's full duration and is billed for it. Higgsfield says drafts can be finalized "within seven days." — Higgsfield MCP (live)
- Higgsfield also offers `use_free_upscale` for seedance_2_5 only: a one-off free 1080p finalization of a draft "at 0 credits" when the account has that allowance. — Higgsfield MCP (live), estimate_video_cost schema
- Official draft mechanics: Step 1 `draft=true` (480p only, billed as normal 480p). Step 2 sends `draft_task` id with resolution 1080p or 4k. Do NOT resend prompt, assets, duration, ratio, seed, audio or task type (that errors). The final is billed at target resolution, and the token rate depends on whether Step 1 used input video. Draft IDs made on or after Oct 28, 2026 are valid 14 days (earlier ones 7). Draft is Seedance 2.5 standard only, not Flash. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Edit mode on Higgsfield is billed by the reference video's duration. — Higgsfield MCP (live)
- Unrelated promo: free Seedance 2.0 (not 2.5) 4K generations up to 10 s for a limited period in Aug 2026. — [Higgsfield blog](https://higgsfield.ai/blog/seedance-4k-unlimited-11-days)

### Inferences
- Workflow: iterate at 480p draft (3 cr/s), then finalize the keeper to 1080p (16 cr/s) or 4K (28 cr/s). A 10 s 4K final plus three 480p drafts costs about 370 credits, versus 1,120 for four 4K attempts.
- The validity window differs: Higgsfield says 7 days, BytePlus says 14 days for new draft IDs. Plan for 7 on Higgsfield.

### Gaps
- I could not quote omni_reference or video_edit costs with an actual reference video (that needs uploaded media). BytePlus says token rates differ when input video is present, so video-to-video may cost more per second than the t2v quotes above.
- `bitrate_mode: high` pricing is not known.

## 3. Prompting guidance (structure, camera, keeping vs changing, lip-sync, JSON)

### Takeaway
The official formula is subject + action + scene + style + camera + sound. Bind every `@` reference to one explicit role ("Refer to @Image 1 for lighting only"). For edits, use a trigger verb (replace/change/remove/add) plus an explicit "keep X unchanged" clause. To stop a reference's camera or composition leaking in, restrict its role, add "Do not use" exclusions, and describe the wanted camera yourself. No source shows that JSON prompts help output quality.

### Cited Findings
**Structure**
- Official formula: "subject + action/event + scene and environment + visual style + camera movement/shot cuts + sound"; parts may be omitted. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Official prompt guide structure: a one-sentence summary, then a timestamped or "Shot N" timeline, plus bracketed sections like [Setting], [Blocking], [Continuity], [Exclusions]. Repeat constants (camera angle, environment, sound) in an additional-notes section. — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)
- Phrase instructions positively. Negatives are reliable mainly for subtitles and audio (e.g. "No BGM"). — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)
- Set parameters (resolution, duration) in the UI/API, not in the prompt. Long videos: split into stages, each with one primary change and a visible end state. — [Higgsfield Prompt Guide](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)
- Timestamps: 1-second granularity, consecutive and non-overlapping, no gaps. Too little content in a window invites improvisation, and too much causes extra cuts or dropped beats. Don't timestamp high-frequency actions. — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md); [Higgsfield Prompt Guide](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)
- A `/sd25-pe` prompt-optimization skill is offered by BytePlus for AI chats. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Prompts and audio are supported natively in 11 languages (Chinese, English, Spanish, Indonesian, Malay, Thai, Arabic, Portuguese, Vietnamese, Japanese, Korean). — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)

**Editing footage: new environment / new lighting**
- Edit prompts need trigger words: "edit the video," "add," "delete/remove," "modify/replace/change." Extension prompts need "extend forward/backward," "continue." Keep the prompt intent consistent with task type to avoid errors. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Describe changes as A→B and state what stays fixed, e.g. "keep all other subjects, composition, timing, and style unchanged." Use timestamps for partial edits. Split complex edits into several passes: one combined task produced artifacts, two passes worked. — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)
- In editing, declare the source video "the sole master," then define edit scope and what to preserve. — [Higgsfield Prompt Guide](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)
- Lighting/grade: reference an image and say which property to take ("Refer to Image 1 for lighting and filters"). Environment swap: use a reference image as the full background. Clay renders: you can reference lighting direction and lighting changes from the video, but still describe the final scene in detail. — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)
- Seed blog example pattern: "Keep the characters, actions, and visual style unchanged… Adjust only the camera movement." — [ByteDance Seed blog](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)

**Stopping the reference's camera/composition from being copied**
- Neither the official nor the Higgsfield guide has a dedicated fix. The closest official advice is to reference only the element you want (action, camera move, lighting) and describe the composition you want yourself. For strict layout matching, use keyframe references (start/end image). — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)
- Add "Do not use" lines for identity, clothing or scenes you don't want carried over. When a reference video already has the right motion/camera, name only the attributes to inherit, because restating the motion "may conflict with the reference itself." Blockouts: map each gray object to a final subject and say not to use its gray geometry or empty scene. — [Higgsfield Prompt Guide](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)
- Third-party: use "only" to scope a reference ("use reference image 2 for the jacket only"). — [Picsart guide](https://picsart.com/blog/seedance-2-5-prompting-guide/); [Pollo](https://pollo.ai/hub/seedance-2-5-best-prompts). Name shot size, angle and movement explicitly. — [Seedance.tv](https://www.seedance.tv/blog/seedance-2-5-prompt-guide)
- Higgsfield MCP role guidance: default every image to `image_references`. Use `start_image`/`end_image` only when the video must open or close on that exact picture. — Higgsfield MCP (live)

**Camera language**
- Write standard terms directly ("low angle," "push in," orbit, dolly out, one-take, dolly zoom, FPV, bullet time, handheld). Explain niche terms inline as [term + visible effect], e.g. "Rack focus: the focus shifts smoothly…". For transitions give the trigger time and method. — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md); [Higgsfield Prompt Guide](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)

**Audio / dialogue / lip-sync**
- Markers: `()` music, `<>` sound effects, `{}` dialogue, `【】` subtitles. Name the language before non-Chinese lines. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)
- Dialogue format: "Character's line (emotion): {content}". Specify accent and voice quality ("natural American English," "young, soft, curious"). Avoid repeating dialogue words or attaching tone notes to single words, which can trigger unwanted subtitles. For translation/dubbing, list every speaker's timeline and require word-level lip sync, with acceptance criteria (no source-language speech left, no subtitles). — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)
- 2.5 accepts audio-only references, so a voice/timbre reference can be used without an image. — [BytePlus docs](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)

**JSON prompts**
- No controlled evidence was found. EvoLink notes that a JSON object inside the prompt is still plain text unless the endpoint parses it, so a "camera" key is not a real parameter. It recommends blind A/B tests and sees JSON mainly as an organization aid for repeated briefs. — [EvoLink](https://evolink.ai/blog/json-vs-text-prompts-ai-video)
- Atlas Cloud claims JSON with shot_id keys yields cleaner hard cuts, but gives no test data and has a commercial interest. — [Atlas Cloud](https://www.atlascloud.ai/blog/guides/seedance-2-5-json-prompts-workflow)
- The official BytePlus guide uses bracketed text sections ([Setting], [Exclusions]), not JSON. — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)

### Inferences
- A good template for relighting/re-environmenting a plate: "Edit the video. @Video 1 is the sole master: keep the actor's performance, face, wardrobe, camera move and timing unchanged. Replace the background with the environment in @Image 1. Relight the scene to match @Image 2's lighting only (direction, colour temperature, contrast); do not use @Image 2's composition or camera angle. Authentic skin texture, no smoothing. No BGM." This combines official patterns but is untested.
- If one pass that swaps both environment and lighting artifacts, do environment first, then lighting, as the official two-pass advice suggests.

### Gaps
- No official technique specifically for "the model copied my reference image's camera angle". Advice is inferred from role-scoping guidance.
- The official guide's tail (about 25k characters after the clay-render section) was not read, so there may be more on relighting.

## 4. Known failure modes and documented fixes

### Takeaway
Official fixes are mostly prompt-level. Documented issues include glowing eyes, wrong character mapping, unwanted subtitles or BGM, fingerprint-like textures from oversized references, ripple/echo audio, duration mismatch, and invented imagery on aspect changes. Face drift, skin smoothing and flicker get only phrasing advice ("preserve facial proportions," "authentic skin texture," exclude flicker/frame skips).

### Cited Findings
- **Fingerprint-like textures:** resize reference images so they don't exceed the output resolution. — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)
- **Glowing eyes:** add "normal human eyes; no glowing eyes" as a top-priority constraint and swap intense emotion words ("fanatical") for neutral ones ("amazed"). — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)
- **Wrong character mapping:** reorder references by first on-screen appearance and renumber. Bind one image per subject, and never write "@Images 1 through 4 define four characters." — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md); [Higgsfield Prompt Guide](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)
- **Unwanted subtitles:** use the speaker-line format, remove dialogue repetition, and use a subtitle-free reference video. **BGM despite "no BGM":** list music terms explicitly, repeat the constraint at the start and end, or strip it in post. **Ripple/echo audio:** remove mentions of water, waves or echoes. — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)
- **Duration mismatch after edit:** use Reference mode with a target duration, or set input frame count to 8n+1. **Aspect-ratio edits invent imagery:** use Reference mode with a detailed shot timeline. — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)
- **Style drift between versions:** extend a Seedance-2.0 video in MOV format to keep its look. — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)
- **Face drift / skin / flicker:** only prompt phrasing is offered: preserve facial proportions and identity, "authentic skin texture" without smoothing, and exclude flicker and frame skips. — [BytePlus Prompt Guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)
- **Too many references:** stability drops. Use separate images per view rather than a collage. Storyboard grids should have at most 15 clean panels with no text labels, and independent keyframe images align better than grids. **Vague emotion:** add 2–4 observable cues (eyes, breathing, hands). — [Higgsfield Prompt Guide](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)
- **Not pixel-exact:** edits can differ by about 0.3 s, and transitions aren't pixel-identical. Exact text should be done in post. — [Higgsfield Prompt Guide](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)
- The Seed blog claims 2.5 refines "skin and eye features" and reduces unintended subtitles/BGM compared with earlier versions. This is a vendor claim. — [ByteDance Seed blog](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)

### Inferences
- For live-action VFX, hybrid compositing (keep the original actor plate, use AI only for background/light passes) is the safer route given no frame-exact guarantee and only prompt-level face-drift fixes. This is an inference, not documented.

### Gaps
- No quantitative or official data on face drift or flicker rates. No documented technical fix such as a seed lock or strength slider. Higgsfield exposes no denoise/strength param for Seedance 2.5 (none in the live param list).

## 5. Seedream 5.0 Pro and Nano Banana 2 for still look-frames

### Takeaway
On Higgsfield, Seedream 5.0 Pro takes up to 10 reference images and outputs 1k/1.5k/2k (max about 2K) with an inpaint/edit flag. Nano Banana 2 (Gemini 3.1 Flash Image) outputs 0.5K–4K, takes up to 14 reference images per Google's Vertex docs, and supports mask-based inpainting on Higgsfield. Nano Banana 2 is the better fit when a look-frame needs to reach 4K. Seedream 5.0 Pro is capped at 2K on Higgsfield.

### Cited Findings
**Seedream 5.0 Pro**
- Higgsfield `seedream_v5_pro`: "Pro-tier visual reasoning, instruction-based editing, up to 2K". Resolution 1k/1.5k/2k (default 2k). `is_inpaint` (treat as edit of reference), `remove_bg`. image_references at most 10. Aspect ratios 1:1, 4:3, 3:4, 16:9, 9:16, 3:2, 2:3, 21:9. — Higgsfield MCP (live)
- Other providers agree on 10 references and 1k/1.5k/2k. — [WaveSpeed edit API](https://wavespeed.ai/docs/docs-api/bytedance/seedream-v5.0-pro/edit); [Runware](https://runware.ai/docs/models/bytedance-seedream-5-0-pro). CapCut claims 14 references, possibly conflated with 5.0 Lite. — [CapCut](https://www.capcut.com/resource/seedream-5-0-pro-key-features-explained)
- Positioned as a precision editor with multi-reference control. Krea describes "anchor editing" (anchor points for local edits). — [Krea](https://www.krea.ai/models/seedream-5-pro)
- Artlist help article published Jul 8, 2026. — [Artlist](https://help.artlist.io/hc/en-us/articles/37481273737757-Seedream-5-0-Pro)
- Also on Higgsfield: Seedream 5.5 (1k–4k, max 10 refs, PNG with optional transparency) and Seedream 4.5 (up to 4K, or ~6K on "high", max 14 refs). These are useful if a ByteDance-family still needs more than 2K. — Higgsfield MCP (live)

**Nano Banana 2 (Gemini 3.1 Flash Image)**
- Model ID `gemini-3.1-flash-image`, stable, last updated Feb 2026. Outputs 0.5K (512), 1K default (1024²), 2K (2048²), 4K (4096²). New 1:4, 4:1, 1:8, 8:1 ratios. Inputs: text, image, video, PDF. Google Search and Image Search grounding. "Conversational editing." — [Google AI Studio model page](https://aistudio.google.com/docs/models/gemini-3.1-flash-image)
- Max 14 images per prompt. — [Vertex AI docs](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/3-1-flash-image). One Vertex page says 4K output is still Preview. — [Vertex AI enterprise docs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image)
- Higgsfield `nano_banana_2`: resolution 1k/2k/4k (default 1k), `is_inpaint` with full-frame `mask` role. Aspect ratios auto, 1:1–21:9. Ref count not stated in the schema. — Higgsfield MCP (live)
- Also on Higgsfield: Nano Banana 2.1 (max 14 image refs + 1 video reference, thinking level, web/image search, seed) and Nano Banana Pro (max 14 refs, 1k/2k/4k). — Higgsfield MCP (live)

### Inferences
- For "relight this frame" look-dev, mask-based inpainting (Nano Banana 2 `is_inpaint` + mask) lets you protect the actor while changing the environment. Feed the result to Seedance as `@Image N` scoped to "lighting and environment only".
- Remember the Seedance rule: keep reference images no larger than the output resolution to avoid fingerprint textures. A 4K Nano Banana frame used for a 1080p Seedance render should be downscaled first.

### Gaps
- No official ByteDance Seedream 5.0 Pro spec page was retrieved (the BytePlus page fetched was empty). Specs rely on Higgsfield's live schema and third-party APIs.
- No dedicated "relight" documentation for either image model. Relighting is done through instruction editing.

## 6. Higgsfield MCP / Claude integration

### Takeaway
Higgsfield has an official MCP server (`https://mcp.higgsfield.ai/mcp`) usable from Claude web, Desktop and Code. It exposes generation for image, video and audio plus cost estimation, model inspection, media upload, draft finalization and project/folder management. It needs a paid Higgsfield plan and bills credits per generation.

### Cited Findings
- Setup: add a custom connector with URL `https://mcp.higgsfield.ai/mcp` and sign in. Claude Code: `claude mcp add higgsfield https://mcp.higgsfield.ai/mcp`. No API key is needed. A paid Higgsfield subscription is required. Every generation deducts credits. Higgsfield recommends its CLI with API tokens for automated pipelines. — [Higgsfield help center](https://higgsfield.ai/creator-hub/help-center/mcp-cli/how-do-i-connect-higgsfield-to-claude); [Higgsfield MCP blog](https://higgsfield.ai/blog/claude-higgsfield-mcp-creative-studio)
- The help center says unlimited-model and free-gen perks work only on higgsfield.ai, not through MCP. — [Higgsfield help center](https://higgsfield.ai/creator-hub/help-center/mcp-cli/how-do-i-connect-higgsfield-to-claude). This conflicts with the live MCP schema, which exposes `use_unlim`, `use_free_gens` and `use_free_upscale` options. — Higgsfield MCP (live). The help page may be outdated.
- Observed live tools in this session include `models_explore` (per-model params/limits), `estimate_video_cost` / `estimate_image_cost` (credit quotes without submitting), `generate_video` / `generate_image` / `generate_audio`, `media_upload` / `media_import_url`, `upscale_video`, `video_analysis_*`, `show_generations`, and projects/folders. — Higgsfield MCP (live)

### Inferences
- A practical Claude workflow: upload the plate (`media_upload`), quote it (`estimate_video_cost`), run a 480p draft (omni_reference or video_edit), review, then finalize with `draft_job_id` at 1080p/4K. Claude can also write the role-scoped prompt.

### Gaps
- No Higgsfield changelog was checked for when 2.5-specific MCP features (drafts, free upscale) arrived.
