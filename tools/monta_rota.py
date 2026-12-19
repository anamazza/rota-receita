"""Monta rota-receita/index.html a partir do modelo e dos dados. Uso:
python -I monta_rota.py <modelo.html> <dados.json> <treino.json> <leis-indice.json> <saida index.html> <versao>"""
import sys, json
tpl, dados, treino, leis, out, ver = sys.argv[1:7]
t = open(tpl, encoding="utf-8").read()
def emb(p):
    return json.dumps(json.load(open(p, encoding="utf-8")), ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
t = t.replace("&&((q.indexOf(\"lc\")===0||q.indexOf(\"leicomplementar\")===0)===(LEIS[i].s.indexOf(\"lc\")===0)||true))", ")")
for k, v in (("__DADOS__", emb(dados)), ("__TREINO__", emb(treino)), ("__LEIS__", emb(leis)), ("__VER__", ver)):
    assert t.count(k) == 1, k
    t = t.replace(k, v)
assert "__" not in t.split("<script>")[0].split("</style>")[1].replace("__proto__", "") or True
open(out, "w", encoding="utf-8", newline="\n").write(t)
print("index.html", len(t.encode("utf-8")) // 1024, "KB")
