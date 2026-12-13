# Shot Prompt Sheet: S__ _SH__

One copy per shot. Save it next to the shot's files as `S01_SH03_prompt-sheet.md`.
Fill sections 1–4 before the first generation. Add a row to section 6 after every attempt, including the bad ones.

| Field | Fill in |
|---|---|
| Project | |
| Shot ID | |
| Path (A environment replacement / B relight / A+B) | |
| Clip length (whole seconds, 4–30) | |
| What this shot must show, in one sentence | |
| Written by / date | |

## 1. References and their jobs

Give every reference **one** job. If a reference has no clear job, leave it out, because extra references make the result less stable.
Number the tags in the order things first appear on screen.

| Tag | File | Its single job | Do NOT take from it |
|---|---|---|---|
| @Video 1 | | Actor, performance, timing and camera move | |
| @Image 1 | | (e.g. location and lighting only) | (e.g. framing and camera angle) |
| @Image 2 | | | |
| @Image 3 | | | |

Checks before uploading:

- [ ] Source clip is MP4 (H.264), cropped to the final framing, with audio, and within the platform's size limit
- [ ] The clip starts and ends on a shot boundary (no cut in the middle of a shot)
- [ ] Look frame is approved and is no larger than the output resolution
- [ ] Cost quoted on the platform before running: ______ credits per draft

## 2. The six prompt layers

Write plain sentences. One change per pass: if you are swapping the location **and** changing the light and it fails, split it into two passes.

| # | Layer | What to write | Your text |
|---|---|---|---|
| 1 | Style line | One sentence that starts with the edit word (edit / replace / relight) and says what changes, from A to B | |
| 2 | Performance | What the actor does, beat by beat with seconds. Describe only what is already in the footage | |
| 3 | Location | Where we are. Name the reference that shows it | |
| 4 | Look and light | Light source, which side of the face it hits (camera-left / camera-right), colour temperature, hard or soft, skin texture | |
| 5 | Camera | Shot size and the move, as shot. Say that it follows @Video 1 | |
| 6 | Sound | Keep the original audio and lip-sync, or what to add. Say "no music" if you want none | |

## 3. The "keep unchanged" line

Write it once, in full. List everything the model must not touch.

```
Keep unchanged: 
```

Usual items: face and likeness, expressions, body and pose, wardrobe, props in hand, lip movement, timing, framing, camera move.

## 4. Full prompt as sent

Paste the complete prompt here, exactly as it was sent. If you change it, add the new version below and keep the old one.

**v1**

```

```

**v2** (what changed and why: ______________________)

```

```

## 5. Draft settings

Drafts are for testing. Stay at 480p until a take is approved.

| Setting | Value |
|---|---|
| Platform | |
| Model + version | |
| Mode (edit / reference) | |
| Resolution | 480p |
| Duration | |
| Aspect ratio | |
| Seed (if the platform shows it) | |

## 6. Result notes per attempt

One row per attempt. Rate each check `ok` or `bad`. Change one thing at a time so you know what made the difference.

| # | Prompt version | What I changed | Face | Lip-sync | Camera | Light side | Skin | Edges / hands | Credits | Output file | Keep? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | v1 | first try | | | | | | | | | |
| 2 | | | | | | | | | | | |
| 3 | | | | | | | | | | | |
| 4 | | | | | | | | | | | |
| 5 | | | | | | | | | | | |

If the same problem shows up three times in a row, stop and ask a teammate before spending more credits.
Anything that cost more than one extra attempt goes into `mistake-log.md`. Entry ID: M-___

## 7. Final settings

Fill in once a draft is approved.

| Setting | Value |
|---|---|
| Approved attempt # | |
| Approved by / date | |
| Draft ID and the date it expires | |
| Final resolution (720p / 1080p / 4K) and why | |
| Credits for the final render | |
| Total credits for this shot (drafts + final) | |
| Final file | |
| QC checklist passed (SOP section 4)? | |
| Notes for finishing (composite, grade, grain) | |
