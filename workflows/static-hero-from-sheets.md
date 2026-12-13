# Workflow: static hero image built from sheets

> Status: REVIEWED 12 Dec 2026, see research_notes/team-work/juicy-glaze.md. Sectioned prompt with sheet tags worked for wardrobe, hair, colour, light and expression (gOuJDwZSXO). Sizes in cm, camera angles, limb-by-limb poses and Avoid lists were mostly ignored; a masked retouch and the change-camera tool fixed what longer prompts could not. The product refs disagree on tube thickness. About 13 paid images per plausible final.

Team workflow, read from the Magnific Space "Hero v5 rebuild" on 12 Dec 2026.
Space: https://www.magnific.com/app/spaces/a36b48ef-8a1f-44d6-8a3c-3ced66afb9c7
Job: studio beauty-ad hero still (model wearing a bag, holding the product), 4:5.

## The board
| Node | Type | Job |
|---|---|---|
| Character sheet | image | Who the model is. Face only. |
| Product sheet | image | Exact product, label text, charm. |
| Bag prop sheet | image | Exact bag shape, colour, hardware. |
| Scale ref | image | Real size of the product against a hand. |
| Hero prompt (3 versions) | text | Mentions each sheet by node; feeds the generator. |
| Nano Banana 3 (3 generators) | image generator | 2K, 4:5. All four sheets wired in as references. |
| Target image | image | On the board to compare against. Not wired in. |

Every generator gets the same four sheets. Only the prompt changes between versions.

## Steps
1. Make one sheet per thing that must not change: person, product, each prop.
2. Add a scale reference for anything small.
3. Write one prompt in labelled blocks. Mention each sheet inside the block it controls.
4. Generate at 2K, 4:5 on Nano Banana 3.
5. Compare with the target. Change one block. Duplicate prompt + generator for the next version. Keep the old one.

## Prompt block order (as used)
Shot line (format, camera height, lens, f-stop, framing, light) → MODEL → BODY / HEAD / ARMS AND HANDS (only when pose matters) → EXPRESSION → HAIR → GLASSES → LIPSTICK (hex colour + finish) → EARRINGS → OUTFIT → BAG → PRODUCT (label text, attachment point, hand grip, scale) → BACKGROUND → Avoid.

## What the three versions show
Read from how the prompts changed. These are inferences from the prompt text, not a log of failed images; confirm against the outputs and move the real ones into the mistake log.

| Version | Change | What it suggests went wrong before |
|---|---|---|
| 1 Hero | Closed-mouth wink, bag worn crossbody | Baseline. |
| 2 Cheeky wink | Expression block grows from 1 line to 5; "crisp lip line even with the mouth open"; Avoid adds both eyes closed, cartoon tongue, distorted teeth | Open-mouth expressions broke eyes, tongue, teeth, lip line. |
| 3 Bag held up | New BODY, HEAD, ARMS AND HANDS blocks using frame-left / frame-right; left and right hand each given one job; "forearm does NOT rest along the top" | Pose and hand placement came out wrong until spelled out per limb. |
| 3 | Label spelled letter by letter; Avoid: "not 03, not BUSH, not JANUM" | Label text was misspelled. |
| 1–3 | "about 16 cm by 2 cm, about the length of her hand. Do not enlarge the tube" + scale ref | Product rendered too big. |
| 3 | "The ONLY thing attached to the bag is…"; "no headphones, no backpack" | Model invented extra accessories. |
| 3 | "Clean space at upper-right for a headline" | Layout needs planned in the prompt. |

## Candidate rules (unconfirmed)
- One sheet per locked thing. One job per sheet.
- Small product: always a scale ref plus size in cm.
- Label text: spell it out. List the wrong spellings you saw under Avoid.
- Pose: say frame-left / frame-right, one line per limb.
- Open mouth: describe eyes, teeth, tongue, lip line.
- Say what is attached and nothing else.
- New version = new node. Never overwrite.

## Cost
Nano Banana 3 at 2K on Magnific: 65 credits per image (quoted 12 Dec 2026).

---
Made by Seeseal and Claude.
