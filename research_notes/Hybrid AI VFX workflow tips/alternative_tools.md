# Alternative and Complementary AI Tools for Hybrid Live-Action VFX (environment replacement and AI relighting), as of Dec 2026

Research note: ~16 tool calls. Several official pages (Luma learning center, CG Channel, Autodesk features page) returned 403/404, so some specs come from API resellers such as RunComfy, fal, and Replicate. These are flagged as such. Seedance 2.5 itself was not in scope. The "pick over Seedance" points are inferences from each tool's documented strengths.

## 1. Runway Aleph (Aleph 2.0 + Edit Studio)

### Takeaway
Aleph 2.0 launched on May 21, 2026, in Runway's Edit Studio. It is a prompt plus reference-frame video editor that accepts clips up to 30 s, outputs up to 1080p, and explicitly targets background/location swaps and relighting (time of day, softening harsh light). Pick it for localized or multi-shot edits that should stay close to the original plate.

### Cited Findings
- Aleph 2.0 and Edit Studio were announced May 21, 2026. They are on all paid Runway plans, in the desktop web app. — [Runway news](https://runway.com/news/introducing-aleph-2-and-edit-studio)
- Stated capabilities: change the background to a different setting or location, relight (soften harsh lighting, change time of day, change mood), swap products and colorways, remove distractions, restyle, and fix shoot issues. — [Runway news](https://runway.com/news/introducing-aleph-2-and-edit-studio)
- "Give Aleph 2.0 a frame with the edit you want" means an edited still guides the video. You can preview a change as an image before generating video. One edit can apply across multiple shots or scene changes. "Localized edits" keep the rest of the video close to the original. — [Runway news](https://runway.com/news/introducing-aleph-2-and-edit-studio)
- Clip length is up to 30 s and resolution is 1080p (official). — [Runway news](https://runway.com/news/introducing-aleph-2-and-edit-studio); 30 s also listed by [Cloudflare model page](https://developers.cloudflare.com/ai/models/runwayml/aleph-2/)
- Reseller API specs: 2–30 s input, file under 16 MB, up to 1080p, up to 5 keyframe reference images each pinned to a timestamp, optional outpaint to another aspect ratio (16:9 ... 21:9), 1,000-character prompt cap, seed control, $0.369 per second of source video (a 30 s clip is about $11.07). The page also recommends one change per run. — [RunComfy Aleph 2](https://www.runcomfy.com/models/runwayml/runway-aleph-2/video-to-video)
- The original Aleph model identifier is retired on the current Runway API. A user report from Oct 2025 said the original Aleph rejected clips over 5 s. This is OUTDATED and applies to Aleph 1 only. — [RunComfy search snippet](https://www.runcomfy.com/models/runwayml/runway-aleph-2/video-to-video); [Adobe community post](https://community.adobe.com/feature-requests-405/video-runway-aleph-1479617)
- Plan tiers (Plus, Pro, Ultimate) differ in credits and priority. Exact credit allowances were not found. — [Coverr](https://coverr.co/ai/models/runway-aleph-2-0)

### Inferences
- Choose Aleph 2.0 over Seedance video-to-video when you need: (a) long takes up to 30 s in one pass, (b) the actor and performance to stay untouched while only background or light changes ("localized edits"), (c) one look applied consistently across several shots, or (d) timestamped keyframe stills painted in Photoshop or an image model to lock the look.
- Workflow tip: make one change per pass (for example, environment first, then relight in a second pass). Generate an image preview first to save credits.
- 1080p is the ceiling. For 4K delivery, plan an upscale, or composite the original-resolution actor back over the AI plate using a matte.

### Gaps
- Official Runway credit cost per second for Aleph 2.0 in the web app (subscription credits) was not found. Only the reseller API price was.
- No independent review of Aleph 2.0 relighting quality was found.

## 2. Luma Modify Video (Ray3.2)

### Takeaway
Luma's Modify Video now runs on Ray3.2. It has the most explicit structure controls of the hosted tools: a structure-adherence slider, skeletal pose tracking for up to 8 people, up to 16 keyframes, face-expression transfer, face tracking for lip sync, and HDR/EXR output. Clips are short: 20 s at 24 fps, 15 s at 30 fps, 7 s at 60 fps.

### Cited Findings
- Ray3.2 controls: Motion (preserve body and camera dynamics), Structure (strong vs. loose adherence to the source's shapes and composition), Characters/Poses (up to 8 skeletal figures), Blocking (looser placement), Multi-Keyframe (up to 16 per clip), Expressive Facial Performance (up to 8 faces), Performance Tracking. Face tracking must be ON to preserve lip sync and dialogue timing. — [Luma Ray3.2 page](https://lumalabs.ai/ray3-2)
- Input length depends on frame rate: 24 fps up to 20 s, 30 fps up to 15 s, 60 fps up to 7 s. Formats are .mp4, .mov, .wmv. — [Luma Ray3.2 page](https://lumalabs.ai/ray3-2)
- Output is native 1080p in every mode. Options are 360p, 540p, 720p (default), and 1080p. — [Luma Ray3.2 page](https://lumalabs.ai/ray3-2)
- Credits: 5 s costs 180 (360p), 240 (540p), 360 (720p), or 720 (1080p). 10 s costs 360, 480, 720, or 1440. HDR is 2x SDR. HDR + EXR is 3x. — [Luma Ray3.2 page](https://lumalabs.ai/ray3-2)
- Luma's stated limitations: heavy camera shake, very fast or chaotic action, blurry, dark, or low-res footage, crowded or overlapping subjects, and occluded faces or bodies. Works best with steady or smooth camera moves, sharp well-lit footage, and a subject that stands apart from the background. — [Luma Ray3.2 page](https://lumalabs.ai/ray3-2)
- OUTDATED: the Ray2-era limits were a 10 s upload and 100 MB on the API. — [Luma API docs](https://docs.lumalabs.ai/docs/modify-video); [Luma learning hub](https://lumalabs.ai/learning-hub/modify-video-dream-machine)
- Third-party access (Runware) lists 1–6 frame images plus a single source video for Ray3.2. — [Runware docs](https://runware.ai/docs/models/luma-ray3-2)

### Inferences
- Pick Luma over Seedance when dialogue lip sync must survive (face tracking), when multiple actors need pose locking, or when you need HDR/EXR deliverables for grading and compositing.
- Shoot for it: use a stable camera, good exposure, and separate the actor from the background. Avoid shaky handheld and smoke-heavy plates. Shoot 24 fps to get the longest 20 s window.
- Use Structure "strong" for an environment swap that must keep architecture and blocking. Use loose for stylized reinterpretation.

### Gaps
- The Ray3.2 release date was not found. The Ray3.2 "controls & workflows" article returned 404.

## 3. Beeble (SwitchLight 3.0, Beeble Studio)

### Takeaway
Beeble converts footage into PBR passes (normals, base color/albedo, roughness, metallic, specular, alpha, depth) with its SwitchLight 3.0 video model. You then relight inside Beeble's Editor (HDRI and point lights), or in Nuke, Blender, or Unreal via plugins. The desktop Beeble Studio runs locally at 4K and exports 16-bit multichannel EXR. It is the most "VFX-pipeline" relighting option and complements, rather than replaces, generative video-to-video.

### Cited Findings
- SwitchLight 3.0 was announced Nov 2025. It is a true video model that processes multiple frames together, unlike 2.0, which worked frame by frame and needed a deflicker step. The training dataset is 10x larger. It claims better detail (wrinkles, hair, fabric) and fixes green-tinted normals on heads. Quality claims are vendor statements with no third-party benchmarks. — [Digital Production](https://digitalproduction.com/2025/11/11/beeble-launches-switchlight-3-0.md)
- Beeble Studio (desktop) was covered Dec 17, 2025. It runs locally on an Nvidia GPU and is Windows-only "for now". It handles 4K, sequences up to 1 hour (~100,000 frames), and unlimited local rendering. Features include a render queue and a deflicker toggle. Passes are normals, base color, roughness, metallic, specular, alpha, and depth, in multichannel 16-bit EXR. — [CineD](https://www.cined.com/beeble-studio-launches-with-local-4k-ai-relighting-and-switchlight-3-0-engine/)
- The built-in Beeble Editor offers real-time relighting in a 3D environment with HDRI environment lighting and point lights. Plugins exist for Nuke, Blender, and Unreal Engine. No DaVinci Resolve integration as of that article. — [CineD](https://www.cined.com/beeble-studio-launches-with-local-4k-ai-relighting-and-switchlight-3-0-engine/)
- Pricing (Dec 2025): Indie is $500/yr or $60/mo, with commercial use limited to organizations under $200k annual revenue. Standard is $3,000/yr or $400/mo, with no revenue cap and team licensing. Enterprise is also available. — [CineD](https://www.cined.com/beeble-studio-launches-with-local-4k-ai-relighting-and-switchlight-3-0-engine/). A free non-commercial plan was also mentioned. — [Broadcast Now / search snippet](https://www.broadcastnow.co.uk/production-and-post/beeble-launches-switchlight-20/5206559.article)
- The VFX Pass Generator lists an 8-pass set including alpha and depth. Plugins import passes "in one step" with no shader building. — [Beeble VFX Pass Generator](https://beeble.ai/features/vfx-pass-generator)
- Spec detail: the web pass output stores normal, base color, metallic, roughness, specular, and alpha as 8-bit (PNG/MP4), with depth as 16-bit float EXR. Normals are object-space (OpenGL). The desktop EXR path bundles all passes. — [Beeble VFX Pass Generator (via search summary)](https://beeble.ai/features/vfx-pass-generator)
- Nuke plugin (June 2026 article): expects one stream with layers Source, Normal, Basecolor, Roughness, Specular, and Metallic. A "PBR Packer" helper packs those six inputs. Depth and alpha are not listed as PBR-stream inputs. — [Digital Production, Beeble Nuke plugin](https://digitalproduction.com/2026/06/01/beeble-nuke-plugin-relight-with-passes/)
- No dedicated After Effects plugin was confirmed. — (search finding; third-party listings only)
- Beeble's earlier "Validate in your pipeline" coverage advised thorough in-pipeline testing before adoption. — [Digital Production](https://digitalproduction.com/2025/07/04/beeble-ai-relighting-steps-up-validate-in-your-pipeline/)

### Inferences
- How it helps hybrid AI shots: shoot the actor on gray, flat, or neutral light (or green screen). Run Beeble to get alpha plus PBR passes. Generate the environment with Seedance, Aleph, or a still or plate model. Then relight the actor in Nuke, Blender, or Unreal (or Beeble Editor) using an HDRI derived from the generated environment, so the key direction and color match. Flat, evenly lit footage is an inference-friendly input because it minimizes baked shadows in the albedo estimate. Beeble's sources did not explicitly document a "gray footage" use case, so treat this as a best-practice inference.
- Pick Beeble over Seedance video-to-video when the actor's identity, performance, and pixels must stay untouched and only light should change. Generative video-to-video re-renders the actor and can drift face or wardrobe.
- The alpha pass doubles as a matte for keeping the real actor over a generated background.

### Gaps
- No 2026 pricing update found. Mac/Linux support status in 2026 is unknown.
- No independent quality benchmark found.
- No source explicitly documenting best practice for "gray/flat-lit" capture with Beeble.

## 4. Autodesk Flow Studio (formerly Wonder Studio)

### Takeaway
Flow Studio replaces a filmed actor with a CG character and auto-extracts motion capture, camera track, alpha masks, clean plates, and character passes. These are exportable (mainly via USD) to Maya, 3ds Max, Blender, and Unreal. Camera Track and Clean Plate are also offered as standalone tools, which makes it useful as a tracking and cleanup utility in AI compositing even without character replacement.

### Cited Findings
- It automatically generates motion capture data, camera tracking, alpha masks, clean plates, and character passes, all editable in Maya, 3ds Max, or other 3D tools. — [Autodesk Flow Studio overview](https://www.autodesk.com/products/flow-studio/overview.html)
- Exports to Maya, Blender, Unreal Engine, and 3ds Max via USD. Camera track extraction includes motion and focal length. — [Autodesk Flow Studio](https://www.autodesk.com/eu/products/flow-studio/overview) (search-snippet level; the features page returned 403)
- Camera Track and Clean Plate are available as standalone tools without processing whole projects. Pricing lists "Standalone Camera Tracking & Clean Plate" as a plan feature, but which tier includes it could not be confirmed. — [Autodesk Flow Studio features (CA)](https://www.autodesk.com/ca-en/products/flow-studio/features) (via search snippet)

### Inferences
- Pick Flow Studio when the goal is replacing the actor with a CG creature or robot (Seedance would re-generate the whole frame). Alternatively, use its standalone camera track and clean plate to place CG or 3D environments behind the real actor.
- Tip: export the camera track to Blender or Unreal, build or populate a 3D environment there (possibly textured from AI-generated stills), render a background plate with the matched camera, then composite the actor using Flow's alpha masks.

### Gaps
- 2026 changes, exact export formats for the camera (USD vs. FBX), and current pricing were not confirmed. The official features page returned 403.

## 5. Lightcraft Jetset (iPhone virtual production) and Spark

### Takeaway
Jetset turns an iPhone or iPad into a real-time tracked virtual-production camera. It records the original footage, live composites, LiDAR depth maps, and full tracking data for post. That data gives AI compositing a solved camera and depth, and lets you previs the generated environment live on set.

### Cited Findings
- Jetset features: AI-driven compositing with keying tools, real-time camera tracking, and take logging with metadata. Its most recent listing update was Jan 22, 2026. — [SourceForge listing](https://sourceforge.net/app/lightcraft-jetset/iphone/) (aggregator)
- After linking, Jetset records original footage, real-time composites, LiDAR depth maps, and full tracking data for post-production. — [Digital Production, Apr 2025](https://digitalproduction.com/2025/04/03/lightcraft-jetset-update-virtual-production-goes-pocket-sized/)
- Spark / Spark Forge (announced SIGGRAPH 2025) uses Jetset shot metadata and OpenTimelineIO exports to automate tracking, shot building, and compositing. It generates scripts for Blender, Unreal, Nuke, Maya, Fusion, and SynthEyes. Release was planned for 2026. — [CineD](https://www.cined.com/lightcraft-technology-promises-to-fundamentally-change-filmmaking-with-new-spark-platform/); [Newsshooter](https://www.newsshooter.com/2025/08/08/lightcraft-technologies-spark/)
- A critic noted limited specifics on how its AI differs from existing tools. — [CineD](https://www.cined.com/lightcraft-technology-promises-to-fundamentally-change-filmmaking-with-new-spark-platform/)

### Inferences
- Use Jetset when the hybrid shot has a moving camera. The tracked camera lets you render or generate a background that parallaxes correctly, and the LiDAR depth helps place a generated environment and do depth-based grading or fog. The live composite doubles as previs: frame the actor against a rough version of the AI environment (for example, a Gaussian splat or 3D blockout) so eyelines and lighting direction match the eventual plate.
- The Jetset composite or previs render can also be fed to video-to-video models as a structure or reference guide.

### Gaps
- Whether Spark shipped publicly in 2026 is UNVERIFIED (no 2026 launch article found). Jetset pricing tiers were not researched.

## 6. Other models with video-to-video or reference control: Kling O1, Veo / Gemini Omni, Wan VACE

### Takeaway
Kling O1 (Dec 2025) offers prompt and reference-image editing of existing video, including background replacement while preserving the foreground. Google's Vertex video-editing endpoint (gemini-omni models) accepts an input video of 3–15 s and outputs up to 4K. Veo 3.1 in Flow adds Insert/Remove object. Wan VACE in ComfyUI is the open, local option, with depth, pose, or canny control videos plus a reference image.

### Cited Findings
- Kling O1 was released Dec 1, 2025. Workflow: upload footage, describe the change, add a reference image. Background removal and replacement are listed edit types. — [VEED](https://veed.io/ai-models/video-to-video/kling-o1-vid2vid)
- References are addressed in the prompt as @Image1, @Image2 (and the source clip as @Video1 on fal). It replaces scenes while preserving foreground subjects. Replicate lists up to 4 total element and style references. — [Scenario help](https://help.scenario.com/articles/3906786894-kling-o1-family-the-essentials); [fal](https://fal.ai/models/fal-ai/kling-video/o1/video-to-video/edit); [Segmind](https://www.segmind.com/models/kling-o1-video-to-video-edit); [Replicate](https://replicate.com/kwaivgi/kling-o1)
- Google Vertex AI video editing ("insert objects into videos"): takes an input video plus a text prompt via Cloud Storage. Models are `gemini-omni-1.2-flash` (no preview label; 3–15 s), `gemini-omni-1.1-flash-preview`, and `gemini-omni-flash-preview` (3–10 s). Input length must match output length. Output is 360p, 720p, 1080p, or 4K (720p only on the oldest preview). It accepts up to 2 reference images and a seed. The page does not state whether input must be AI-generated or can be real footage. — [Google Cloud docs](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/insert-objects-into-videos)
- Veo 3.1 in Flow (Oct 2025): Insert object with an optional position box. Google says it handles shadows and scene lighting. Remove was rolling out. Edit modes can't be applied to extended clips. Originals are kept in History. — [Google blog](https://blog.google/technology/ai/veo-updates-flow/); [Flow help](https://support.google.com/flow/answer/16935718)
- Wan 2.1 VACE (official ComfyUI template) takes a reference image plus a preprocessed control video (depth). You can swap in Canny, Depth, Lineart, or OpenPose preprocessors to change structure strictness. 14B and 1.3B checkpoints exist. — [ComfyUI docs](https://docs.comfy.org/tutorials/video/wan/vace); [Stable Diffusion Art](https://stable-diffusion-art.com/?p=18388)
- A Wan 2.2 VACE workflow uses Depth Anything v2 per-frame depth to guide structure and motion. This is a third-party workflow. — [RunComfy](https://www.runcomfy.com/comfyui-workflows/wan-2-2-vace-in-comfyui-pose-driven-motion-video-workflow)

### Inferences
- Kling O1: a good alternative to Seedance for quick prompt-plus-reference background swaps where the foreground should be preserved.
- Vertex gemini-omni-1.2-flash: the notable option if 4K output from an edit endpoint is required, but it is limited to 15 s and needs a GCP setup.
- Wan VACE: pick it when you need full control and local processing, with no content filters or credits. Feed a depth pass of the real plate (or Jetset LiDAR depth) as the control video so the generated environment keeps the plate's geometry and camera move. Then comp the real actor back with a matte.

### Gaps
- Kling successors in 2026 (e.g., Kling 2.6/3.x or O-series updates) and their limits were not verified. No official Kuaishou docs were found.
- The current Wan version (2.5/2.6 or later) and VACE status as of Dec 2026 were not verified.
- No official Veo pricing or edit limits for real uploaded footage in Flow were found.

## 7. Matting / rotoscoping to keep the real actor untouched

### Takeaway
Standard hybrid practice: pull a matte of the actor (Resolve Magic Mask 2, SAM 3 / 3.1 plus a matting model for hair, ONYX Ai Matte, Beeble's alpha pass, or Flow Studio alpha masks). Generate or replace only the background, then composite the original-pixel actor back on top. This avoids generative drift of face or wardrobe and keeps native resolution.

### Cited Findings
- Magic Mask 2 (Resolve, Studio only) uses click-based include/exclude prompts with forward/reverse tracking from a reference frame. — [mask refinement notes, Jan 2026](https://atulsingh-nikki.github.io/obsidian-notes/2026/01/18/mask-refinement-premiere-resolve.html) (personal blog, medium reliability)
- Resolve lacks traditional frame-by-frame roto. — [Storyblocks](https://www.storyblocks.com/resources/blog/how-to-rotoscope-in-davinci-resolve)
- Meta SAM 3 / SAM 3.1 provides promptable video segmentation. Suggested practice is to feed SAM's binary mask into a matting model (MatAnyone 2, VideoMaMa) for soft hair edges. — [AIFilms blog](https://studio.aifilms.ai/blog/sam-3-open-source-promptable-video-segmentation-vfx); [Scenario SAM 3.1](https://help.scenario.com/articles/1128251817-sam-3-1-video-by-meta); [Roboflow changelog June 2026](https://docs.roboflow.com/reference/changelog/changelog/june-2026/sam-3-point-prompting-and-video-tracking-in-workflows)
- ONYX Ai Matte (Mar 2026) is a GPU add-on for Resolve and Nuke that auto-generates masks, as an alternative to Magic Mask. — [CG Channel](https://www.cgchannel.com/2026/03/onyx-ai-matte-automatically-generates-masks-from-video-footage/)
- Beeble outputs an alpha pass, and Flow Studio outputs alpha masks and clean plates. — [CineD](https://www.cined.com/beeble-studio-launches-with-local-4k-ai-relighting-and-switchlight-3-0-engine/); [Autodesk](https://www.autodesk.com/products/flow-studio/overview.html)

### Inferences
- Recommended pipeline: (1) matte the actor at native resolution, (2) generate the background with Seedance, Aleph, Luma, or Wan, using the plate or a clean plate as input, (3) optionally relight the actor with Beeble to match the new environment, (4) composite, adding a light wrap, matched grain, and defocus. This beats a full-frame video-to-video pass when face fidelity, lip sync, or 4K delivery matter.
- Runway's own matting tool (Remove Background / Green Screen) was not researched in this pass. See Gaps.

### Gaps
- No official Blackmagic release notes on Magic Mask 2 or Resolve 21 were fetched. The Studio-only claim comes from a secondary source.
- Runway's current matting / green-screen tool specs were not researched.
- Some search-result pages on matting accuracy and VRAM looked like low-quality SEO content and were excluded.
