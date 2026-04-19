# ADR 0001: Cache semántico en memoria para MVP

**Fecha**: 2026-04-18
**Estado**: Aceptada
**Decisor**: yo

## Contexto

Necesitamos cache semántico para evitar llamadas repetidas al LLM. Opciones consideradas:

1. Cache en memoria con persistencia a JSON
2. Redis con RedisSearch + embeddings
3. DynamoDB + búsqueda manual
4. Pinecone / Weaviate / Qdrant
5. pgvector en Postgres

## Decisión

**Para el MVP: opción 1 (memoria + JSON).**

## Razones

- **Simplicidad**: cero infra externa, el benchmark corre con solo clonar el repo
- **Costo**: $0 durante desarrollo y demo
- **Suficiente para el scope**: el benchmark maneja <1000 queries
- **Velocidad de desarrollo**: implementar y validar la idea primero, optimizar después

## Trade-offs aceptados

- No escala más allá de ~10K entradas
- Búsqueda O(n) con embeddings (sin índice)
- No hay concurrencia real

## Cuándo revisar

Migrar a **pgvector** o **DynamoDB + FAISS** cuando:
- Alcancemos 1000+ entradas en un solo cliente
- Necesitemos deploy en producción para un cliente real
- El lookup tarde >200ms consistentemente

## Referencias

- `src/cache.py` — implementación actual
