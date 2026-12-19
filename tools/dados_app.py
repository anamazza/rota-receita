"""Gera os dados do app (edital em árvore + plano semanal) como JSON.
Uso: python -I dados_app.py <content.json> <plano.py> <saida.json>"""
import sys, re, json
content = json.load(open(sys.argv[1], encoding="utf-8"))
src = open(sys.argv[2], encoding="utf-8").read()
ns = {"sys": type("x", (), {"argv": ["", "", ""]})}
exec(src[src.index("# sigla:"):src.index("# --- conferências")], ns)
D, W = ns["D"], ns["W"]

def split_seq(body, prefix):
    n = 1; pos = 0; starts = []
    while True:
        m = re.compile(r"(?:(?<=\s)|^)" + re.escape(f"{prefix}{n}.") + r" ").search(body, pos)
        if not m: break
        starts.append((m.start(), m.end(), f"{prefix}{n}.")); pos = m.end(); n += 1
    pre = body[:starts[0][0]].strip() if starts else body.strip()
    return pre, [(lab, body[e:(starts[i+1][0] if i+1 < len(starts) else len(body))].strip()) for i, (s, e, lab) in enumerate(starts)]

def arvore(body, prefix="", nivel=1):
    pre, items = split_seq(body, prefix)
    nos = []
    for lab, txt in items:
        if nivel < 3:
            p2, _ = split_seq(txt, lab)
            filhos = arvore(txt, lab, nivel + 1)
            no = {"n": lab.rstrip("."), "t": p2}
            if filhos: no["f"] = filhos
        else:
            no = {"n": lab.rstrip("."), "t": txt}
        nos.append(no)
    return nos

edital = []
tot_folhas = 0
for k, (nome, q, po, pd, h) in D.items():
    if k == "SR": continue
    body = content["AFRFB|" + nome]
    obs = None
    if "Observação:" in body:
        body, obs = [x.strip() for x in body.split("Observação:", 1)]
    nos = arvore(body)
    def folhas(ns_): return sum(folhas(x["f"]) if x.get("f") else 1 for x in ns_)
    tot_folhas += folhas(nos)
    d = {"k": k, "nome": nome, "q": q, "po": po, "pd": pd, "h": h, "mod": "B" if po == q else "E", "nos": nos}
    if obs: d["obs"] = obs
    edital.append(d)

MES = {"12": 2026}
semanas = []
for i, (label, note, items) in enumerate(W, 1):
    m = re.search(r"(\d\d)/(\d\d) a (\d\d)/(\d\d)", label)
    d1, m1, d2, m2 = m.groups()
    iso = lambda d, mm: f"{2026 if mm == '12' else 2027}-{mm}-{d}"
    semanas.append({"n": i, "ini": iso(d1, m1), "fim": iso(d2, m2), "rot": f"{d1}/{m1} a {d2}/{m2}", "nota": note,
                    "itens": [{"k": k, "h": h, "t": t} for k, h, t in items]})
nomes = {k: v[0] for k, v in D.items()}
json.dump({"edital": edital, "semanas": semanas, "nomes": nomes}, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("disciplinas", len(edital), "folhas", tot_folhas, "semanas", len(semanas))
print([ (s["n"], s["ini"], s["fim"]) for s in semanas][:3], semanas[-1]["ini"], semanas[-1]["fim"])
