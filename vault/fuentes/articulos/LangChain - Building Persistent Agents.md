---
title: "Building Persistent Agents"
autor: "Sydney Runkle, Victor Moreira, Harrison Chase y Nathan Drezner (LangChain)"
tipo: articulo
plataforma: "langchain.com"
url: "https://www.langchain.com/blog/building-persistent-agents"
idioma: "en"
publicado: "2026-12-08"
guardado: 2026-12-14
temas:
  - agentes-y-evals
  - gobernanza-ia
tags:
  - agent-engineering
  - calidad-y-evals
perfil:
  - tecnico
madurez: escalando
valor: concepto
esfuerzo: "30-90min"
minutos: 42
minutos_origen: medido
estado: resumido
publish: false
---

# Building Persistent Agents

**Sydney Runkle, Victor Moreira, Harrison Chase y Nathan Drezner (LangChain)** · articulo · langchain.com · 2026-12-08 · [link](https://www.langchain.com/blog/building-persistent-agents)

Temas: [[Agentes y evals]] · [[Gobernanza de IA]]

## Por qué lo guardé
Lo sumamos porque ordena los agentes que trabajan solos hacia un objetivo duradero en tres miradas: cómo se diseñan, cómo se observan con trazas y evals, y cómo se gobiernan con permisos aplicados fuera del prompt. Es material de un vendor y buena parte de los ejemplos depende de LangSmith, pero las ideas sirven sin la herramienta.

## En una línea
Define los "agentes persistentes" (con objetivo, siempre activos, que mejoran y trabajan en varias superficies) y los mira desde tres ángulos: comportamiento diseñado, observado y gobernado.

## Ideas clave
- Llaman agentes persistentes a los que trabajan hacia un objetivo que dura más que una corrida, se despiertan por eventos o agendas, aprenden de corridas anteriores y actúan en las herramientas del equipo (por ejemplo Slack).
- Un objetivo describe un resultado y una responsabilidad continua, no una tarea: conviene darle una meta medible y métricas para que el agente se corrija solo.
- Comportamiento diseñado: separan el arnés (cómo razona y maneja contexto) de la infraestructura que lo despierta y lo ejecuta. Con agentes de larga duración, la infraestructura pesa tanto como el arnés.
- Comportamiento observado: cuando nadie mira la corrida, las trazas y las evals son el registro principal. Proponen evals offline sobre trazas guardadas y evals online sobre tráfico real, y evaluar el camino y no solo la respuesta final.
- Comportamiento gobernado: los permisos se hacen cumplir de forma determinista, fuera del prompt, con un registro de qué agentes existen, para quién actúan, qué pueden hacer, cómo detenerlos y qué hicieron.
- Es un texto con tono de producto: buena parte de los ejemplos y de la arquitectura dependen de LangSmith, y cierra con una oferta de prueba. Las ideas se entienden sin la herramienta, pero conviene leerlo sabiendo que es material de una plataforma.

## Relacionado
- [[Anthropic - Building always-on agents]]
- [[Kiran Prakash - Long-horizon agents and durable execution]]
- [[IMDA - Model AI Governance Framework for Agentic AI]]

## Mis notas


## Texto original
Resumido a partir del texto completo del post en langchain.com, sin copiarlo. No abrimos los productos ni la documentación que enlaza.
