import re, sys, shutil, os
d = sys.argv[1]
src = os.path.join(d, 'index.html')
bak = os.path.join(d, 'index.v21.bak.html')
if not os.path.exists(bak):
    shutil.copy(src, bak)
s = open(bak, encoding='utf-8').read()
css = open(os.path.join(d, '_style.css'), encoding='utf-8').read()
head = s[:s.index('<style>')]
stack_script = re.search(r'<script>new MutationObserver.*?</script>', s, flags=re.S).group(0)
screen = re.search(r'<svg viewBox="0 0 900 430".*?</svg>', s, flags=re.S).group(0)
tail_script = s[s.rindex('<script>'):s.rindex('</script>') + 9]
frags = ''.join(open(os.path.join(d, f), encoding='utf-8').read().strip() + '\n\n' for f in ('_frag_A.html', '_frag_D.html', '_frag_B.html', '_frag_C.html'))

def thumb(body, style):
    return f'<div class="fl" style="{style}"><svg viewBox="0 0 160 110" aria-hidden="true">{body}</svg></div>'
cyc = '<rect width="160" height="110" fill="#8f8f8b"/><path d="M0 80Q0 90 12 90H160V110H0z" fill="#b3b3ae"/><circle cx="80" cy="40" r="12" fill="#3a3330"/><rect x="64" y="54" width="32" height="44" rx="8" fill="#2f4f8f"/>'
city = '<rect width="160" height="110" fill="#1b2550"/><path d="M0 70h18V40h20v30h14V28h22v42h16V46h20v24h50v40H0z" fill="#2a2433"/><circle cx="136" cy="20" r="9" fill="#dfe6ff"/><circle cx="84" cy="52" r="9" fill="#3a3330"/><rect x="72" y="62" width="24" height="40" rx="6" fill="#2f4f8f"/>'
lamp = '<rect width="160" height="110" fill="#1d1a1a"/><circle cx="120" cy="46" r="30" fill="#ff9a4d" opacity=".3"/><rect x="110" y="40" width="20" height="32" fill="#ffb070"/><circle cx="70" cy="40" r="11" fill="#333"/><path d="M70 29a11 11 0 0 1 0 22z" fill="#ffb070"/><rect x="57" y="52" width="26" height="44" rx="6" fill="#2f4f8f"/>'
sheet = '<rect width="160" height="110" fill="#dcd8ff"/><g fill="#3a3330"><circle cx="30" cy="40" r="11"/><circle cx="80" cy="40" r="11"/><circle cx="130" cy="40" r="11"/></g><g fill="#2f4f8f"><rect x="18" y="54" width="24" height="44" rx="6"/><rect x="68" y="54" width="24" height="44" rx="6"/><rect x="118" y="54" width="24" height="44" rx="6"/></g>'

nav = [('idea', 'Idea'), ('path', 'Path'), ('plan', 'Plan'), ('shoot', 'Shoot'), ('finish', 'Finish'), ('ours', 'Our work'), ('specs', 'Limits'), ('myths', 'Myths'), ('onetake', 'One-takes'), ('models', 'Models'), ('tools', 'Tools'), ('real', 'Realism'), ('prompt', 'Prompt'), ('check', 'Check'), ('limits', 'Weak spots'), ('costs', 'Costs'), ('cases', 'Proof'), ('money', 'Save'), ('rights', 'Rights'), ('words', 'Words')]
ids = re.findall(r'<section class="sec" id="([a-z]+)"', frags)
assert ids == [n[0] for n in nav], ids
navhtml = ''.join(f'<a href="#{i}">{t}</a>' for i, t in nav)

out = head + '<style>\n' + css + '</style>\n' + stack_script + f'''
</head>
<body>
<header>
 <div class="top"><span>Field guide v3</span><b>Seeseal × Claude</b><span>Dec 2026</span></div>
 <div class="hero">
  <div class="floats" aria-hidden="true">
   {thumb(cyc, 'left:5%;top:10%')}
   {thumb(city, 'right:5%;top:6%')}
   {thumb(lamp, 'left:9%;bottom:8%')}
   {thumb(sheet, 'right:8%;bottom:12%')}
  </div>
  <h1>Real footage. AI worlds.</h1>
  <p>Film the person for real. AI makes the place and the light.</p>
  <a class="btn" href="#path">Start</a>
 </div>
</header>
<nav class="scroll" aria-label="Sections">{navhtml}</nav>
<main>
<section class="sec" id="how">
 <div class="lab">How it works</div>
 <div class="body">
  <h2>Actor and camera move stay real. <span class="m">AI swaps the rest.</span></h2>
  <figure>{screen}<figcaption>Gray studio in. Finished world out.</figcaption></figure>
 </div>
</section>

{frags}</main>
<footer><p class="made">Made by Seeseal and Claude</p><p class="note">Specs and prices checked 12 Dec 2026. They change. Check before a shoot.</p></footer>
{tail_script}
</body>
</html>
'''
open(src, 'w', encoding='utf-8').write(out)
import html
txt = re.sub(r'<(script|style|svg)\b.*?</\1>', ' ', out, flags=re.S)
txt = html.unescape(re.sub(r'<[^>]+>', ' ', txt))
old = re.sub(r'<(script|style|svg)\b.*?</\1>', ' ', s, flags=re.S)
old = html.unescape(re.sub(r'<[^>]+>', ' ', old))
print('words old', len(old.split()), 'new', len(txt.split()), 'bytes', len(out))
print('sections', out.count('<section'), out.count('</section>'), 'details', out.count('<details'), out.count('</details>'))
