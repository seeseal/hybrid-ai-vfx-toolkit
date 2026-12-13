# Rewrite spec — guide v3 ("caveman" edition)

The guide `index.html` is being rebuilt: new look (white page, black condensed headlines, label on the left, lots of space) and far fewer words. You rewrite some of its sections into a fragment file. The stylesheet is `_style.css` in this folder (read it; use only its classes; add no CSS, no `<style>`, no inline styles except ones already present inside SVGs you carry over).

## Copy rules (the point of this rewrite)
- Write like a caveman: short commands and bare facts. "Shoot flat. No hard shadows." Drop articles and filler where it still reads clearly.
- Keep only what a crew member needs to DO the job or avoid a costly mistake: steps, settings, numbers, limits, prices, warnings. Cut history, reasoning, sources, encouragement, repetition, and anything already said in another section.
- Budgets: h2 at most 7 words. Card or step text at most 10 words. Pill at most 4 words. Table cell at most 8 words. No paragraph longer than one short sentence. No section intro paragraph at all unless the section cannot be used without it (then at most 10 words).
- Keep every number, limit and price exactly as it is in the current page. Do not invent or change facts. If two places disagree, keep the one in the section you are rewriting.
- Detail that is useful only sometimes goes inside an accordion row (`<details>`), closed by default, with a short `<summary>`.
- No em dashes. No "note that", "remember", "it's important". No source lines, except keep a date where prices or specs appear ("Checked 12 Dec 2026").

## Section skeleton (use exactly)
```html
<section class="sec" id="SAME-ID-AS-NOW">
 <div class="lab">Two or three word label</div>
 <div class="body">
  <h2>First half in black <span class="m">second half in gray.</span></h2>
  ...components...
 </div>
</section>
```
Every h2 is two-tone: the key words plain, the rest inside `<span class="m">`.

## Components (pick the one that fits; mix at most three per section)
- Big numbers: `<div class="stats"><div><b>30 s</b><small>max reference video</small></div>...</div>` (2 to 4 items)
- Short facts: `<ul class="pills"><li>MP4 or MOV</li>...</ul>`
- Cards: `<div class="cards"><div class="card"><h3>Title</h3><p>One short line.</p></div>...</div>`; a card may start with `<div class="big">40 → 6</div>`; add class `warn` to a card for a must-not-miss warning.
- Numbered steps: `<ol class="steps"><li><div><b>Step name</b><span>Short how.</span></div></li>...</ol>` (numbers are drawn by CSS; do not type them)
- Accordion: `<div class="rows"><details><summary>Short title</summary><p>Extra detail.</p></details>...</div>`
- Black block for the one most important thing in a section: wrap components in `<div class="black">...</div>` (at most one per section, and only in sections the brief says).
- Do / don't pairs: `<div class="dd"><div class="do">SVG<p class="verdict">Do: ...</p><p>short</p></div><div class="dont">SVG<p class="verdict">Don't: ...</p><p>short</p></div></div>`
- Tables: `<div class="scroll"><table class="stack"><thead><tr><th>..</th></tr></thead><tbody>...</tbody></table></div>`. A script adds phone labels; add no data-l attributes.
- Checklist: `<ul class="check"><li><label><input type="checkbox"> Text</label></li>...</ul>`
- Meters: keep the existing `.meter` markup if the section has them, but shorten labels.
- Small gray text: `<p class="note">...</p>` (sparingly).

## SVG illustrations
Existing inline SVGs explain things better than words. Carry them over byte-for-byte (copy the whole `<svg>...</svg>`), wrapped in `<figure>` with a `<figcaption>` of at most 8 words, or inside `.do` / `.dont`. Do not redraw or edit them. If a section has several SVGs, keep them all unless two show the same thing.

## Output
Write only your fragment file (named in your brief): the `<section>` elements one after another, nothing else (no html/head/body, no nav, no script). Do not edit index.html or any other file. Then check your fragment: every tag closed, ids unchanged, and count words of visible text per section before and after (rough count is fine). Report the before/after word counts and anything you cut that you were unsure about.
