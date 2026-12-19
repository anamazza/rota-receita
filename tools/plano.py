import sys
tpl_path, dst = sys.argv[1], sys.argv[2]

# sigla: (nome, questoes, pontos objetiva, pontos discursiva, horas planejadas)
D = {
 "DT": ("Direito Tributário", 12, 24, 30, 34),
 "LA": ("Legislação Aduaneira", 12, 24, 30, 32),
 "CT": ("Contabilidade Geral e Avançada", 12, 24, 0, 36),
 "LT": ("Legislação Tributária", 12, 24, 0, 28),
 "CI": ("Comércio Internacional", 12, 24, 0, 18),
 "DP": ("Direito Previdenciário", 10, 20, 0, 18),
 "AU": ("Auditoria", 10, 20, 0, 16),
 "PT": ("Língua Portuguesa", 10, 10, 0, 10),
 "FD": ("Fluência em Dados", 10, 10, 0, 12),
 "DC": ("Direito Constitucional", 8, 8, 0, 10),
 "DA": ("Direito Administrativo", 8, 8, 0, 10),
 "EC": ("Economia e Finanças Públicas", 6, 6, 0, 6),
 "AG": ("Administração Geral e Pública", 6, 6, 0, 5),
 "RL": ("Raciocínio Lógico-Matemático e Estatística", 6, 6, 0, 6),
 "IN": ("Língua Inglesa", 6, 6, 0, 3),
 "SR": ("Simulado e revisão geral", 0, 0, 0, 16),
}
W = [
 ("Semana 1 – 21/12 a 27/12", "Fase 1: base. Faça a inscrição ou o pedido de isenção nesta semana.", [
  ("DT", 6, "competência tributária; limitações ao poder de tributar, princípios e imunidades; conceito e espécies de tributo (1 a 3)"),
  ("CT", 6, "patrimônio e equação fundamental; fatos contábeis; contas e plano de contas; partidas dobradas e lançamentos (1.1, 2, 3 e 4)"),
  ("DC", 4, "princípios fundamentais e direitos e garantias fundamentais (11 e 12)"),
  ("PT", 4, "interpretação de texto, tipos textuais, coesão e coerência (1 a 3), sempre com questões da FGV"),
 ]),
 ("Semana 2 – 28/12 a 03/01", "", [
  ("DT", 6, "tributos da União, dos Estados e dos Municípios (4 a 6); legislação tributária: fontes, vigência, aplicação e interpretação (7); obrigação tributária e fato gerador (8 e 9)"),
  ("CT", 6, "balancete de verificação (5); operações com mercadorias e custo das vendas (18); apuração do resultado (22); estrutura do Balanço Patrimonial (25.1)"),
  ("DC", 3, "organização do Estado, repartição de competências, Administração Pública e servidores (13)"),
  ("DA", 3, "princípios, poderes administrativos e ato administrativo (1 a 3)"),
  ("PT", 2, "semântica e reescrita de frases (4 e 10)"),
 ]),
 ("Semana 3 – 04/01 a 10/01", "Pedido de isenção termina em 05/01, às 16h.", [
  ("DT", 6, "sujeição ativa e passiva, solidariedade, domicílio e responsabilidade tributária (10 a 12); crédito tributário e lançamento (13.1 a 13.3)"),
  ("CT", 5, "patrimônio líquido e reservas (1.6); depreciação, amortização e exaustão e gastos de reparo e conservação (11 e 12); provisões e contingências (7); despesas e receitas antecipadas (16); Demonstração do Resultado (25.2)"),
  ("DA", 4, "organização administrativa, consórcios e órgãos públicos (4 a 6); servidores e Lei nº 8.112/1990 (7 e 8)"),
  ("LA", 3, "jurisdição aduaneira, território aduaneiro, recintos alfandegados, sujeitos do comércio exterior e controle de veículos (1 e 2)"),
  ("DC", 2, "organização dos Poderes e processo legislativo (14); noções de controle de constitucionalidade (8)"),
 ]),
 ("Semana 4 – 11/01 a 17/01", "", [
  ("DT", 4, "suspensão, extinção e exclusão do crédito tributário (13.4 a 13.6); pagamento indevido e compensação (14); garantias e privilégios (15)"),
  ("CT", 5, "operações financeiras e ajuste a valor presente (15); folha de pagamentos (17); intangível (21); redução ao valor recuperável (10); Fluxo de Caixa e Valor Adicionado (25.5 e 25.6)"),
  ("LA", 5, "despacho aduaneiro de importação e de exportação, Portal Único, casos especiais e auditoria posterior (3.1); normas especiais (3.2)"),
  ("LT", 3, "Imposto de Renda: princípios e conceito de renda (1.1 e 1.2); tributação das pessoas físicas (1.3)"),
  ("DA", 3, "processo administrativo (9); controle da administração (10); responsabilidade do Estado (11); improbidade (12)"),
 ]),
 ("Semana 5 – 18/01 a 24/01", "Primeira discursiva no sábado (Direito Tributário). Bom momento para medir o desempenho e confirmar o cargo.", [
  ("DT", 3, "administração tributária, dívida ativa e certidões (16); sigilo fiscal (17); Código de Defesa do Contribuinte (18)"),
  ("CT", 4, "participações societárias e equivalência patrimonial (8); noções de combinação de negócios e goodwill (9)"),
  ("LA", 5, "Imposto de Importação e Imposto de Exportação (5.1 e 5.2); trânsito aduaneiro, admissão e exportação temporárias (4.1.1 e 4.1.2)"),
  ("LT", 5, "IRPJ: fato gerador, base de cálculo, despesas dedutíveis, lucro real, presumido e arbitrado (1.4.1 a 1.4.7)"),
  ("DP", 3, "seguridade social na Constituição e princípios (1 e 2); legislação previdenciária (3); modelos de previdência (4); Regime Geral: filiação, inscrição, carência e segurados (5.4 a 5.6)"),
 ]),
 ("Semana 6 – 25/01 a 31/01", "Fase 2: específicas pesadas.", [
  ("LT", 5, "IRPJ: lucros no exterior, preços de transferência, coligadas e controladas, reorganizações, tributação na fonte e apuração (1.4.8 a 1.4.14); CSLL (2)"),
  ("LA", 4, "regimes de depósito e de aperfeiçoamento, drawback, Recof e Repetro (4.1.3 a 4.1.5); Zona Franca de Manaus, áreas de livre comércio e ZPE (4.2)"),
  ("CT", 3, "noções de arrendamento mercantil (19), instrumentos financeiros (6), valor justo (23) e ativo mantido para venda (20)"),
  ("DP", 4, "qualidade de segurado e dependentes (5.7 e 5.8); excluídos do regime e conceito de empresa (6 e 7); fontes de custeio e contribuições (8.1 a 8.3)"),
  ("AU", 4, "conceitos e normas de auditoria, amostragem, testes de observância e substantivos, evidências e procedimentos (1.1 a 1.7)"),
 ]),
 ("Semana 7 – 01/02 a 07/02", "Inscrições terminam em 04/02, às 16h; DARF até 05/02.", [
  ("LT", 5, "PIS/Pasep e Cofins nos regimes cumulativo e não cumulativo (3); IPI (4)"),
  ("LA", 4, "demais tributos no comércio exterior: IPI, Imposto Seletivo, CBS, CIDE, AFRMM e taxas (5.3); regimes de tributação diferenciada, extravio e restituição (5.4 a 5.6)"),
  ("CT", 3, "subvenções governamentais (24); políticas contábeis e retificação de erro (26); resultado abrangente e mutações do patrimônio líquido (25.3 e 25.4); debêntures e partes beneficiárias (13 e 14)"),
  ("DP", 4, "salário de contribuição (8.5); arrecadação e recolhimento (8.6); prescrição e decadência (8.4)"),
  ("AU", 4, "documentação e relatório (1.8 e 1.9); fraudes na escrita e auditoria do ativo circulante: saldo credor de caixa, suprimento sem origem, omissão de compras (2.1 e 2.2)"),
 ]),
 ("Semana 8 – 08/02 a 14/02", "Carnaval em 08 e 09/02: se puder, use o tempo extra em Legislação Tributária.", [
  ("LT", 4, "Contribuição Social sobre Bens e Serviços – CBS (8) e Imposto Seletivo (9)"),
  ("LA", 3, "infrações e penalidades: perdimento, multas, sanções, relevação e representação fiscal (6); decadência e prescrição (7)"),
  ("CI", 5, "teorias do comércio internacional, política econômica em economias abertas, balanço de pagamentos (1); GATT, protecionismo e barreiras (2.1); acordo constitutivo da OMC e GATT 1994 (2.3.1 e 2.3.2)"),
  ("DP", 3, "organização e plano de custeio (5.1 a 5.3); responsabilidade solidária (9); isenções e parcelamentos (10); ilícitos previdenciários (11)"),
  ("AU", 3, "auditoria do ativo não circulante, do passivo e do patrimônio líquido (2.3 a 2.5)"),
  ("FD", 2, "conceitos, análise de dados, visualização, governança e qualidade de dados (1 a 5)"),
 ]),
 ("Semana 9 – 15/02 a 21/02", "Resultado preliminar das inscrições em 17/02: confira.", [
  ("LT", 3, "Simples Nacional (10); IOF, ITR e CIDE-Combustíveis (5 a 7)"),
  ("CI", 5, "integração econômica e Mercosul (2.2); acordos da OMC: barreiras técnicas, antidumping, valoração aduaneira, origem, subsídios, salvaguardas e facilitação (2.3.3 a 2.3.12); OMA: Sistema Harmonizado, Quioto e SAFE (2.4)"),
  ("AU", 3, "contas de resultado, distribuição disfarçada de lucros e importação (2.6 a 2.8); sigilo bancário, LC nº 105/2001 (3)"),
  ("FD", 4, "SQL e bancos de dados (7 e 8); big data e nuvem (9 e 10); ciência de dados, inteligência artificial e IA generativa (11 a 13)"),
  ("DP", 2, "revisão por questões da FGV"),
  ("EC", 3, "finanças públicas (3); macroeconomia: contas nacionais, setor externo, inflação, moeda, política monetária e fiscal, resultados fiscais (2.1 a 2.6 e 2.10)"),
 ]),
 ("Semana 10 – 22/02 a 28/02", "Ao fim desta semana, todo o conteúdo deve ter sido visto ao menos uma vez.", [
  ("CI", 5, "políticas de comércio exterior do Brasil e órgãos intervenientes (3); câmbio, pagamentos e seguros (4); logística e Incoterms (5)"),
  ("FD", 4, "ética e governança da IA e Portaria RFB nº 647/2026 (14); processamento de linguagem natural (15); segurança da informação, criptografia e engenharia social (16 a 19); versionamento e noções de Python e R (6 e 7)"),
  ("EC", 3, "microeconomia: oferta, demanda e elasticidades (1.2 e 1.3); estruturas de mercado, eficiência, falhas de mercado e economia comportamental (1.6 a 1.10)"),
  ("AG", 3, "teorias e funções da administração, planejamento, comportamento organizacional, gestão de pessoas, de processos e de riscos (1)"),
  ("RL", 3, "lógica proposicional, conjuntos, porcentagem e proporcionalidade (1.1 a 1.4); problemas de lógica (1.13)"),
  ("CT", 2, "análise das demonstrações e índices (27), com questões"),
 ]),
 ("Semana 11 – 01/03 a 07/03", "Fase 3: revisão e treino. Duas discursivas na semana. Resultado definitivo das inscrições em 03/03.", [
  ("DT", 3, "processo administrativo fiscal (19); ilícito e crimes tributários (20); cautelar fiscal, regime falimentar e planejamento tributário (21 a 23); uma discursiva"),
  ("LA", 3, "processos aduaneiros específicos (8); serviços aduaneiros, OEA e Remessa Conforme (9 e 10); uma discursiva"),
  ("LT", 2, "revisão pelo caderno de erros e questões"),
  ("CI", 3, "revisão por questões"),
  ("RL", 3, "contagem e probabilidade (1.10 e 2.2); estatística descritiva (2.1); gráficos e tabelas (1.8)"),
  ("AG", 2, "modelos de administração pública, governança, transparência e governo digital (2)"),
  ("IN", 2, "leitura e questões de textos em inglês no padrão FGV"),
  ("PT", 2, "sintaxe, concordância, regência, crase e pontuação (6 a 9)"),
 ]),
 ("Semana 12 – 08/03 a 14/03", "Simulado completo no sábado, nos horários da prova (8h às 12h e 15h às 19h), com a prova de Auditor de 2023.", [
  ("SR", 6, "simulado completo cronometrado e correção, anotando os erros por disciplina"),
  ("DT", 3, "revisão pelo caderno de erros; uma discursiva"),
  ("LA", 3, "revisão pelo caderno de erros; uma discursiva"),
  ("CT", 2, "questões de lançamentos e demonstrações"),
  ("DP", 2, "revisão: segurados, salário de contribuição e contribuições"),
  ("AU", 2, "revisão: omissão de receitas e passivo fictício"),
  ("FD", 2, "revisão: IA, segurança da informação, LGPD e LAI"),
 ]),
 ("Semana 13 – 15/03 a 20/03", "Local de prova sai em 15/03. Sem conteúdo novo; pare no sábado à tarde e descanse. Prova no domingo, 21/03.", [
  ("SR", 10, "releitura do caderno de erros de todas as disciplinas, começando pelas que foram pior no simulado"),
  ("DT", 3, "revisão final e uma discursiva"),
  ("LA", 2, "revisão final e uma discursiva"),
  ("PT", 2, "questões de interpretação e reescrita"),
  ("DC", 1, "revisão dos artigos 5º e 37 e do Sistema Tributário"),
  ("LT", 1, "revisão de CBS, Imposto Seletivo e Imposto de Renda"),
  ("IN", 1, "um texto com questões"),
 ]),
]

