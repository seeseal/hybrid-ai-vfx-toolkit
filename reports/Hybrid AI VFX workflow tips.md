# Lock the performance, generate the world

Every credible 2026 hybrid production uses the same rule, and a beginner SOP should be built around it: **capture the real actor, wardrobe, props and camera on set, and use AI only for the world and the light around them.** Seedance 2.5 on Higgsfield is a strong engine for that job. It accepts up to 30 images, 10 videos and 10 audio clips per request, edits source clips of 4–30 s, and outputs up to 4K. It also has hard edges the SOP must encode. The official API refuses reference footage with real human faces, edits can drift about 0.3–0.4 s and are not frame-exact, and edit mode locks the aspect ratio to the source. Its only fixes for face drift are prompt wording. For that reason the safest beginner pipeline either re-composites the original actor pixels over the AI environment, or limits Seedance edits to clearly scoped "keep X unchanged" passes. Of the common YouTube advice, **"480p draft then upscale" holds up**: Higgsfield has a native draft-and-finalize mechanism that saves roughly two-thirds of credits. **"JSON prompts are a game changer" does not**: no controlled evidence exists, and ByteDance's own guide uses bracketed plain-text sections. **Gray versus white cyc is half-right**: gray has real production precedent for fully relit AI worlds, green is still best when you will key, and no source tests white cyc at all. The legal floor is written, use-specific actor consent; your own or licensed reference images for final pixels; a per-shot provenance log; and EU AI-labelling readiness from August 2026.

## Productions that worked kept the actor plate and constrained the AI

The named 2026 cases agree on method even though their costs and results are self-reported and unaudited. Doug Liman's *Bitcoin: Killing Satoshi* shot in a West London showroom wrapped in **gray screen after blue- and green-screen tests "produced subpar results."** The stage had X markers, proxy stairs and platforms, and flat overhead light with no traditional lighting department, and final lighting was done in post ([TheWrap](https://www.thewrap.com/creative-content/movies/ai-movie-bitcoin-killing-satoshi-gal-gadot-casey-affleck-doug-liman/)). The producers claim **$70M against $300M+ traditionally, with 20 shoot days, but 30 weeks of post and 55 AI artists**, so the labour moved into post rather than disappearing. Critics note that no outsider has seen the footage ([A.V. Club](https://www.avclub.com/doug-liman-killing-satoshi-big-gray-ai-movie-box)).

