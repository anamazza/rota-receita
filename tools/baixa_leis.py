"""Baixa normas do Planalto (texto público), remove trechos tachados (revogados) e grava
uma lista de parágrafos por norma em <saida>/leis/<slug>.json + <saida>/leis-indice.json.
Uso: python -I baixa_leis.py <dir_raw> <dir_saida>"""
import sys, os, re, json, subprocess, time
from html.parser import HTMLParser

RAW, OUT = sys.argv[1], sys.argv[2]
os.makedirs(RAW, exist_ok=True); os.makedirs(os.path.join(OUT, "leis"), exist_ok=True)
P = "https://www.planalto.gov.br/ccivil_03/"
# slug, nome curto, nome completo, caminho, grupo, prova (texto que deve aparecer)
NORMAS = [
 ("cf", "Constituição Federal", "Constituição da República Federativa do Brasil de 1988", "constituicao/constituicaocompilado.htm", "Constituição", "República Federativa do Brasil"),
 ("ctn", "CTN – Lei 5.172/1966", "Código Tributário Nacional (Lei nº 5.172/1966)", "leis/l5172compilado.htm", "Direito Tributário", "Sistema Tributário Nacional"),
 ("lc225", "LC 225/2026", "Código de Defesa do Contribuinte (Lei Complementar nº 225/2026)", "leis/lcp/lcp225.htm", "Direito Tributário", "Contribuinte"),
 ("d70235", "Decreto 70.235/1972", "Processo Administrativo Fiscal (Decreto nº 70.235/1972)", "decreto/d70235cons.htm", "Direito Tributário", "processo administrativo"),
 ("l8137", "Lei 8.137/1990", "Crimes contra a ordem tributária (Lei nº 8.137/1990)", "leis/l8137.htm", "Direito Tributário", "ordem tributária"),
 ("l4729", "Lei 4.729/1965", "Crime de sonegação fiscal (Lei nº 4.729/1965)", "leis/1950-1969/l4729.htm", "Direito Tributário", "sonegação fiscal"),
 ("l8397", "Lei 8.397/1992", "Medida cautelar fiscal (Lei nº 8.397/1992)", "leis/l8397.htm", "Direito Tributário", "cautelar fiscal"),
 ("lc105", "LC 105/2001", "Sigilo das operações de instituições financeiras (LC nº 105/2001)", "leis/lcp/lcp105.htm", "Auditoria", "sigilo"),
 ("lc214", "LC 214/2025", "IBS, CBS e Imposto Seletivo (Lei Complementar nº 214/2025)", "leis/lcp/lcp214.htm", "Legislação Tributária", "Contribuição Social sobre Bens e Serviços"),
 ("rir", "RIR – Decreto 9.580/2018", "Regulamento do Imposto sobre a Renda (Decreto nº 9.580/2018)", "_ato2015-2018/2018/decreto/D9580.htm", "Legislação Tributária", "Imposto sobre a Renda"),
 ("l9718", "Lei 9.718/1998", "PIS/Pasep e Cofins – regime cumulativo (Lei nº 9.718/1998)", "leis/l9718compilada.htm", "Legislação Tributária", "COFINS"),
 ("l10637", "Lei 10.637/2002", "PIS/Pasep não cumulativo (Lei nº 10.637/2002)", "leis/2002/l10637.htm", "Legislação Tributária", "PIS/Pasep"),
 ("l10833", "Lei 10.833/2003", "Cofins não cumulativa (Lei nº 10.833/2003)", "leis/2003/l10.833.htm", "Legislação Tributária", "COFINS"),
 ("ripi", "RIPI – Decreto 7.212/2010", "Regulamento do IPI (Decreto nº 7.212/2010)", "_ato2007-2010/2010/decreto/d7212.htm", "Legislação Tributária", "Produtos Industrializados"),
 ("d6306", "Decreto 6.306/2007", "Regulamento do IOF (Decreto nº 6.306/2007)", "_ato2007-2010/2007/decreto/d6306.htm", "Legislação Tributária", "IOF"),
 ("l9393", "Lei 9.393/1996", "ITR (Lei nº 9.393/1996)", "leis/l9393.htm", "Legislação Tributária", "Territorial Rural"),
 ("l10336", "Lei 10.336/2001", "CIDE-Combustíveis (Lei nº 10.336/2001)", "leis/leis_2001/l10336.htm", "Legislação Tributária", "Domínio Econômico"),
 ("lc123", "LC 123/2006", "Simples Nacional (Lei Complementar nº 123/2006)", "leis/lcp/lcp123.htm", "Legislação Tributária", "Simples Nacional"),
 ("ra", "Regulamento Aduaneiro", "Regulamento Aduaneiro (Decreto nº 6.759/2009)", "_ato2007-2010/2009/decreto/d6759.htm", "Legislação Aduaneira", "atividades aduaneiras"),
 ("dl37", "Decreto-Lei 37/1966", "Imposto de Importação e serviços aduaneiros (Decreto-Lei nº 37/1966)", "decreto-lei/del0037.htm", "Legislação Aduaneira", "importação"),
 ("dl1455", "Decreto-Lei 1.455/1976", "Bagagem, perdimento e lojas francas (Decreto-Lei nº 1.455/1976)", "decreto-lei/del1455.htm", "Legislação Aduaneira", "bagagem"),
 ("l8212", "Lei 8.212/1991", "Organização da Seguridade Social e Plano de Custeio (Lei nº 8.212/1991)", "leis/l8212cons.htm", "Direito Previdenciário", "Seguridade Social"),
 ("d3048", "Decreto 3.048/1999", "Regulamento da Previdência Social (Decreto nº 3.048/1999)", "decreto/d3048.htm", "Direito Previdenciário", "Previdência Social"),
 ("l6404", "Lei 6.404/1976", "Lei das Sociedades por Ações (Lei nº 6.404/1976)", "leis/l6404consol.htm", "Contabilidade", "Sociedades por Ações"),
 ("l8112", "Lei 8.112/1990", "Regime jurídico dos servidores federais (Lei nº 8.112/1990)", "leis/l8112cons.htm", "Direito Administrativo", "servidores públicos"),
 ("l9784", "Lei 9.784/1999", "Processo administrativo federal (Lei nº 9.784/1999)", "leis/l9784.htm", "Direito Administrativo", "processo administrativo"),
 ("l8429", "Lei 8.429/1992", "Improbidade administrativa (Lei nº 8.429/1992)", "leis/l8429.htm", "Direito Administrativo", "improbidade"),
 ("l14133", "Lei 14.133/2021", "Licitações e contratos administrativos (Lei nº 14.133/2021)", "_ato2019-2022/2021/lei/l14133.htm", "Direito Administrativo", "Licitações"),
 ("l11107", "Lei 11.107/2005", "Consórcios públicos (Lei nº 11.107/2005)", "_ato2004-2006/2005/lei/l11107.htm", "Direito Administrativo", "consórcios públicos"),
 ("l13709", "LGPD – Lei 13.709/2018", "Lei Geral de Proteção de Dados Pessoais (Lei nº 13.709/2018)", "_ato2015-2018/2018/lei/l13709.htm", "Direito Administrativo", "dados pessoais"),
 ("l12527", "LAI – Lei 12.527/2011", "Lei de Acesso à Informação (Lei nº 12.527/2011)", "_ato2011-2014/2011/lei/l12527.htm", "Direito Administrativo", "acesso a informações"),
]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"

