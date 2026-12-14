---
title: "Sistemas con IA: del \"organigrama\" al \"diagrama\" de arquitectura"
autor: "Lucas Biagetti"
tipo: articulo
plataforma: "lucasbiagetti.com.ar"
url: "https://lucasbiagetti.com.ar/posts_html/sistemas-con-ia-organigrama-diagrama_es.html"
idioma: "es"
publicado: "2026-12-03"
guardado: 2026-12-14
temas:
  - desarrollo-agentico
  - agentes-y-evals
tags:
  - agent-engineering
perfil:
  - tecnico
madurez: escalando
valor: framework
esfuerzo: "10-30min"
minutos: 11
minutos_origen: medido
estado: resumido
publish: false
---

# Sistemas con IA: del "organigrama" al "diagrama" de arquitectura

**Lucas Biagetti** · articulo · lucasbiagetti.com.ar · 2026-12-03 · [link](https://lucasbiagetti.com.ar/posts_html/sistemas-con-ia-organigrama-diagrama_es.html)

Temas: [[Desarrollo con agentes]] · [[Agentes y evals]]

## Por qué lo guardé
Lo sumamos porque propone un orden concreto, por capas, para sistemas con varios agentes y herramientas, y está en español. Le sirve a un equipo técnico que necesita ordenar agentes y herramientas antes de escalarlos.

## En una línea
Propuesta de arquitectura para sistemas con IA: las cuatro capas clásicas de Evans (presentación, aplicación, dominio e infraestructura), con los modelos como infraestructura y los agentes solo en la capa de aplicación.

## Ideas clave
- El diagnóstico del autor: muchas discusiones sobre sistemas con agentes se parecen a un organigrama (agentes que se reparten tareas y se supervisan) más que a un diseño de software.
- Parte de una arquitectura en capas de hace más de 20 años (Evans, difundida por las guías de Microsoft): cada capa depende solo de las de abajo, y la división es lógica, no física. Se puede empezar con un monolito.
- En su versión para IA, la capa de aplicación orquesta (agentes, flujos deterministas, pipelines) y la de dominio es una caja de herramientas acotadas que no se llaman entre sí. Los modelos son infraestructura.
- Dos reglas duras: toda lógica que pueda expresarse como código tradicional se escribe así (o se registra como deuda técnica si se resolvió con un LLM por velocidad), y los agentes viven solo en la capa de aplicación.
- Trade-off que reconoce el autor: la arquitectura favorece las iteraciones siguientes y castiga la primera versión; para un prototipo descartable puede costar más de lo que aporta.
- Queda afuera la seguridad (la trata como transversal a las capas) y no presenta datos ni casos medidos: es un criterio de diseño argumentado desde su experiencia, con ejemplos de su producto Optea.

## Relacionado
- [[distort - Agent Engineering: las 9 capas alrededor del modelo]]
- [[Lorna Suriano - Cuál es el número óptimo de agentes]]
- [[OpenAI - A practical guide to building agents]]

## Mis notas


## Texto original
Resumido a partir del texto completo del post en el blog del autor, sin copiarlo. La fecha es la que figura en el índice de posts del sitio.
