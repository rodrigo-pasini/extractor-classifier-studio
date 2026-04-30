# Arquitetura

Documentação evolui ao longo das 13 semanas. Diagrama final entra no passo 6 (Documentação final) da semana 12.

## Visão atual (esqueleto)

```
[ HTTP client ] --> POST /extract --> [ FastAPI ] --> [ Provider SDK ]
                                            |
                                            +---> [ Pydantic schema validate ]
                                            |
                                            +---> JSON response
```

## Decisões arquiteturais (a registrar à medida que aparecem)

### Por que FastAPI e não Flask?

(A registrar na semana 1.)

### Por que Pydantic v2 com Literal e não Enum?

Convenção do Instructor cookbook. Ver justificativa em
[alunos/rodrigo-pasini/notas/prompting/openai-prompting.md](https://github.com/rodrigo-pasini/ai_engineering/blob/main/alunos/rodrigo-pasini/notas/prompting/openai-prompting.md).

### Por que separar prompts em arquivos?

(A registrar na semana 1, junto com a decisão de formato: md, yaml ou prompty.)

## Próximas decisões a tomar

- Semana 1: formato de prompts versionados, escolha de modelo padrão.
- Semana 2: formato de dataset de evals, quais métricas calcular.
- Semana 3: ferramenta de tracing (Langfuse vs LangSmith vs Phoenix), estratégia de cache.

## Modelo de ameaças e mitigações

(Seção obrigatória pelo
[checklists/seguranca-transversal.md](https://github.com/rodrigo-pasini/ai_engineering/blob/main/checklists/seguranca-transversal.md).
Preenche na semana 12 ou antes se algum risco aparecer.)