def baixa(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 2000: return True
    for tent in range(3):
        r = subprocess.run(["curl", "-sS", "-L", "--http1.1", "--tlsv1.2", "-m", "120", "-A", UA,
                            "-H", "Accept: text/html,application/xhtml+xml", "-H", "Accept-Language: pt-BR,pt;q=0.9",
                            "-w", "%{http_code}", "-o", dest, url], capture_output=True, text=True)
        if r.stdout.strip() == "200" and os.path.getsize(dest) > 2000: return True
        time.sleep(2 + 2 * tent)
    return False

BLOCO = {"p", "div", "br", "tr", "li", "h1", "h2", "h3", "h4", "h5", "h6", "table", "center", "blockquote", "td", "th", "ul", "ol", "hr"}
PULA = {"script", "style", "head", "title"}
RISCO = {"strike", "s", "del"}
VOID = {"br", "hr", "img", "meta", "link", "input", "area", "base", "col", "embed", "source", "wbr"}

class Texto(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []; self.pilha = []  # (tag, oculto?)
        self.oculto = 0
    def handle_starttag(self, tag, attrs):
        if tag in BLOCO: self.out.append("\n")
        if tag in VOID: return
        st = (dict(attrs).get("style") or "").lower().replace(" ", "")
        oc = tag in PULA or tag in RISCO or "line-through" in st
        self.pilha.append((tag, oc)); self.oculto += oc
    def handle_startendtag(self, tag, attrs):
        if tag in BLOCO: self.out.append("\n")
    def handle_endtag(self, tag):
        if tag in VOID: return
        # fecha até achar a tag correspondente (HTML do Planalto é mal formado)
        for i in range(len(self.pilha) - 1, -1, -1):
            if self.pilha[i][0] == tag:
                for t, oc in self.pilha[i:]: self.oculto -= oc
                del self.pilha[i:]
                break
        if tag in BLOCO: self.out.append("\n")
    def handle_data(self, d):
        if not self.oculto: self.out.append(d)

def decodifica(b):
    cab = b[:3000].decode("ascii", "ignore").lower()
    m = re.search(r"charset\s*=\s*[\"']?([\w-]+)", cab)
    cs = m.group(1) if m else ""
    if cs in ("utf-8", "utf8"):
        return b.decode("utf-8", "replace")
    try:
        return b.decode("utf-8") if not cs else b.decode("cp1252", "replace")
    except UnicodeDecodeError:
        return b.decode("cp1252", "replace")

def limpa(html):
    p = Texto(); p.feed(html); p.close()
    linhas = []
    for ln in "".join(p.out).split("\n"):
        ln = re.sub(r"[ \t\r\xa0\u200b]+", " ", ln).strip()
        if ln: linhas.append(ln)
    # junta linhas quebradas no meio da frase (parágrafos que o HTML partiu)
    ini = re.compile(r"^(Art\.|§|Parágrafo|[IVXLCDM]+\s*[-–—]|[a-z]\)|\d+[.)]\s|T[ÍI]TULO|CAP[ÍI]TULO|LIVRO|PARTE|Se[çc][ãa]o|Subse[çc][ãa]o|SE[ÇC][ÃA]O|SUBSE[ÇC][ÃA]O|ANEXO|Pena\s*[-–—]|\()", re.I)
    out = []
    for ln in linhas:
        if out and not ini.match(ln) and not re.search(r"[.;:!?)\]]$", out[-1]) and len(out[-1]) < 900 and not out[-1].isupper():
            out[-1] += " " + ln
        else:
            out.append(ln)
    # número do artigo separado do texto ("Art." / "3º Tributo..." ou "Art. 30." / "A base...")
    estrut = re.compile(r"^(Art\.?\s*\d|T[ÍI]TULO|CAP[ÍI]TULO|LIVRO|Se[çc][ãa]o|Subse[çc][ãa]o|SE[ÇC][ÃA]O|SUBSE[ÇC][ÃA]O|ANEXO)", re.I)
    fim = []
    i = 0
    while i < len(out):
        ln = out[i]
        if i + 1 < len(out) and re.fullmatch(r"([IVXLCDM]+\s*[-–—]|[a-z]\)|\d+\.|§\s*\d+\s*[ºo°]?\s*[-–.]?|Parágrafo único\s*[-–.]?)", ln) and not estrut.match(out[i+1]):
            out[i+1] = ln + " " + out[i+1]; i += 1; continue
        if i + 1 < len(out) and (re.fullmatch(r"Art\.?", ln) or (re.fullmatch(r"Art\.?\s*\d[\w.\-º°]*\s*\.?", ln) and not estrut.match(out[i+1]))):
            fim.append(ln + " " + out[i+1]); i += 2
        else:
            fim.append(ln); i += 1
    return fim

indice = []; falhas = []
for slug, curto, nome, caminho, grupo, prova in NORMAS:
    url = P + caminho
    raw = os.path.join(RAW, slug + ".html")
    if not baixa(url, raw):
        falhas.append((slug, "download")); print("FALHA download", slug, url); continue
    linhas = limpa(decodifica(open(raw, "rb").read()))
    txt = "\n".join(linhas)
    arts = len(re.findall(r"(?m)^Art\.?\s*\d", txt))
    ok = prova.lower() in txt.lower() and arts >= 3
    if not ok:
        falhas.append((slug, "conteudo")); print("FALHA conteúdo", slug, "arts", arts, "chars", len(txt)); continue
    json.dump(linhas, open(os.path.join(OUT, "leis", slug + ".json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    kb = round(os.path.getsize(os.path.join(OUT, "leis", slug + ".json")) / 1024)
    indice.append({"s": slug, "c": curto, "n": nome, "u": url, "g": grupo, "a": arts, "kb": kb})
    print(f"ok {slug:8} arts {arts:5} linhas {len(linhas):6} {kb:6} KB  bad_chars {txt.count(chr(0xfffd))}")
json.dump(indice, open(os.path.join(OUT, "leis-indice.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("TOTAL", len(indice), "normas,", sum(x["kb"] for x in indice), "KB; falhas:", falhas)
