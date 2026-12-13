# Shooting and Finishing Craft for Hybrid Live-Action + AI VFX (environment replacement, relighting, matching AI shots to camera footage)

Research note: about 15 tool calls. Much of the AI-specific material is vendor guidance (Beeble, Runway, invideo, CapCut/Dreamina, Topaz, Magnific), so it is flagged as such. I found little independent, settings-level testing. Classic VFX on-set practice (chrome ball, gray ball, Macbeth chart) is well sourced from practitioner and VFX-education sites. Several requested specifics (shutter angle, log vs 709 at capture, tracking markers, codec and bitrate for upload) had no good source within budget. Those are listed under Gaps.

## On set: backdrop, exposure, colour, camera, references

### Takeaway
The best-sourced AI-specific advice (Beeble, Feb 2026) is: soft, even, correctly exposed and white-balanced light with no clipping; a large, sharp subject; a stable camera; and footage that is in Rec.709/sRGB by the time it is processed. Green screen is still the best-supported backdrop when keying is involved, and nothing sourced shows gray beating green for AI tools. The classic VFX trio of chrome ball, 18% gray ball and Macbeth chart remains the standard way to record light and colour for matching later.

### Cited Findings
**Lighting and exposure for AI relighting (Beeble, vendor guidance, 27 Feb 2026)**
- "The quality of AI relighting is highly dependent on the quality and structure of the original footage." The model reconstructs lighting only from what is in the frame. — [Beeble: Shooting for AI relighting](https://beeble.ai/blog/shooting-for-ai-relighting)
- Use "soft and even lighting". Avoid harsh shadows, blown highlights and "heavy shadow clipping that removes surface detail". Get exposure and white balance right, because over- or under-exposure destroys the lighting information the model needs. — [Beeble blog](https://beeble.ai/blog/shooting-for-ai-relighting)
- Beeble's Hoon Kim: aim for even, level lighting; "flat lighting gives you the most flexibility and control later in post." — [Beeble showcase / interview, via search summary](https://beeble.ai/showcase/joshuakerr)
- Beeble suggests "green screen or controlled backgrounds" for subject isolation. Gray or white cyc is not discussed. — [Beeble blog](https://beeble.ai/blog/shooting-for-ai-relighting)
- Framing: the subject should fill a meaningful part of the frame, and foreground elements should not overlap it. Use tripods or stabilised rigs, avoid sudden camera moves, keep focus sharp and use "sufficient bitrate". No numbers are given. — [Beeble blog](https://beeble.ai/blog/shooting-for-ai-relighting)
- Indie filmmaker Joshua Kerr describes the approach as lighting once and letting the software handle the rest. — [Beeble showcase: Joshua M Kerr](https://beeble.ai/showcase/joshuakerr)
- A showcase notes that clean, controlled daytime footage let a day-for-night relight focus on realism rather than correction. — [Beeble SwitchX tutorial](https://docs.beeble.ai/tutorial/switchx-day-to-night.md) / [showcase](https://beeble.ai/showcase/alden-peters-vampire-night)

**Backdrop: green vs gray vs none**
- Beeble now hosts CorridorKey, a keying model built for green-screen footage that treats keying as an "unmixing" problem to handle spill. The claims are promotional. — [Beeble CorridorKey](https://beeble.ai/models/corridor-key); [Digital Production, 22 Apr 2026](https://digitalproduction.com/2026/04/22/beeble-adds-corridorkey-green-screen-model/); [Hackaday, 18 Mar 2026](https://hackaday.com/2026/03/18/corridorkey-is-what-you-get-when-artists-make-ai-tools)
- CorridorKey training recomposites predicted foregrounds onto random backgrounds, including neutral gray. That is a training technique, not shooting advice. — [Hackaday](https://hackaday.com/2026/03/18/corridorkey-is-what-you-get-when-artists-make-ai-tools)
- VEED: AI background removal can now separate a person from any background, but green screen still gives the cleanest edges. — [VEED](https://www.veed.io/learn/green-screen-editing)
- Seedance tutorial (third party): use green screen when the subject must be placed over several future backgrounds, and direct AI background replacement when there is only one final environment. Avoid green wardrobe and props. Make one change per attempt rather than combining green screen, wardrobe swap, camera move, relight and new prop. A clean key still looks pasted on if soft overcast light on the subject meets a hard-sunset background, so match the light to the intended environment. — [Seedance blog: Runway Aleph green screen](https://www.seedance.tv/blog/runway-aleph-green-screen)

**Shooting for prompt-based environment replacement (Runway Aleph)**
- Choose a keyframe that clearly shows the target of the edit, such as the widest shot for a background change. — [Runway Help: Aleph 2.0 prompting guide](https://help.runwayml.com/hc/en-us/articles/52150503729171-Aleph-2-0-Prompting-Guide); [Runway Academy: Change environments with Aleph](https://academy.runwayml.com/tutorial/change-environments-with-aleph)
- Aleph swaps in the described setting while keeping subject and foreground. Scenario's guide says source clips are limited to 30 s and 16 MB, and that motion absent from the original must be described in the prompt. — [Scenario: Runway Aleph essentials](https://help.scenario.com/en/articles/runway-aleph-the-essentials/)

**Light and colour references (classic VFX practice)**
- Chrome ball: shows where the lights were and their direction, and is used to position and rotate the HDRI. — [Befores & Afters: VFX Firsts, chrome ball / HDRI](https://beforesandafters.com/2021/04/27/vfx-firsts-what-was-the-first-film-to-use-a-hdri-chrome-ball/); [CAVE Academy: shooting an HDRI](https://caveacademy.com/wiki/onset-production/data-acquisition/data-acquisition-training/shooting-a-hdri-for-lighting/)
- 18% gray ball: a neutral reference for matching exposure and colour under the same light. — [CAVE Academy: mid grey value](https://caveacademy.com/wiki/post-production-assets/surfacing/surfacing-training/setting-your-mid-grey-value/)
- Macbeth / ColorChecker: sets exposure and white balance and keeps shots in a sequence consistent. Look-dev and lighting teams use the three references to work in a "colour controlled neutral space" and match the plate. — [ACESCentral: plate neutralisation with a Macbeth chart](https://community.acescentral.com/t/video-plate-neutralization-for-vfx-cg-integration-using-a-macbeth-chart/4561); [CAVE Academy](https://caveacademy.com/wiki/onset-production/data-acquisition/data-acquisition-training/shooting-a-hdri-for-lighting/)
- Practical cautions: a chart caught at an angle picks up glare, and crew should clear the set so they do not appear in ball reflections. A chrome ball is visual reference only. — [search summary of on-set guides incl. pixelsham / Xuan Prada](https://www.pixelsham.com/?p=13000); [fxiation on-set lighting reference](https://fxiation-digitals-vfx.pages.dev/blog/3d-cgi-lighting-reference-on-set)

**Production precedent (SwitchLight on *Superman & Lois* S4, Boxel Studio)**
- Plates, including green-screen character plates, were run through SwitchLight to generate normals, albedo, specular and roughness passes from the footage. Artists relit them interactively in Nuke with no CG geometry, rotomation or geo-tracking. The team finaled hundreds of shots in under three weeks. Ingest and export specs are not stated. — [Boxel Studio](https://boxelstudio.com/?p=3716); [CG Channel, SwitchLight 2.0, Jul 2025](https://www.cgchannel.com/2025/07/beeble-launches-next-gen-video-to-pbr-ai-model-switchlight-2-0/)

### Inferences
- For beginners, "flat, well-exposed, sharp, steady, subject large in frame" is the common denominator across Beeble and Runway guidance. It runs against stylised, high-contrast on-set lighting when the plan is to relight in post.
- Shoot a chrome ball, gray ball and colour chart at the start of each setup in the shot's light. This is cheap, and gives an objective target for matching AI-generated environments and grading AI shots to camera shots, even if no HDRI is ever built.
- Gray cyc: no source supports it over green for AI tools. Its traditional appeal (less spill, usable as a neutral bounce) is an untested assumption here.

### Gaps
- No sourced guidance on shutter angle or motion blur at capture for AI inputs (for example, whether a shorter shutter helps AI matting or relighting). Beeble's guide is silent on it.
- No sourced guidance on frame rate at capture for AI tools, or on ISO and noise thresholds.
- Log vs Rec.709 at capture: Beeble only says to *convert* to Rec.709/sRGB before processing. Nothing says to shoot in 709.
- Tracking markers (whether to use them, and whether AI tools need them or are confused by them): no source found.
- Recording lens metadata and focal-length notes for AI prompting or matching: no AI-specific source found. It is standard VFX data-wrangling practice, but uncited here.
- Wonder Studio / Autodesk Flow shooting guidance was not found in this pass.

## Exporting for AI: codec, colour space, resolution, masters

### Takeaway
The only clear sourced rule is to convert log to Rec.709/sRGB before AI processing (Beeble). Keep clips within tool limits, for example Aleph's 30 s / 16 MB per Scenario. Keep the original camera master for compositing back, because AI outputs can have limited bit depth.

### Cited Findings
- Confirm footage is Rec.709 or sRGB before processing. Log or non-standard colour spaces "can degrade results unless properly converted." Check file size, resolution and frame limits before uploading. — [Beeble blog](https://beeble.ai/blog/shooting-for-ai-relighting)
- For low-quality footage, Beeble's Hoon Kim suggests upscaling *before* Beeble processing, then running a separate deflicker pass on the generated PBR maps. — [Beeble showcase, via search summary](https://beeble.ai/showcase/joshuakerr)
- Runway Aleph: source clip up to 30 s and 16 MB, with optional keyframe images. — [Scenario: Runway Aleph essentials](https://help.scenario.com/en/articles/runway-aleph-the-essentials/)
- BOT VFX on *Young Washington* (300 shots in 17 weeks, mixing Maya/Nuke CG with generative AI) reported that some AI-generated material had limited bit depth, which reduced flexibility in compositing. — [CG Channel, Nov 2026](https://www.cgchannel.com/?p=180532)
- ProVideo Coalition: details can shift in unrequested ways when footage passes through a model. Masks decide what original footage survives, and reference images guide the replacement. — [ProVideo Coalition: Is this the future of filmmaking](https://www.provideocoalition.com/is-this-the-future-of-filmmaking/)

### Inferences
- Treat the AI upload as a disposable proxy: a 709 conversion at the tool's size and length limits. Keep the camera-original log or raw master untouched for the final comp, so you can re-apply original pixels (actor, foreground) over the AI result and grade from full latitude.
- Because AI output is often 8-bit and compressed, do heavy grading on the camera plate and lighter grading on the AI layer, matching the AI layer to the plate rather than the other way round.

### Gaps
- No sourced recommendation on upload codec or bitrate (ProRes vs H.264/H.265, target Mbps) for Runway, Beeble, Luma, Kling and similar tools.
- No sourced guidance on whether to downscale 4K/6K to the model's native resolution before upload, apart from tool limits.
- Did not confirm which tools accept EXR or ProRes input, or what bit depth they output.

## Finishing: grain, softness, lens artefacts, colour match, re-applying the actor, upscaling, cadence

### Takeaway
The practice repeated across sources: soften the over-sharp AI image slightly, add matched grain, match colour to a hero reference clip or still and check skin on scopes, and conform frame rate in the editor before cutting. Resolve's Film Grain and Film Look Creator are the built-in tools. Upscaling order and grain amounts are contested between sources, so test them.

### Cited Findings
**Grain**
- Resolve Film Grain offers 8mm/16mm/35mm presets, plus shadow, midtone and highlight grain controls. — [Resolve 18 manual mirror](https://www.steakunderwater.com/VFXPedia/__man/Resolve18-6/DaVinciResolve18_Manual_files/part3406.htm); [PremiumBeat](https://www.premiumbeat.com/blog/master-davinci-resolves-film-grain)
- Frame.io colourist workflow: set opacity to 1 while tuning, start from a preset such as 35mm 200T, and soften the image to receive film grain. — [Frame.io: How a pro colorist uses film grain (Aug 2023)](https://blog.frame.io/2023/08/14/how-a-pro-colorist-uses-film-grain/)
- Grain added on Resolve's Edit page cannot be adjusted on the Color page. — [PremiumBeat](https://www.premiumbeat.com/blog/master-davinci-resolves-film-grain)
- Grain amounts conflict between sources: one suggests 35mm grain at 8–15% opacity, another about 2–3%, or a 20–40% overlay in Overlay/Soft Light. These are not comparable, so match by eye against the real plate. — [invideo: LUTs and film grain for AI video](https://invideo.io/blog/luts-film-grain-ai-video/); [invideo FAQ](https://invideo.io/faq/how-do-you-add-film-grain-blur-and-color-grading-to-ai/) (vendor)
- Grain reintroduces random fine-detail variation the model smoothed away. A light blur first removes the over-sharp AI look. — [invideo FAQ](https://invideo.io/faq/why-does-ai-generated-video-look-plasticky-and-how-do/) (vendor)

**Halation, lens effects, film emulation**
- Resolve 19's Film Look Creator includes grain and a simplified halation control. The standalone Resolve Studio Halation effect is more controllable, for example it lets you view the isolated halation. A chromatic aberration control was not confirmed in Film Look Creator. — [Mixing Light: Film Look Creator slider by slider](https://mixinglight.com/color-grading-tutorials/film-look-creator-resolvefx-overview-workflow/); [Frame.io, Aug 2024](https://blog.frame.io/2024/08/15/what-is-resolves-new-film-look-creator-plugin/); [Videvo: Film Look Creator vs FilmConvert](https://videvo.net/blog/?p=44110)
- Reviewer tip: put a serial node before Film Look Creator. — [Mixing Light](https://mixinglight.com/color-grading-tutorials/film-look-creator-resolvefx-overview-workflow/)
- Third-party film emulation options include Dehancer and Filmbox. — [Dehancer tool profiles](https://blog.dehancer.com/articles/dehancer-tool-profiles); [ProVideo Coalition Dehancer review](https://www.provideocoalition.com/review-dehancer-film-emulation-plugin/amp/); [Video Village Filmbox guide](https://videovillage.com/learn/filmbox-looks/full-guide/grading)

**Colour matching real vs AI**
- Colour drifts between generations and between models. Anchor every clip to one approved look, using a LUT or grade built from a hero clip, and match each clip to a single reference still. — [invideo FAQ: unify inconsistent AI](https://invideo.io/faq/how-do-you-use-color-grading-to-unify-inconsistent-ai/) (vendor)
- Shot-matching tools still need a human check on scopes, especially skin tones. — [HackerNoon: colour mismatch](https://hackernoon.com/color-mismatch-is-why-your-ai-generated-video-looks-fake-next-to-real-footage)
- Order is contested: some guides say upscale before grading, others say grade or match after a late upscale. — [invideo AI video post-production](https://invideo.io/blog/ai-video-post-production/); [invideo FAQ grading workflow](https://invideo.io/faq/what-is-the-best-color-grading-workflow-for-ai-generated/)

**Frame rate and cadence**
- Judder comes from playing or exporting footage at a different rate than it was generated, with frames dropped or duplicated. Lock the project rate first (24 fps is the safe cinematic default), generate at the delivery rate, and conform clips via Premiere's Interpret Footage or Resolve's Clip Attributes. — [HackerNoon: frame rate mismatch (Runway 24 vs Kling)](https://hackernoon.com/frame-rate-mismatch-is-why-your-ai-video-judders-runway-24fps-vs-kling-60fps)
- Research write-up: state-of-the-art generators show "severe PhyFPS misalignment", meaning motion that implies a different physical frame rate than the container. Resampling to a corrected rate improved perceived naturalness. Motion blur is a cue to the true capture rate. — [HackerNoon: the invisible broken clock in AI video generation](https://hackernoon.com/the-invisible-broken-clock-in-ai-video-generation)
- Vendor guidance: add motion blur in post if the generation lacks it. — [Higgsfield blog](https://geo.higgsfield.ai/blog/how-to-add-motion-blur-depth-of-field-ai-video) (vendor)

**Upscaling**
- Generate at the model's native resolution and upscale only the final picked clips, for example hero shots at 4x in Topaz. — [LTX Studio: how to upscale AI videos](https://ltx.studio/blog/how-to-upscale-ai-videos) (vendor)
- Topaz offers a cloud upscaler (Astra) aimed at GenAI video. — [Topaz: creative video upscaler](https://www.topazlabs.com/tools/creative-video-upscaler)
- Magnific's docs route real footage or specific problems to Topaz, and AI-generated video with creative reinterpretation to Magnific. — [Magnific video upscaler docs](https://www.magnific.com/ai/docs/video-upscaler) (vendor)
- Caution: Topaz's Iris face model is tuned for real footage and can over-sharpen synthetic skin, which amplifies the waxy look. — [invideo FAQ: Topaz settings](https://invideo.io/faq/what-are-the-best-topaz-video-ai-settings-for-fixing/) (vendor; unverified)

### Inferences
- A sensible beginner finishing stack, ordered from the sources: conform fps → (optional) upscale → match colour to the hero camera shot on scopes → slight softening → lens and film effects (halation/vignette) → grain applied last and evenly across both real and AI shots. Grain last is what unifies the texture.
- Applying the *same* Film Look Creator or grain node to real and AI shots (for example on a timeline or group node) helps them read as one camera.

### Gaps
- No sourced numbers for matching lens distortion, vignette or chromatic aberration on AI shots. Nuke's LensDistortion / STMap workflows were not covered in this pass.
- No authoritative Topaz Starlight/Proteus parameter values were found.
- FilmConvert grain-matching specifics were not retrieved.

## Fixing waxy skin and re-applying the real actor

### Takeaway
Sources agree that plastic skin comes from the generator smoothing away pores and micro-detail. Sharpening cannot restore detail that was never rendered. The robust fix is to keep the real actor's pixels: mask the original plate (Magic Mask, roto, or key) over the AI environment or relit result, and let the AI change only what you asked for. Direct, settings-level tutorials for this were not found.

### Cited Findings
- AI video looks plasticky because models smooth away fine skin texture (pores, micro-detail) while over-resolving edges. — [invideo FAQ: plasticky AI video](https://invideo.io/faq/why-does-ai-generated-video-look-plasticky-and-how-do/) (vendor)
- Sharpening filters alone can't restore texture the model never rendered. They only add noise or harsh edges. — [invideo FAQ: fix plasticky skin](https://invideo.io/faq/how-do-you-fix-plasticky-or-waxy-looking-skin-in-ai/) (vendor)
- Mask-plus-reference workflows let you decide which original footage survives a model pass, because details can change in unrequested ways. — [ProVideo Coalition](https://www.provideocoalition.com/is-this-the-future-of-filmmaking/)
- Hybrid productions comp plates and generated environments, then clean, track and grade them as one image. AI also does pass extraction and relighting, and the outputs are refined in comp. — [CGW: Compositing in the Age of AI-Enabled VFX, 2026](https://www.cgw.com/Press-Center/Web-Exclusives/2026/Compositing-in-the-Age-of-AI-Enabled-VFX.aspx) (page returned 403. Content is from the search summary only.)
- Resolve's AI Face Refinement is Studio-only. Magic Mask is a masking tool and is "not perfect" per a user report. — [search summary: Skillshare / CineD](https://www.cined.com/quick-fix-everyday-ai-masking-applications-in-post-production/)
- Image-domain skin texture tools exist, for example Magnific/Freepik's AI Skin Enhancer for "plastic skin". These are vendor products. — [Magnific blog](https://www.magnific.com/blog/how-to-fix-plastic-skin-ai-skin-enhancer/)

### Inferences
- Practical recipe (inferred, not sourced as a single tutorial): keep the camera-original plate on V1, put the AI environment or relit version below or above it, and isolate the actor (or just the face and skin) from the *original* with Magic Mask or roto. Composite that over the AI layer, soften and choke the matte edge, then grade the original actor to the new environment's light. This only works when the AI pass did not move the camera or actor (environment swap or relight, not regeneration). Hence the advice to keep camera moves stable and make one change per pass.
- When the face itself must stay AI-generated, add grain and a gentle texture pass rather than sharpening. Avoid face-restoration models tuned for real footage.

### Gaps
- No fxguide, Befores & Afters or Foundry article with a step-by-step "re-apply original face over AI relight" workflow was found.
- No sourced Magic Mask settings (quality mode, refine, matte finesse values) for this use.

## Continuity across many generated shots

### Takeaway
Lock project frame rate and look first. Grade every AI shot to one hero reference. Make one change per generation. Pin keyframes or reference images so environments stay consistent. Real-plate anchoring (a small practical set, with AI generating the wider world) gives the most continuity.

### Cited Findings
- Model-to-model and generation-to-generation colour variance is the main threat to a cohesive look. Use one hero-clip LUT or grade and one reference still for all shots. — [invideo FAQ](https://invideo.io/faq/how-do-you-use-color-grading-to-unify-inconsistent-ai/) (vendor)
- Pin keyframe images in Aleph, and choose the widest, clearest keyframe for environment changes. — [Scenario](https://help.scenario.com/en/articles/runway-aleph-the-essentials/); [Runway Help](https://help.runwayml.com/hc/en-us/articles/52150503729171-Aleph-2-0-Prompting-Guide)
- Make one change per attempt rather than stacking many changes. — [Seedance blog](https://www.seedance.tv/blog/runway-aleph-green-screen)
- Hybrid approach: a small practical set covers the tight action and AI generates the wide world. Some workflows read plate camera motion so generated environments track the real camera rather than drifting. — [invideo FAQ: AI set extension](https://invideo.io/faq/how-is-ai-used-to-extend-practical-film-sets-in-a-hybrid/) (vendor); practitioner post via search summary (LinkedIn, unverified)
- Light consistency: the subject's light must match the intended environment, or even a perfect key looks pasted on. — [Seedance blog](https://www.seedance.tv/blog/runway-aleph-green-screen)
- On-set charts keep shots within a sequence consistently white-balanced and exposed. — [ACESCentral](https://community.acescentral.com/t/video-plate-neutralization-for-vfx-cg-integration-using-a-macbeth-chart/4561)

### Inferences
- Keep a "look bible": hero environment stills, lighting direction (taken from the chrome ball), time of day, lens/focal-length notes per shot, and the approved grade. Feed the same reference images and prompt wording to every generation in a scene.

### Gaps
- No VFX-supervisor talk on continuity management in AI-heavy sequences was retrieved. Befores & Afters and fxguide coverage of 2025–26 hybrid shows was not directly reached.
