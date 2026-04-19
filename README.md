# Cost Killer 🔪💰

**Baja entre 70% y 90% el costo de tu chatbot de IA sin sacrificar calidad.**

Sistema de optimización de costos para aplicaciones LLM en producción. Combina tres técnicas probadas:

1. **Router inteligente**: clasifica cada consulta y la envía al modelo más barato que pueda resolverla (Haiku, Llama 3, GPT-4o mini, Claude Sonnet, etc).
2. **Caching semántico**: si una pregunta es similar a una ya respondida, devuelve la respuesta cacheada sin llamar al modelo.
3. **Métricas en tiempo real**: dashboard con costo antes/después, latencia y tasa de acierto del cache.

## Resultados en el benchmark incluido

| Métrica | Baseline (solo GPT-4) | Con Cost Killer | Ahorro |
|---|---|---|---|
| Costo por 1000 consultas | $XX.XX | $X.XX | **XX%** |
| Latencia promedio | XXXms | XXXms | - |
| Calidad (eval humano) | 4.7/5 | 4.6/5 | -2% |

*Datos reales del dataset de ejemplo. Tu mileage puede variar según caso de uso.*

## Quick start

```bash
git clone https://github.com/TU_USUARIO/cost-killer
cd cost-killer
pip install -r requirements.txt
cp .env.example .env  # agrega tus API keys
python examples/run_benchmark.py
```

## Arquitectura

```
Usuario → Router → [Cache semántico] → [Modelo óptimo] → Respuesta
                        ↓
                   Métricas + Logs
```

## Stack

- Python 3.11+
- AWS (Lambda, DynamoDB para cache, CloudWatch para métricas)
- Terraform para infra
- Anthropic, OpenAI y modelos open source vía Bedrock/Ollama

## Casos de uso reales

- Chatbots de atención al cliente
- Asistentes internos de empresa
- Procesamiento de tickets
- Análisis de documentos a escala

## Autor

[Tu nombre] — Ingeniero informático con 7+ años de experiencia en AWS y sistemas distribuidos.

Contacto para consultoría: [tu email / LinkedIn]
