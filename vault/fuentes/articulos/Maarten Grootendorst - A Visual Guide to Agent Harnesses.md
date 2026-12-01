---
title: "A Visual Guide to Agent Harnesses"
autor: "Maarten Grootendorst"
tipo: articulo
plataforma: "newsletter.maartengrootendorst.com"
url: "https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses"
idioma: "en"
publicado: "2026-11-30"
guardado: 2026-12-01
temas:
  - desarrollo-agentico
  - fundamentos-ia
tags:
  - harness-engineering
  - agent-engineering
perfil:
  - tecnico
madurez: explorando
valor: concepto
esfuerzo: "10-30min"
minutos: 21
minutos_origen: medido
estado: resumido
publish: false
---

# A Visual Guide to Agent Harnesses

**Maarten Grootendorst** · articulo · newsletter.maartengrootendorst.com · 2026-11-30 · [link](https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses)

Temas: [[Desarrollo con agentes]] · [[Fundamentos técnicos de IA]]

## Por qué lo guardé
Lo sumamos porque, con diagramas y lecturas del código, muestra qué agrega el harness alrededor del modelo. Complementa las fichas de Raschka y Böckeler sin repetirlas: acá la comparación es entre cuatro harnesses de código abierto, en una versión puntual de cada uno.

## En una línea
Guía visual de Maarten Grootendorst que compara, a partir del código, cómo Pi, OpenCode, Hermes y OpenClaw convierten al modelo en un agente.

## Ideas clave
- El modelo es una máquina de tokens, sin estado. El harness es todo lo que lo rodea: arma los prompts, ejecuta herramientas, guarda sesiones y aplica límites. Un mismo modelo, en harnesses distintos, produce agentes distintos.
- Parte de TinyAgent, un harness educativo de menos de veinte líneas, y lo compara con cuatro harnesses de código abierto en una versión fija (Pi 1.2.0, OpenCode 2.0.29, Hermes 0e427d7, OpenClaw 2026.10.3), porque el código cambia rápido.
- Las diferencias que recorre: compactación del contexto (Hermes compacta antes que los demás), memoria y almacenamiento de sesiones (OpenCode usa una base; OpenClaw guarda logs diarios), skills, subagentes y canales.
- Pi apunta a ser mínimo y extensible; OpenCode comparte un servidor entre clientes y usa subagentes para comprimir contexto; Hermes reincorpora skills a la memoria (trae más de 50); OpenClaw se acerca más a un asistente personal, con más de 30 canales.
- No recomienda uno: la elección depende de lo que se busque (tamaño, conectores, uso como agente de código o como asistente). Cierra invitando a su libro; las comparaciones no dependen de comprarlo.

## Relacionado
- [[Sebastian Raschka - Components of a Coding Agent]]
- [[Birgitta Böckeler - Harness engineering for coding agent users]]
- [[Santi - Harness Engineering explicado desde cero]]

## Mis notas


## Texto original
Resumido a partir del texto completo publicado en el newsletter del autor, sin copiarlo. Las comparaciones corresponden a las versiones que indica el artículo (noviembre de 2026).
