"""Gera as imagens fixas do cartão digital (www.wct.eng.br/cartao/).

Uso: python3 cartao_extras.py
Requisitos: Pillow, segno (QR code) e Playwright com Chromium.
Rode só quando mudar o retrato, o endereço do cartão ou a arte de compartilhamento;
o build.py apenas copia o que este script deixa em static/img/.

Saídas em static/img/:
  wernner-cartao-320.jpg / .webp  retrato redondo da página (3x de 104 px)
  wernner-vcard.jpg               foto embutida no contato (.vcf)
  qr-cartao.svg                   QR code que abre o cartão
  og-cartao.png                   prévia do link no WhatsApp (1200 x 630)

Opcional: python3 cartao_extras.py --imagem /caminho/wct_cartao_digital.png
  gera também a imagem vertical do cartão (1080 x 1350) para enviar como foto.
"""
import os, re, subprocess, sys

from PIL import Image
import segno

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, 'static', 'img')
URL_CARTAO = 'https://www.wct.eng.br/cartao/'


def retratos():
    src = Image.open(os.path.join(IMG, 'wernner-castro-tavares-800.jpg')).convert('RGB')
    face = src.crop((140, 0, 660, 520))  # cabeça e ombros, rosto ao centro
    a = face.resize((320, 320), Image.LANCZOS)
    a.save(os.path.join(IMG, 'wernner-cartao-320.jpg'), quality=84, optimize=True, progressive=True)
    a.save(os.path.join(IMG, 'wernner-cartao-320.webp'), quality=82, method=6)
    face.resize((240, 240), Image.LANCZOS).save(os.path.join(IMG, 'wernner-vcard.jpg'), quality=80, optimize=True)


def qr():
    q = segno.make(URL_CARTAO, error='m', micro=False)
    p = os.path.join(IMG, 'qr-cartao.svg')
    q.save(p, kind='svg', dark='#414142', light='#ffffff', border=2, scale=1,
           xmldecl=False, svgns=True, title='QR code do cartão digital da WCT Engenharia', svgclass=None, lineclass=None)
    s = open(p, encoding='utf-8').read()
    # escala livre pelo CSS
    s = re.sub(r'<svg ([^>]*?)width="(\d+)" height="(\d+)"', r'<svg \1viewBox="0 0 \2 \3" shape-rendering="crispEdges"', s, count=1)
    open(p, 'w', encoding='utf-8').write(s)


def shot(html, out, w, h):
    js = f"""
const {{chromium}} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const p = await b.newPage({{viewport: {{width: {w}, height: {h}}}, deviceScaleFactor: 1}});
  await p.goto('file://{html}');
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({{path: '{out}'}});
  await b.close();
}})();
"""
    subprocess.run(['node', '-e', js], check=True)
    Image.open(out).convert('RGB').save(out, optimize=True)


def og():
    shot(os.path.join(HERE, 'og-cartao.html'), os.path.join(IMG, 'og-cartao.png'), 1200, 630)


def imagem(out):
    """Cartão vertical 1080 x 1350 (proporção 4:5, cabe inteiro na tela do WhatsApp)."""
    import build as B  # mesmos dados e mesma silhueta do site
    D, z = B.D, B.D['zap']
    esc = B.e
    qr_svg = open(os.path.join(IMG, 'qr-cartao.svg'), encoding='utf-8').read()
    linhas = [('WhatsApp DF', z['DF']['texto']), ('WhatsApp GO', z['GO']['texto']), ('E-mail', D['email']),
              ('Site', 'www.wct.eng.br'), ('Instagram', '@' + D['instagram'])]
    rows = ''.join(f'<div class=row><small>{esc(a)}</small><b>{esc(b)}</b></div>' for a, b in linhas)
    html = f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>
@font-face{{font-family:U;font-weight:400;src:url(static/fonts/ubuntu-regular.woff2)}}
@font-face{{font-family:U;font-weight:500;src:url(static/fonts/ubuntu-medium.woff2)}}
body{{margin:0;width:1080px;height:1350px;position:relative;overflow:hidden;background:#fff;font-family:U;color:#414142}}
.top{{text-align:center;padding-top:66px}}
.l{{width:330px;margin:0 auto;display:block}}
.f{{width:228px;height:228px;border-radius:50%;margin:46px auto 0;display:block;object-fit:cover;box-shadow:0 0 0 2px #DCDCDE}}
h1{{font-weight:500;font-size:66px;line-height:1.1;margin:34px 0 0}}
.r{{font-weight:500;font-size:40px;color:#BC1924;margin-top:10px}}
.g{{font-size:30px;color:#5B5B5E;margin-top:8px}}
.bar{{width:64px;height:5px;background:#BC1924;margin:34px auto 0}}
.d{{font-size:30px;margin-top:22px}}
.t{{font-size:27px;color:#5B5B5E;margin-top:8px}}
.c{{position:absolute;left:96px;right:96px;top:856px;display:flex;justify-content:space-between;align-items:flex-start}}
.row{{display:flex;align-items:baseline;gap:22px;height:50px}}
.row small{{width:196px;flex:none;font-size:20px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:#BC1924}}
.row b{{font-weight:400;font-size:31px}}
.q{{width:200px;text-align:center;margin-top:2px}}
.q svg{{width:200px;height:200px;display:block}}
.q p{{margin:12px 0 0;font-size:19px;line-height:1.3;color:#5B5B5E}}
.s{{position:absolute;left:0;bottom:78px;width:1080px;line-height:0}}
.s svg{{width:1080px;height:128px}}
.s .b{{fill:#E7E7E8}}.s .k{{fill:#414142}}
.band{{position:absolute;left:0;bottom:0;width:1080px;height:79px;background:#414142;color:#fff;font-size:27px;line-height:79px;text-align:center}}
</style></head><body>
<div class=top><img class=l src=static/img/wct-logo-horizontal.svg>
<img class=f src=static/img/wernner-cartao-320.jpg>
<h1>{esc(D['resp'])}</h1><div class=r>Engenheiro Civil | Perito</div><div class=g>{esc(D['crea'])}</div>
<div class=bar></div><div class=d>{esc(D['descritor'])}</div><div class=t>{esc(B.EQUIPE)}</div></div>
<div class=c><div>{rows}</div><div class=q>{qr_svg}<p>Cartão digital:<br>salve o contato</p></div></div>
<div class=s><svg viewBox="0 0 1600 270" preserveAspectRatio="xMaxYMax slice"><path class=b d="{B.SKY_B}"/><path class=k d="{B.SKY_F}"/></svg></div>
<div class=band>{esc(D['local'])} &nbsp;·&nbsp; www.wct.eng.br</div>
</body></html>"""
    tmp = os.path.join(HERE, '_imagem.html')
    open(tmp, 'w', encoding='utf-8').write(html)
    try:
        shot(tmp, out, 1080, 1350)
    finally:
        os.remove(tmp)


if __name__ == '__main__':
    if '--imagem' in sys.argv:
        imagem(sys.argv[sys.argv.index('--imagem') + 1])
    else:
        retratos()
        qr()
        og()
    print('ok')
