# STACK.md

## Lenguajes y versiones

- **Python 3.11+** (obligatorio por mejoras de tipos y performance)
- **Terraform 1.7+** (para infra AWS)

## Dependencias principales

Ver `requirements.txt` para la lista completa. Las más importantes:

- `anthropic` — SDK oficial de Claude
- `openai` — SDK de OpenAI
- `sentence-transformers` — embeddings locales para cache semántico (no depender de APIs externas para esto)
- `boto3` — AWS SDK
- `rich` — output CLI bonito
- `pytest` — testing

## Arquitectura

```
Usuario → Engine → Router (decide modelo) → Cache (lookup) → LLM (si no cache) → Respuesta
                                                    ↓
                                               Métricas
```

## Convenciones de código

- **Type hints obligatorios** en funciones públicas
- **Docstrings** en clases y funciones públicas, estilo corto (1-3 líneas)
- **Sin comentarios obvios** (el código debe ser autoexplicativo)
- **Snake_case** para variables y funciones, **PascalCase** para clases
- **Imports ordenados**: stdlib, third-party, locales (separados por línea en blanco)
- **Líneas máx 100 chars**
- **No usar `print` en código de librería** — usar `logging` o retornar datos

## Estructura de carpetas

```
cost-killer/
├── src/              # Código de la librería
├── tests/            # pytest tests
├── examples/         # Scripts demo y benchmarks
├── infra/            # Terraform para AWS
├── docs/             # Documentación técnica
└── .ai/              # Contexto para asistentes IA
```

## AWS (cuando aplique)

- **Región default**: `us-east-1` (mejor disponibilidad de Bedrock)
- **Servicios core**: Lambda (inferencia), DynamoDB (cache persistente), CloudWatch (métricas), API Gateway (endpoint público)
- **IaC**: Terraform, nunca clicks en consola
- **Costos**: siempre estimar antes de aprovisionar, preferir serverless

## Testing

- Tests unitarios mínimos para: router, cache, pricing
- Tests de integración opcionales (requieren API keys)
- Mocks para llamadas a LLMs en CI

## Git

- Branch principal: `main`
- Commits en inglés, imperativo: "Add router logic", no "Added router logic"
- PRs innecesarios si trabajas solo; commits directos a main está bien al principio
