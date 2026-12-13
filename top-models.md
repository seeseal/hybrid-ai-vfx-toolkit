# Top AI models by job — stills and video

Checked 12 December 2026. Picks come from three sources: what each platform's own catalog recommends the model for (Higgsfield and Magnific), the research report in `reports/`, and the six tutorials behind the SOP. They are not from side-by-side tests by this team; replace a pick when your own project logs say otherwise.

Prices are Higgsfield credits (live quotes). Video prices are for a 10-second clip made from text; clips that use your footage as a reference cost more. See `model-costs.md` for both platforms.

## Stills

| Job | First pick | Why | Backup | Cost per image |
|---|---|---|---|---|
| Look frame: put the actor's real frame into a new place | **Seedream 5.0 Pro** | Edits a supplied image and leaves the rest alone; has inpaint; used in the tutorials | Seedream 5.5 when you need 4K | 2.5 (2K) |
| Character sheet (front, back, profiles) | **Seedream 5.5** | Higgsfield's catalog names it for character sheets and face edits on real photos | Nano Banana Pro | 2.5 (4K) |
| Photoreal images with many references (set + props + actor) | **Nano Banana 3** | Up to 14 image references, up to 8K, masked edits; Magnific ranks it first | Nano Banana Pro (14 refs, 4K) | 0.75 (2K) |
| Environment plate from text only | **Nano Banana 3** | General-purpose first pick on Magnific | Soul Location, Cinema Studio Image 2.5 | 0.75 (2K) |
| Cinematic concept stills, moodboards | **Soul Cinema** | Built for film-look stills | Cinema Studio Image 2.5 (to 4K) | not quoted |
| Posters, thumbnails, anything with text | **GPT Image 2.6** | Best text rendering and layout; default model on Higgsfield | Ideogram 4.5 | 1.75 (2K) |
| A new photoreal person from text | **Soul 2.0** | Made for realistic people and fashion portraits | Nano Banana 3 | not quoted |
| Logos, icons, vectors | **Recraft V4.1** | Real vector output | Ideogram Vector (Magnific) | not quoted |
| Fast, cheap drafts | **Nano Banana 2** | Quick and good enough to test an idea | Seedream 5.0 Flash | 2 (2K) |

## Video

| Job | First pick | Why | Backup | Cost per 10 s |
|---|---|---|---|---|
| Transform your footage: new environment, new light, keep the actor and camera move | **Seedance 2.5** | Takes footage + look frame + audio together; keeps lip-sync; up to 30 s and 4K | Runway Aleph 2.0 (outside these platforms) | 30 at 480p, 70 at 720p, 160 at 1080p, 280 at 4K |
| Cheap drafts of the same | **Seedance 2.5 Flash** | Same controls, lower price; note a Flash draft cannot be finalised to 1080p/4K | Seedance 2.0 Mini | 20 at 480p, 50 at 720p |
| Image to video on a budget (B-roll, inserts) | **Kling 4.0** | About a quarter of Seedance's price at 1080p; goes to 4K | Kling 4.0 Flash (15 at 720p) | 25 at 720p, 37.5 at 1080p, 90 at 4K |
| Motion transfer: keep a performance, swap the character or outfit | **Genjutsu** (Higgsfield) | Built for it; keeps body movement, camera and audio | Illusion (Magnific) | not quoted (needs a source clip) |
| Several shots in one generation | **MAGI-2** | Multi-shot sequences from one prompt | Seedance 2.5 multishot (up to 6 shots) | 25 at 1080p |
| Quick staging and motion tests | **MiniMax H3 Max** | Fast 5–15 s drafts with references | Wan 2.6 (15) | 25 at 768p |
| Relighting a real actor properly | **Beeble SwitchLight 3** (outside these platforms) | Separates the footage into passes and relights with real light maps | Seedance 2.5 relight pass; Magnific video relight | see `model-costs.md` |
| Lip-sync onto finished video | **Sync Lipsync 3** | Dedicated lip-sync | Seedance 2.5 with a vocals-only audio reference | not quoted |
| Upscale the final picks | **Topaz** | Dedicated video upscaler | Bytedance Video Upscale; Seedance draft finalise | not quoted |
| Cut the actor out (matte) | **Video Background Remover** | One step on Higgsfield | DaVinci Resolve Magic Mask | not quoted |
| HDR / EXR output for a colourist | **Luma Ray3.2 Modify** (outside these platforms) | Only one here with 16-bit HDR output | — | — |

## Rules of thumb
- Draft on the cheap tier, finish on the expensive one. Never explore at 4K.
- One model per job in a project. Mixing models mid-scene changes skin and grain.
- A model that is "top" in general can still fail on your actor. Test one real shot first.

---
Made by Seeseal and Claude.
