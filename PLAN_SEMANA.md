# PLAN DE LA SEMANA

## Objetivo
Publicar el sábado 25 de abril: repo en GitHub + post técnico en LinkedIn con números reales de ahorro.

---

## Sábado 18 (hoy) - Setup (2-3h)

- [ ] Clonar este proyecto a tu máquina local
- [ ] Crear repo nuevo en GitHub: `cost-killer` (público)
- [ ] `git init`, primer commit, push
- [ ] Crear entorno virtual Python 3.11+ y `pip install -r requirements.txt`
- [ ] Conseguir API keys (Anthropic y/o OpenAI), poner en `.env`
- [ ] Correr `python examples/run_benchmark.py` y verificar que funciona end-to-end
- [ ] Correr `pytest tests/` y que pase

**Deliverable del día:** repo en GitHub con el código corriendo en tu máquina.

---

## Domingo 19 - Mejorar el router (2-3h)

- [ ] Agregar más patrones al router (revisar queries reales tuyas o de tu trabajo)
- [ ] Agregar soporte para modelos de Bedrock (Llama 3 self-hosted)
- [ ] Mejorar la estimación de baseline en `SessionMetrics` (usar tokens reales, no promedios)

**Deliverable:** router más robusto, baseline más preciso.

---

## Lunes 20 - Cache robusto (2h)

- [ ] Probar diferentes thresholds de similitud (0.88, 0.90, 0.92, 0.95) y medir
- [ ] Agregar TTL al cache (entradas expiran después de N horas)
- [ ] Escribir test del cache semántico

**Deliverable:** cache que puedes defender con números de falsos positivos/negativos.

---

## Martes 21 - Dataset realista (2h)

- [ ] Crear dataset de 50-100 queries realistas de chatbot de soporte
- [ ] Incluir mezcla real: 60% simples, 30% medias, 10% complejas
- [ ] Incluir queries repetidas y semi-repetidas para que el cache tenga trabajo

**Deliverable:** `examples/dataset_soporte.json` con queries reales.

---

## Miércoles 22 - Benchmark serio (3h)

- [ ] Correr benchmark completo: 1000 queries
- [ ] Medir: costo real, costo baseline, latencia, cache hit rate, calidad
- [ ] Para calidad: sample de 20 respuestas, tú las evalúas ciegamente comparando con GPT-4

**Deliverable:** números reales que puedas publicar con confianza.

---

## Jueves 23 - Dashboard + AWS (3h)

- [ ] Script simple que genere gráficas (matplotlib o rich) con los resultados
- [ ] Opcional ambicioso: deploy del engine como Lambda con API Gateway + Terraform
- [ ] Agregar `infra/main.tf` con la infraestructura mínima

**Deliverable:** visualizaciones y, si da tiempo, deploy en AWS.

---

## Viernes 24 - Escribir el post (3h)

Estructura sugerida del post:

1. **Hook**: "Una empresa gastaba $X al mes en OpenAI. Le bajé el costo 82%. Así lo hice."
2. **El problema**: muchas empresas están overpagando porque mandan TODO a GPT-4.
3. **Las 3 técnicas**: router, cache semántico, métricas.
4. **Los números**: tabla con antes/después.
5. **El código**: link al repo.
6. **CTA**: "Si tu empresa está gastando >$3K/mes en LLMs, hablemos."

- [ ] Primera versión del post
- [ ] README del repo pulido con los números del benchmark
- [ ] Capturas de pantalla del reporte

**Deliverable:** post listo para publicar + README final.

---

## Sábado 25 - PUBLICAR (2h)

- [ ] Push final al repo
- [ ] Publicar post en LinkedIn (y opcionalmente Medium o dev.to)
- [ ] Compartir en 2-3 comunidades (r/LocalLLaMA, grupos de Telegram de IA LATAM, etc)
- [ ] Mandarme el link 😎

**Deliverable:** publicado. Terminado. Hecho.

---

## Reglas del juego

1. **Hecho es mejor que perfecto.** Si el viernes la infra de AWS no quedó, publicas igual y mencionas "next steps".
2. **2 horas mínimas por día.** No negociable. Pon alarma.
3. **Si te trabas técnicamente más de 30min, preguntas.** No te quedes atascado.
4. **No agregues features no listadas.** Scope creep es el asesino de proyectos.
5. **El domingo 26 me cuentas cómo te fue.** Bien o mal, con datos.
