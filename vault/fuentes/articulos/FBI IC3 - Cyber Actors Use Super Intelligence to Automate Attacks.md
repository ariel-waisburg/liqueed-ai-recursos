---
title: "Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector"
autor: "FBI, Internet Crime Complaint Center (IC3)"
tipo: articulo
plataforma: "ic3.gov"
url: "https://www.ic3.gov/PSA/2026/PSA261205"
idioma: "en"
publicado: "2026-12-05"
guardado: 2026-12-07
temas:
  - gobernanza-ia
tags:
  - calidad-y-evals
  - delegacion-y-supervision
perfil:
  - tecnico
madurez: escalando
valor: aplicado
esfuerzo: "10-30min"
minutos: 12
minutos_origen: medido
estado: resumido
publish: false
---

# Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector

**FBI, Internet Crime Complaint Center (IC3)** · articulo · ic3.gov · 2026-12-05 · [link](https://www.ic3.gov/PSA/2026/PSA261205)

Temas: [[Gobernanza de IA]]

## Por qué lo guardé
Lo sumamos porque describe cómo se ven los ataques automatizados con agentes y trae una lista concreta de controles y registros. Le da a gobernanza el lado de seguridad operativa que las fichas de regulación no cubren.

## En una línea
Alerta del FBI e IC3 (I-120526-PSA) sobre campañas que usan agentes para automatizar desde el reconocimiento hasta la exfiltración, y sobre los controles y registros que pide a las organizaciones.

## Ideas clave
- El aviso, del 5 de diciembre de 2026, actualiza tácticas e indicadores de ataques "SI-enabled": actores que usan frameworks como ARTEX para encadenar fases de una intrusión. El FBI lo sitúa al menos desde octubre de 2026, con objetivos en gobierno, fuerzas de seguridad y otros sectores de infraestructura crítica.
- Cómo se ven en la red: ráfagas de tráfico, reconocimiento automático, consultas encadenadas a APIs, creación rápida de cuentas y uso, en segundos, de credenciales recién obtenidas. A veces aparecen cadenas como "artex" en user agents o nombres de archivo; también user agents que imitan palabras "amistosas" ("authorized", "security-scan").
- Los indicadores que lista (direcciones IP, user agents) envejecen rápido. El propio FBI pide contrastarlos con la telemetría actual antes de bloquear, porque en la nube una IP usada para un ataque puede reasignarse después a un servicio legítimo.
- Lo que dura está en "Tips to Protect Yourself": inventario de lo expuesto a internet (incluidos portales de socios, backends móviles y apps periféricas); mínimo privilegio para aplicaciones y service principals; límites y alertas de volumen en APIs de negocio críticas; gestión de secretos en código, pipelines y variables; y contención automática (revocar credenciales, aislar sistemas), porque estos ataques van más rápido que una respuesta solo humana.
- También pide preservar registros de sign-in (sobre todo de service principals), auditoría de identidad, telemetría de APIs y tráfico saliente, incluidas conexiones a APIs de modelos. Advierte que un sistema interno que lea correo, facturas o tickets no debería pagar, cambiar registros o alterar configuraciones sin validación humana.
- No es una guía para adoptar IA: es para defenderse de ataques que la usan. Complementa un producto anterior del FBI sobre ARTEX (13 de noviembre de 2026).

## Relacionado
- [[OWASP - Top 10 2025 de riesgos para LLMs y aplicaciones de IA generativa]]
- [[NIST - Perfil de IA generativa del AI RMF]]
- [[IMDA - Model AI Governance Framework for Agentic AI]]

## Mis notas


## Texto original
Resumido a partir del texto completo de la alerta en ic3.gov, sin copiarla. No transcribimos la lista de indicadores (IPs y user agents).
