# Mistake Log

One running log for the whole team. Newest entry at the bottom.
Log a mistake the same day it happens, while the files and the prompt are still easy to find.

## How to use it

1. Copy the empty entry at the bottom of this file and paste it above the "Empty entry" heading.
2. Give it the next ID: `M-001`, `M-002`, and so on. Never reuse or renumber an ID.
3. Fill in every row. If you don't know something, write `unknown`.
4. Evidence is required. Link the actual frame or clip, and paste the exact prompt that was used, word for word. An entry with no evidence can't be checked later.
5. Write the rule as one line that someone could tick off on a checklist. Then add it to the SOP checklist and tick the box at the bottom of the entry.
6. Link the entry from section 8 of that project's `project-log.md`.

This log is for fixing the process, so describe what happened and leave out who is to blame.

Stages: **plan** (concept, look frames before the shoot, shot list) · **shoot** (on set) · **generate** (look frames and video generation) · **finish** (composite, grade, grain, sound, delivery).

## Index

Add one line per entry so people can scan the log.

| ID | Date | Project | Stage | The rule it became |
|---|---|---|---|---|
| | | | | |

---

## EXAMPLE ENTRY (FICTIONAL)

This entry is made up. The project, files, prompt and numbers are not real. It is here only to show how much detail an entry needs. Do not count it in any totals.

### M-000 (EXAMPLE): Output snapped to the look frame's camera angle

| Field | Entry |
|---|---|
| ID | M-000 (example, fictional) |
| Date | 2099-01-15 |
| Project | Example Project |
| Shot | S02_SH04 |
| Stage | generate |
| What happened | The source clip is a slow push-in on the actor. In the draft, the camera stayed locked on the wide angle of the look frame, and the actor's face changed after about 3 seconds. |
| Evidence: frame | `Example Project/frames/S02_SH04_v02_draft480_frame072.png` |
| Evidence: clip | `Example Project/drafts/S02_SH04_v02_draft480.mp4` |
| Cause | The prompt gave @Image 1 no job, so the model copied its framing as well as its light. The look frame was also a wider shot than the footage. |
| Fix that worked | Gave each reference one job, described the camera move in words, and added a line saying the framing of @Image 1 must not be used. Attempt 4 followed the push-in. |
| The rule it becomes | Every reference gets one named job in the prompt, and the prompt says the camera follows @Video 1 only. |
| Cost of the mistake | 90 credits (3 wasted drafts at 480p), 1.5 hours |
| Logged by | Example Person |

**Exact prompt used (the one that failed):**

```
Edit @Video 1. Put the man in the warehouse from @Image 1 at night.
Cinematic, moody, 35mm film look.
```

**Prompt after the fix** (optional, but useful):

```
Edit @Video 1. Replace the gray background with a warehouse at night.
@Video 1 is the only source for the actor, his performance, timing and camera move.
Use @Image 1 for the location and the lighting only. Do not use its framing or camera angle.
Camera: slow push-in from medium shot to close-up, exactly as in @Video 1.
Keep the actor's face, expressions, wardrobe and lip movement unchanged.
```

- [x] Rule added to the SOP checklist (section: 3.3 video generation), on 2099-01-16

---

## Entries

Paste new entries below this line, oldest first.

---

## Empty entry (copy from here down)

### M-___: ______________________________ (short title)

| Field | Entry |
|---|---|
| ID | M-___ |
| Date | |
| Project | |
| Shot | |
| Stage (plan / shoot / generate / finish) | |
| What happened (one or two sentences) | |
| Evidence: frame (file path or link) | |
| Evidence: clip (file path or link) | |
| Cause | |
| Fix that worked | |
| The rule it becomes (one line for the SOP checklist) | |
| Cost of the mistake (credits / hours) | |
| Logged by | |

**Exact prompt used** (paste it word for word, with the reference tags; write `no prompt involved` for shoot or finish mistakes):

```

```

**Prompt after the fix** (optional):

```

```

- [ ] Rule added to the SOP checklist (section: ______), on ______