# --- conferências
tot = {k: 0 for k in D}
for label, note, items in W:
    s = sum(h for _, h, _ in items)
    assert s == 20, (label, s)
    for k, h, _ in items: tot[k] += h
for k, v in D.items():
    assert tot[k] == v[4], (k, tot[k], v[4])
assert sum(tot.values()) == 260
assert sum(v[1] for v in D.values()) == 140 and sum(v[2] + v[3] for v in D.values()) == 280

def br(x): return f"{x:.0f}%".replace(".", ",")
rows = ["| Disciplina | Questões | Pontos | % da nota | Horas | % do tempo |", "|---|---|---|---|---|---|"]
for k, (nome, q, po, pd, h) in D.items():
    if k == "SR":
        rows.append(f"| {nome} | — | — | — | {h} | {br(100*h/260)} |"); continue
    pts = f"{po} + {pd} da discursiva" if pd else f"{po}"
    rows.append(f"| {nome} | {q} | {pts} | {br(100*(po+pd)/280)} | {h} | {br(100*h/260)} |")
rows.append("| **Total** | **140** | **280** | **100%** | **260** | **100%** |")
t_disc = "\n".join(rows)

hdr = "| Disciplina | " + " | ".join(f"S{i}" for i in range(1, 14)) + " | Total |"
rows = [hdr, "|---" * 15 + "|"]
for k, v in D.items():
    cells = []
    for label, note, items in W:
        h = sum(x for kk, x, _ in items if kk == k)
        cells.append(str(h) if h else "")
    rows.append(f"| {v[0]} | " + " | ".join(cells) + f" | {v[4]} |")
rows.append("| **Total** | " + " | ".join("20" for _ in W) + " | **260** |")
t_sem = "\n".join(rows)

out = []
for label, note, items in W:
    out.append(f"### {label}\n")
    if note: out.append(note + "\n")
    for k, h, txt in items:
        out.append(f"- **{D[k][0]} ({h}h):** {txt}.")
    out.append("")
semanas = "\n".join(out).rstrip()

tpl = open(tpl_path, encoding="utf-8").read()
for key, val in (("{{TABELA_DISCIPLINAS}}", t_disc), ("{{TABELA_SEMANAS}}", t_sem), ("{{SEMANAS}}", semanas)):
    assert key in tpl; tpl = tpl.replace(key, val)
open(dst, "w", encoding="utf-8").write(tpl)
print("ok", len(tpl.splitlines()), "linhas")
print(t_disc)