Singapore's *Crooks* gives the most copyable numbers. Each shot is split into background, lighting and performance layers, processed separately with guides and seed values that define what may change, and lighting is roughly hand-painted in After Effects or Nuke before a final model pass. **Generations per usable shot fell from 30–40 to about 6 (1–2 for simple close-ups), lighting work dropped 50–70%, and total savings were about 30%.** The team's main warning was that "if you give it too much information in one generation, it will start to move and hallucinate," especially with crowds and camera moves ([The Edge Malaysia](https://theedgemalaysia.com/node/813755)).

*House of David* Season 2 built an **Unreal structural base for each environment, then applied AI style transfer on top**, so a single valley could be shot from many angles. The team generated **about 20x more material than it used** ([The Difference Machine](https://thedifferencemachine.io/pipeline/the-background-you-couldnt-afford-to-build)), with a stack of "10 to 15 core tools" ([TheWrap](https://www.thewrap.com/house-of-david-season-2-showrunner-pro-ai-shots/)).

The lesson for a solo creator is to budget for heavy rejection rates and to make each generation small: one change per pass, one shot at a time. Wherever possible, anchor the world to something fixed, such as a photographed location, a blockout or a single approved look frame.

## Seedance 2.5's hard limits decide how you prep every plate

The SOP's technical checklist should come straight from the official spec. Seedance 2.5 was released 31 Jul 2026 with 30 s generations, multi-round extension and clay-render-based lighting control ([ByteDance Seed](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)). Reference video must be **mp4/mov (H.264 or H.265) at 24–60 fps, under 200 MB, 300–6000 px per side, aspect ratio 0.4–2.5**. Clips can be 2–30 s for reference or 4–30 s for editing, with **30 s total across all clips**. Output is 4–30 s at 480p/720p (8-bit) or 1080p/4K (10-bit HEVC, which some players will not open). Edit, extend and first-frame tasks are forced to `adaptive` aspect ratio, so **crop to final framing before upload**. Edit output "may be up to 0.4 seconds shorter than the input." Most importantly for live action, the API "does not support directly uploading reference images or videos containing real human faces" ([BytePlus ModelArk](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)).

Enforcement varies by platform. One Firefly user found 2.5 blocking even AI faces as "real" while the same input passed on Higgsfield ([Adobe Community](https://community.adobe.com/questions-404/seedance-2-5-firefly-is-having-issues-with-ai-generated-faces-it-categorises-ai-generated-faces-as-real-human-face-and-blocks-the-generation-1643856)). **Higgsfield has published no statement on real-person footage**, so the SOP's first step on any project should be a one-shot acceptance test.

Higgsfield's guide recommends 1–5 subject videos of 5–10 s, edit sources under 20 s with 1–5 reference images, and warns that "stability may decrease as the number of materials grows." It also says edits "can't guarantee frame-by-frame overlap" ([Higgsfield guide](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)). In other words, the 50-reference ceiling is a capacity limit, not a target.

Cost control is where Higgsfield's tooling earns its place. Higgsfield prices 10 s at 480p at **30 credits** and at 720p at **70 credits ($3.43 on the entry plan)** ([Higgsfield pricing](https://higgsfield.ai/blog/seedance-2-5-pricing-2026)). Live quotes from Higgsfield's MCP on 12 Dec 2026 gave 160 credits for 1080p and 280 for 4K. A 480p generation is a draft that can be finalized at 1080p or 4K **without resending the prompt or assets**. Official docs say resending them causes an error, and that draft IDs created after 28 Oct 2026 last 14 days ([BytePlus](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md)), while Higgsfield's connector states seven. Plan on seven. Draft mode is standard Seedance 2.5 only, not Flash. The video-to-video caveat is that BytePlus bills at different token rates when input video is present, and Higgsfield bills edit mode by the source clip's duration. Quote each job before running it.

For look frames, the two image models have different ceilings. **Nano Banana 2 (Gemini 3.1 Flash Image) outputs up to 4K and takes up to 14 reference images** ([Google AI Studio](https://aistudio.google.com/docs/models/gemini-3.1-flash-image); [Vertex AI](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/gemini/3-1-flash-image)), and on Higgsfield it supports mask-based inpainting, which lets you protect the actor while repainting the set. **Seedream 5.0 Pro takes 10 references and tops out at 2K**, but it is a precise instruction editor ([WaveSpeed](https://wavespeed.ai/docs/docs-api/bytedance/seedream-v5.0-pro/edit); [Runware](https://runware.ai/docs/models/bytedance-seedream-5-0-pro)). One easy-to-miss rule: **downscale reference images so they do not exceed the output resolution**, or Seedance can produce "fingerprint-like textures" ([BytePlus prompt guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)).

Claude fits in through Higgsfield's official MCP server (`https://mcp.higgsfield.ai/mcp`). It needs a paid plan and no API key, works in Claude web, Desktop and Code, and deducts credits per generation ([Higgsfield help](https://higgsfield.ai/creator-hub/help-center/mcp-cli/how-do-i-connect-higgsfield-to-claude)). In practice Claude uploads the plate, quotes the cost, writes the role-scoped prompt, runs the 480p draft and finalizes the keeper. The help page says unlimited and free-generation perks do not apply through MCP, but the live connector exposes `use_unlim` and `use_free_upscale` flags. Treat the help page as possibly outdated and check the quote before each run.

## Role-scoped plain-language prompts beat JSON scaffolding

ByteDance's formula is **subject + action + scene + visual style + camera + sound**. Its guide structures longer prompts as a one-line summary, a timestamped or "Shot N" timeline at 1-second granularity, and bracketed sections such as [Setting], [Blocking], [Continuity] and [Exclusions] ([BytePlus prompt guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)).

For footage work, three habits matter most:

1. **Start with an edit trigger** ("edit the video," "replace," "remove").
2. **Describe the change as A→B and state what stays fixed**, for example "keep all other subjects, composition, timing, and style unchanged."
3. **Bind each reference to one role**, for example "Refer to Image 1 for lighting and filters." Higgsfield adds that the source video should be declared "the sole master," followed by "Do not use" lines for anything a reference should not pass through ([Higgsfield guide](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)).

When a single pass that both swaps the environment and relights produces artifacts, ByteDance's guidance is to split it into two passes. Its own worked example failed as one task and succeeded as two.

Neither guide offers a dedicated fix for a reference image's camera angle leaking into the shot. The workable approach is to name only the attributes to inherit, describe the shot size and move yourself, and use start or end images only when the shot must open or close on that exact frame.

The documented fixes for common failures are worth printing as a troubleshooting card ([BytePlus prompt guide](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)):

| Problem | Documented fix |
|---|---|
| Glowing eyes | Add "normal human eyes; no glowing eyes" |
| Characters mapped to the wrong references | Number references in order of first on-screen appearance |
| Background music despite "no BGM" | Repeat the constraint at the start and the end |
| Ripple or echo audio | Remove mentions of water |
| Duration mismatch after an edit | Use Reference mode with a target duration, or an 8n+1 frame count |

For face drift, waxy skin and flicker, the vendor offers only phrasing ("authentic skin texture," "preserve facial proportions"). There is no strength slider, and Higgsfield's Seedance 2.5 schema exposes no denoise parameter. That limit is the strongest argument for compositing the original actor back on top.

On JSON, the evidence is thin and points one way. EvoLink notes that a JSON object in a prompt is still plain text unless the endpoint parses it, so a `"camera"` key is not a real parameter. It recommends blind A/B tests and treats JSON as an organizing aid ([EvoLink](https://evolink.ai/blog/json-vs-text-prompts-ai-video)). The only pro-JSON claim found comes from a reseller with no test data ([Atlas Cloud](https://www.atlascloud.ai/blog/guides/seedance-2-5-json-prompts-workflow)). Using JSON as a template so Claude fills in the same fields every time is useful for consistency. Claiming it improves image quality is unsupported.

## Shoot flat, keep the master, and finish both layers as one camera

On set, the best-sourced AI-specific guidance is Beeble's: **soft, even light, correct exposure and white balance, no clipped highlights or crushed shadows, a large and sharp subject, a steady camera, and footage converted to Rec.709/sRGB before processing** ([Beeble](https://beeble.ai/blog/shooting-for-ai-relighting)). Luma lists the same failure inputs for its Ray3.2 editor: shake, chaotic action, dark or blurry plates, and occluded faces ([Luma](https://lumalabs.ai/ray3-2)). The subject's light must also suit the target world. A clean key with soft overcast light on the actor still looks pasted onto a hard-sunset background ([Seedance.tv](https://www.seedance.tv/blog/runway-aleph-green-screen)).

Shooting a chrome ball, an 18% gray ball and a Macbeth chart at the start of each setup is cheap. It gives you an objective target for matching AI environments and grading AI shots against camera shots ([CAVE Academy](https://caveacademy.com/wiki/onset-production/data-acquisition/data-acquisition-training/shooting-a-hdri-for-lighting/); [ACESCentral](https://community.acescentral.com/t/video-plate-neutralization-for-vfx-cg-integration-using-a-macbeth-chart/4561)).

**Treat the upload as a disposable 709 proxy and keep the camera original untouched.** BOT VFX reported that some AI material on *Young Washington* had limited bit depth, which restricted compositing ([CG Channel](https://www.cgchannel.com/?p=180532)), and models change details nobody asked them to change ([ProVideo Coalition](https://www.provideocoalition.com/is-this-the-future-of-filmmaking/)).

The robust recipe for waxy skin and identity drift is to keep the real actor's pixels:

1. Pull a matte from the original plate with Resolve Magic Mask, SAM 3 plus a hair-matting model ([AIFilms](https://studio.aifilms.ai/blog/sam-3-open-source-promptable-video-segmentation-vfx)), ONYX Ai Matte ([CG Channel](https://www.cgchannel.com/2026/03/onyx-ai-matte-automatically-generates-masks-from-video-footage/)) or Beeble's alpha pass.
2. Composite the actor over the Seedance environment.
3. Grade the actor into the new light.

This only works when the AI pass did not move the camera or the actor, which is one more reason to shoot steady and make one change per pass. Sharpening cannot restore pore detail the model never rendered ([invideo](https://invideo.io/faq/how-do-you-fix-plasticky-or-waxy-looking-skin-in-ai/), vendor).

Finishing should then make both layers read as one camera, in this order:

1. Lock the project frame rate (24 fps is the safe default) and conform each clip so it doesn't judder ([HackerNoon](https://hackernoon.com/frame-rate-mismatch-is-why-your-ai-video-judders-runway-24fps-vs-kling-60fps)).
2. Match every AI clip to one hero camera shot, checking skin tones on scopes ([HackerNoon](https://hackernoon.com/color-mismatch-is-why-your-ai-generated-video-looks-fake-next-to-real-footage)).
3. Soften slightly.
4. Add halation and lens character.
5. Apply grain last, evenly across real and AI shots, with Resolve Film Grain or Film Look Creator ([Frame.io](https://blog.frame.io/2023/08/14/how-a-pro-colorist-uses-film-grain/); [Mixing Light](https://mixinglight.com/color-grading-tutorials/film-look-creator-resolvefx-overview-workflow/)).

Published grain percentages conflict (2–3% versus 8–15% opacity), so match grain by eye against the plate. Upscale only the picked clips ([LTX Studio](https://ltx.studio/blog/how-to-upscale-ai-videos), vendor). Topaz's Iris face model is tuned for real skin and can make synthetic skin waxier (invideo, vendor and unverified).

The SOP should also say when to leave Seedance:

| Need | Better tool | Why |
|---|---|---|
| Light change only, actor's pixels untouched | Beeble SwitchLight 3.0 / Beeble Studio | Local 4K, 16-bit EXR PBR passes, Nuke/Blender/Unreal plugins; Indie $60/mo ([CineD](https://www.cined.com/beeble-studio-launches-with-local-4k-ai-relighting-and-switchlight-3-0-engine/)) |
| Background or relight swap that stays close to the plate, one look across shots | Runway Aleph 2.0 | 30 s, 1080p, timestamped keyframe stills ([Runway](https://runway.com/news/introducing-aleph-2-and-edit-studio)) |
| Lip sync and multi-actor pose must survive, or HDR/EXR delivery | Luma Ray3.2 Modify | Face tracking, structure slider, 20 s at 24 fps ([Luma](https://lumalabs.ai/ray3-2)) |
| Moving camera needing true parallax | Lightcraft Jetset or Flow Studio camera track | Solved camera plus LiDAR depth ([Digital Production](https://digitalproduction.com/2025/04/03/lightcraft-jetset-update-virtual-production-goes-pocket-sized/); [Autodesk](https://www.autodesk.com/products/flow-studio/overview.html)) |
| Local, uncensored, depth-locked control | Wan VACE in ComfyUI | Depth or pose control video plus reference image ([ComfyUI](https://docs.comfy.org/tutorials/video/wan/vace)) |

## How the YouTube advice holds up

| Claim | Verdict | Evidence |
|---|---|---|
| "JSON prompts are a game changer" | **Not supported.** Useful as a fill-in template, not as a quality boost | JSON is parsed as plain text ([EvoLink](https://evolink.ai/blog/json-vs-text-prompts-ai-video)); the official guide uses bracketed text ([BytePlus](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)) |
| "Shoot on gray cyc, not green/white" | **Context-dependent.** Gray suits a fully relit AI world; green suits keying for several backgrounds; white has no evidence | *Bitcoin* chose gray after green and blue tests failed ([TheWrap](https://www.thewrap.com/creative-content/movies/ai-movie-bitcoin-killing-satoshi-gal-gadot-casey-affleck-doug-liman/)); Beeble recommends green or controlled backgrounds ([Beeble](https://beeble.ai/blog/shooting-for-ai-relighting)); green gives the cleanest keys ([VEED](https://www.veed.io/learn/green-screen-editing)) |
| "Draft at 480p, then upscale" | **Holds**, but on Higgsfield it is a native *finalize* (a re-render at 1080p/4K from the draft), not a separate upscaler. Not available on Flash; 7-day window | [BytePlus](https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md); [Higgsfield pricing](https://higgsfield.ai/blog/seedance-2-5-pricing-2026) |
| "More references = more control" | **False beyond a handful** | "Stability may decrease as the number of materials grows" ([Higgsfield](https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides)) |
| "Do it all in one prompt" | **False** | Two passes fixed a one-pass failure ([BytePlus](https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md)); *Crooks*' hallucination warning ([The Edge](https://theedgemalaysia.com/node/813755)) |

Three draft-then-finalize cycles plus one 4K final of a 10 s shot cost about 370 credits, versus 1,120 for four 4K attempts. That is the single biggest budget lever available to a beginner.

## Consent, clean inputs and provenance are the legal floor

The **SAG-AFTRA 2026 TV/Theatrical Agreement** (ratified 4 Jun 2026, running to June 2030) keeps specific consent and payment for digital replicas ([SAG-AFTRA](https://www.sagaftra.org/contracts-industry-resources/member-resources/artificial-intelligence)). The commercials contract requires a "reasonably specific description of the intended use" and separate, conspicuous consent ([SAG-AFTRA MOA](https://www.sagaftra.org/sites/default/files/2025-05/2025%20Commercials%20Contract%20MOA.pdf)). Even non-union shoots should use a written AI rider per actor that names background replacement, relighting and any face or voice alteration, with new consent for each new use.

Netflix's guidance is a usable template. Copyrighted stills and public-figure likenesses are acceptable for internal moodboards but need written approval before they become final-pixel inputs ([Tubefilter](https://www.tubefilter.com/2025/08/26/netflix-ai-guidelines/)). That caution is warranted: Disney and the MPA sent ByteDance cease-and-desist letters over Seedance 2.0 in February 2026 ([Deadline](https://deadline.com/2026/02/disney-bytedance-cease-and-desist-letter-seedance-ai-video-1236719549/)).

Higgsfield's terms (updated 23 Oct 2026) give you commercial use of outputs. They also allow **training on your inputs and outputs unless you delete them or are on Enterprise**, make you "solely responsible" for consents covering any face or voice, and forbid stripping C2PA markings ([Higgsfield ToU](https://higgsfield.ai/terms-of-use-agreement)). Tell talent their footage may be uploaded under those terms.

Under US Copyright Office guidance, prompts alone do not make you an author, but human-authored material perceptible in the output, and creative selection and arrangement, can be protected ([Copyright Office](https://copyright.gov/newsnet/2025/1060.html)). Hybrid work therefore helps you, because the plate and the comp are yours. A per-shot provenance log (tool, model version, prompt, seed, inputs) documents that contribution. EU AI Act Article 50 labelling duties have applied from 2 Aug 2026, in reduced form for evidently artistic works ([AIActBase](https://aiactbase.eu/deepfake-ai-content-labelling-requirements/)). That reading comes from a secondary source, so check the official text before distributing in the EU. ByteDance's own Seedance commercial terms were not reviewed and need a direct check.

## Conclusion

The research changes what a beginner SOP is for. It is less a prompt recipe than a **containment system**: the real plate is the master, Seedance gets one scoped change at a time, and every AI layer is pulled back toward the camera original through mattes, a hero-shot grade and shared grain. The productions reporting real savings got them by cutting rejection rates (from 30–40 generations to 6 on *Crooks*), not through clever syntax. That makes structure, layering and a cheap 480p draft loop worth more than any prompt format.

Two unknowns should shape the first week of any project rather than be discovered in post. First, test whether Higgsfield's Seedance 2.5 accepts footage of your actual actor's face. Second, quote video-to-video costs with the real plate, because they can differ from text-to-video rates. If the face test fails, the SOP falls back to the matte-and-composite route or to Beeble and Aleph, which is the pipeline the professionals were already using.
