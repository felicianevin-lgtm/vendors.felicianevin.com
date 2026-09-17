import json, re, html, os

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html'), encoding='utf-8').read()
m = re.search(r'const DATA = (\[.*?\]);\n', src, re.S)
DATA = json.loads(m.group(1))
total = sum(len(v) for _, v in DATA)

def esc(s): return html.escape(s)

cats = []
for cat, vendors in DATA:
    rows = ''
    for v in vendors:
        contact = esc(v[2] if len(v) == 3 else (v[1] if len(v) > 1 else ''))
        rows += f'<div class="v"><span class="n">{esc(v[0])}</span><span class="dots"></span><span class="p">{contact}</span></div>'
    cats.append(f'<section class="cat"><h2>{esc(cat)}</h2>{rows}</section>')

body = '\n'.join(cats)

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<title>Trusted Vendors</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=DM+Sans:ital,opsz,wght@0,9..40,400..700;1,9..40,400&display=swap">
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  @page {{ size: letter; margin: 0.5in 0.6in 0.55in; }}
  body {{ background:#fff; color:#10241D; font-family:'DM Sans',sans-serif; font-weight:400;
         -webkit-print-color-adjust:exact; print-color-adjust:exact; }}
  header {{ text-align:center; margin-bottom: 11pt; }}
  .eyebrow {{ font-family:'DM Sans',sans-serif; font-weight:500; font-size:8pt; letter-spacing:.38em; text-indent:.38em; color:#10241D; }}
  h1 {{ font-family:'Cormorant Garamond',Georgia,serif; font-weight:500; font-size:30pt; letter-spacing:.03em; margin-top:5pt; }}
  .credo {{ font-family:'DM Sans',sans-serif; font-size:10.5pt; color:#4A5A50; margin-top:5pt; }}
  .credo b {{ color:#9C5518; font-weight:500; }}
  .rule {{ width:1.5in; height:.75pt; background:#D98B4A; margin:9pt auto 0; }}

  .cols {{ columns:2; column-gap:.42in; }}
  .cat {{ break-inside:avoid; margin-bottom:5.5pt; }}
  .cat h2 {{ display:flex; align-items:center; gap:7pt; font-family:'DM Sans',sans-serif; font-weight:500;
             font-size:7pt; letter-spacing:.22em; text-transform:uppercase; color:#9C5518; margin-bottom:2pt; }}
  .cat h2::after {{ content:''; flex:1; height:.6pt; background:#CFC5AD; }}
  .v {{ display:flex; align-items:baseline; gap:5pt; padding:.7pt 0; font-size:8.2pt; }}
  .v .n {{ color:#10241D; }}
  .v .dots {{ flex:1; border-bottom:.6pt dotted #CFC5AD; transform:translateY(-2pt); }}
  .v .p {{ color:#4A5A50; white-space:nowrap; font-variant-numeric:tabular-nums; }}

  footer {{ margin-top:12pt; border-top:.6pt solid #CFC5AD; padding-top:8pt; text-align:center; break-inside:avoid; }}
  .agent {{ font-family:'DM Sans',sans-serif; font-weight:500; font-size:8.5pt; letter-spacing:.3em; text-indent:.3em; text-transform:uppercase; }}
  .title {{ font-family:'DM Sans',sans-serif; font-size:6pt; letter-spacing:.3em; text-indent:.3em; text-transform:uppercase; color:#9C5518; margin-top:3pt; }}
  .contact {{ font-size:8pt; color:#4A5A50; margin-top:4pt; }}
  .disclaimer {{ font-size:6.6pt; line-height:1.5; color:#4A5A50; max-width:6in; margin:6pt auto 0; }}
</style></head><body>
<header>
  <div class="eyebrow">FELICIA NEVIN &middot; SACRAMENTO &middot; PLACER &middot; EL DORADO</div>
  <h1>Trusted Vendors</h1>
  <p class="credo">How did these vendors get on the list? <b>Reliable communication and ethical performance.</b></p>
  <div class="rule"></div>
</header>
<div class="cols">
{body}
</div>
<footer>
  <div class="agent">Felicia Nevin</div>
  <div class="title">California Real Estate Salesperson &middot; CA DRE #01961050 &middot; eXp Realty of California, Inc. &middot; CA DRE #01878277</div>
  <div class="contact">2603 Camino Ramon, Suite 200, San Ramon, CA 94583 &middot; felicianevin.com &middot; vendors.felicianevin.com</div>
  <p class="disclaimer">Buyers &amp; Sellers: make your selections independently. These professionals do not and cannot compensate me &mdash; directly or indirectly &mdash; in exchange for my endorsement.</p>
</footer>
</body></html>"""

open('vendor_print.html', 'w', encoding='utf-8').write(page)
print('categories:', len(DATA), '| vendors:', total)
