# Evals

Datasets rotulados e runner de avaliação para validar prompts e modelos.

## Status atual

Pasta vazia, marcador apenas. Evals formais começam na **semana 2** do plano de 90 dias, conforme exigência transversal do framework eng_ia
([checklists/semana-dod.md](https://github.com/rodrigo-pasini/eng_ia/blob/main/checklists/semana-dod.md)).

## O que entra aqui

- `cases/` com casos rotulados em YAML ou JSONL (formato a decidir na semana 2).
- `runner/` com script Python que carrega os casos, roda o endpoint /extract, calcula métricas (acurácia por classe, F1, taxa de parse JSON válido, latência, custo).
- `reports/` com relatórios versionados por execução.

## Origem dos casos rotulados

Candidato forte (proposto pelo Curador, pendente de catalogação no framework):

- [Tobi-Bueck/customer-support-tickets](https://huggingface.co/datasets/Tobi-Bueck/customer-support-tickets), 61.8k tickets sintéticos com `queue` (10 categorias), `priority` (3 níveis) e `tag_1..6`. Licença CC BY-NC 4.0, sem PII.

Para o benchmark mínimo da semana 2 (20 casos), uma amostra estratificada já basta.
Para os 100 da semana 3, fazer amostragem estratificada por classe de severidade.
