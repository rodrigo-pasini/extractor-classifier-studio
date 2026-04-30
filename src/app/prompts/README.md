# Prompts versionados

Cada prompt mora em arquivo próprio nesta pasta.

## Formato (a definir na semana 1 do P1)

Três opções em avaliação:

1. **Markdown puro (`.md`)** com frontmatter YAML para metadata (modelo padrão, temperature, autor, data). Mais leve.
2. **YAML (`.yaml`)** com campos estruturados. Útil quando os prompts virarem muitos.
3. **Prompty (`.prompty`)** da Microsoft. Padrão emergente, SDK Python instalável standalone, suporta Jinja2 e role markers. Decisão depende de catalogar `microsoft/prompty` em `recursos/ferramentas.md` do framework.

A decisão final entra na nota
`alunos/rodrigo-pasini/notas/prompting/openai-prompting.md` na seção de trade-offs,
e a convenção escolhida fica documentada aqui.

## Convenção de nomenclatura sugerida

`<tarefa>__<estrategia>__v<n>.<ext>`

Exemplo: `extract__zero-shot__v1.md`, `extract__few-shot-3__v1.md`,
`extract__few-shot-3-cot__v2.md`.

## Lista atual

(Vazia. Primeiro prompt nasce no passo MVP da semana 1.)
