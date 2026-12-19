# Rota Receita

App de estudos para o concurso de Auditor-Fiscal da Receita Federal do Brasil (Edital nº 1/2026, banca FGV, prova em 21/03/2027).

**Abrir o app:** https://anamazza.github.io/rota-receita/

## O que tem

- **Hoje:** contagem até a prova, blocos da semana com registro de tempo e próximos prazos.
- **Trilha:** plano de 13 semanas de 20 horas.
- **Edital:** as 15 disciplinas com todos os tópicos do conteúdo programático, marcáveis como estudados e revisados.
- **Treino:** questões, cartões de memorização com revisão espaçada, caderno de erros e registro de discursivas.
- **Leis:** 31 normas na íntegra (texto do Planalto, sem os trechos revogados), com ida direta ao artigo e busca.

O app é uma página estática, sem cadastro. O progresso fica guardado só no navegador do aparelho; em "Ajustes" há cópia de segurança para levar de um aparelho a outro. Pode ser instalado e usado sem internet.

## Avisos

- App de estudo independente, sem vínculo com a Receita Federal ou com a FGV.
- As leis foram baixadas do site do Planalto em 19/12/2026. Para a redação oficial do dia, use o link do original dentro de cada norma.
- As questões e os cartões são autorais e servem de treino; confira sempre o edital e a legislação oficiais.

## Estrutura

| Caminho | O que é |
|---|---|
| `index.html` | O app (HTML, CSS e JavaScript, com os dados embutidos) |
| `leis/*.json` | Texto de cada norma, um parágrafo por linha |
| `manifest.json`, `sw.js`, `icons/` | Instalação e uso sem internet |
| `tools/` | Modelo e scripts de montagem (ver `tools/LEIA-ME.txt`) |
