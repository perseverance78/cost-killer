# STATE.md

> Este archivo es el corazón dinámico del proyecto. Se actualiza al final de cada sesión.
> Última actualización: 2026-04-18

## Estado actual

**Fase**: MVP día 1 (setup inicial).

**Semana 1 de 1** (publicación sábado 25 abril).

## Qué está hecho ✅

- [x] Estructura de carpetas base
- [x] Módulos: `router.py`, `cache.py`, `pricing.py`, `engine.py`
- [x] Tests básicos
- [x] Script de benchmark de ejemplo
- [x] README preliminar
- [x] Plan de la semana (`PLAN_SEMANA.md`)
- [x] Sistema de contexto para IA (esta carpeta `.ai/`)

## En qué estoy trabajando AHORA 🔨

- Configurar entorno local y hacer primer run del benchmark
- Crear repo en GitHub

## Próximo paso inmediato 🎯

1. Clonar proyecto a local
2. `pip install -r requirements.txt`
3. Configurar `.env` con API keys
4. Correr `python examples/run_benchmark.py` y verificar
5. Subir a GitHub

## Bloqueos actuales 🚧

- Ninguno reportado

## Preguntas abiertas ❓

- ¿Cuál es el threshold óptimo de similitud del cache? (0.88 vs 0.92 vs 0.95) — pendiente benchmark
- ¿Vale la pena agregar soporte de Bedrock self-hosted para el MVP o dejarlo para v2?
- ¿Dataset de queries realistas: inventar o conseguir uno público?

## Métricas que llevamos

| Fecha | Queries benchmark | Ahorro % | Cache hit rate | Notas |
|---|---|---|---|---|
| 2026-04-18 | - | - | - | Setup inicial, aún no corrido |

## Notas para la próxima sesión

- Al volver, leer este archivo primero
- Si cambiaste de modelo/asistente, empezar por `.ai/README.md`
- Continuar por "Próximo paso inmediato"
