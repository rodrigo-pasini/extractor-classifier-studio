# Extractor & Classifier Studio

Primeiro projeto da Trilha A da jornada [eng_ia](https://github.com/rodrigo-pasini/ai_engineering). Demonstra domínio de prompting, structured outputs, validação e testes.

Origem: Fase 1, semanas 1 a 3 do plano de 90 dias.

## Objetivo

Receber texto (tickets, e-mails, eventos técnicos) e devolver JSON estruturado e validado, com comparação entre prompts e modelos.

## Definição canônica e DoD

Definição canônica do projeto vive no framework: [projetos/01-extractor-classifier-studio/README.md](https://github.com/rodrigo-pasini/ai_engineering/blob/main/projetos/01-extractor-classifier-studio/README.md).

DoD detalhado: [checklists/projeto-dod.md](https://github.com/rodrigo-pasini/ai_engineering/blob/main/checklists/projeto-dod.md).

## Status dos 7 passos

| Passo | Status | Observação |
|---|---|---|
| 1. Esqueleto | ⚠️ | Estrutura criada, falta o primeiro commit deste push. |
| 2. MVP | — | Endpoint /extract retornando JSON real com 1 prompt e 1 modelo. |
| 3. Testes | — | pytest cobrindo caminho feliz e borda; pasta evals com 20+ casos rotulados (semana 2). |
| 4. Medição | — | Tracing Langfuse, logs estruturados, p50/p95/custo (semana 3). |
| 5. Robustez | — | Timeouts, retries, prompt injection direto/indireto, PII (semana 12). |
| 6. Documentação final | — | Diagrama, trade-offs, modelo de ameaças. |
| 7. Demo | — | Vídeo curto, artigo longo no LinkedIn. |

Legenda: ✅ concluído, ⚠️ parcial, ❌ travado, — não iniciado.

Status oficial cruzado em [alunos/rodrigo-pasini/projetos.md](https://github.com/rodrigo-pasini/ai_engineering/blob/main/alunos/rodrigo-pasini/projetos.md).

## Como rodar

Pré-requisitos: Docker + Docker Compose.

```bash
cp .env.example .env
# preencher OPENAI_API_KEY e ANTHROPIC_API_KEY no .env
docker compose up --build
```

API disponível em `http://localhost:8000`. Health check:

```bash
curl http://localhost:8000/health
```

## Stack

- FastAPI (>=0.115)
- Pydantic v2 (>=2.9)
- OpenAI Python SDK
- Anthropic Python SDK
- pytest

## Limitações conhecidas

- Endpoint `/extract` ainda não funcional, retorna 501 até o passo MVP da semana 1.
- Sem evals formais (entram na semana 2).
- Sem tracing instrumentado (entra na semana 3).
- Sem múltiplos prompts ou múltiplos modelos (entram na semana 3).

## Licença

MIT (ver [LICENSE](LICENSE)).
