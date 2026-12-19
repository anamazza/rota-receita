"""Gera os ícones do app (desenho próprio: uma rota entre dois pontos). Uso: python -I faz_icones.py <pasta icons>"""
import sys, os
from PIL import Image, ImageDraw
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
def icone(n, margem):
    S = 4 * n; im = Image.new("RGB", (S, S), "#001E9B"); d = ImageDraw.Draw(im)
    for y in range(S):  # degradê diagonal discreto
        t = y / S; d.line([(0, y), (S, y)], fill=(0, int(21 + 79 * t * .55), int(142 + 72 * t)))
    m = margem * S; w = S - 2 * m; lw = int(w * .095)
    x1, x2 = m + w * .26, m + w * .74; y1, y2, y3 = m + w * .22, m + w * .50, m + w * .78
    # rota em S: dois arcos e os trechos retos
    r = (y2 - y1) / 2
    d.line([(x2, y1), (x1 + r, y1)], fill="white", width=lw)
    d.arc([x1, y1 - lw / 2 + lw / 2, x1 + 2 * r, y2], 90, 270, fill="white", width=lw)
    d.line([(x1 + r, y2), (x2 - r, y2)], fill="white", width=lw)
    d.arc([x2 - 2 * r, y2, x2, y3], 270, 90, fill="white", width=lw)
    d.line([(x2 - r, y3), (x1, y3)], fill="white", width=lw)
    c = lw * 1.25
    d.ellipse([x2 - c, y1 - c, x2 + c, y1 + c], fill="#53C11A", outline="white", width=int(lw * .45))
    d.ellipse([x1 - c, y3 - c, x1 + c, y3 + c], fill="#0082FF", outline="white", width=int(lw * .45))
    return im.resize((n, n), Image.LANCZOS)
icone(192, .12).save(os.path.join(out, "icon-192.png"))
icone(512, .12).save(os.path.join(out, "icon-512.png"))
icone(512, .22).save(os.path.join(out, "icon-512-maskable.png"))
print("ícones ok")
