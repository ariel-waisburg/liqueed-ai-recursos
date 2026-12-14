---
title: "Agentes y evals"
tipo: tema
tags: []
slug: agentes-y-evals
publish: false
---

# Agentes y evals

Cómo se diseñan, evalúan y operan agentes.

## Fuentes

- [[Aaron Levie - La mayoría de los flujos enterprise todavía no tiene agentes]]: El CEO de Box sostiene que la mayoría de los flujos enterprise todavía no tiene agentes de verdad, y que el salto viene de rediseñar procesos, no de prompts individuales.
- [[Aaron Levie - Lo que dicen los líderes de IT sobre agentes]]: Lo que el CEO de Box escuchó de líderes de IT de grandes empresas: de la era del chat a los agentes, gestión del cambio, presupuestos de tokens y sistemas legados.
- [[Abundly - Webinar Road to AI Agents in Your Organization]]: Webinar sobre cómo pasar del chat con IA a agentes que generan valor: dónde buscar casos de uso, el problema de la caja negra y de piloto a portfolio. _(resumido-parcial)_
- [[Abundly AI - Plataforma de agentes]]: Plataforma europea donde los equipos de negocio construyen sus propios agentes en lenguaje natural y IT pone los controles.
- [[Agent Skills - Especificación abierta]]: Especificación abierta de Agent Skills: carpetas con instrucciones y scripts que un agente carga solo cuando las necesita. _(resumido-parcial)_
- [[angel - Graph Engineering con Opus 5]]: 14 pasos para pasar de agentes en fila a un grafo que reparte el trabajo entre varios agentes, verifica lo que sale y controla el costo. _(resumido-parcial)_
- [[Anthropic - Building always-on agents]]: Arquitectura de agentes con estado que trabajan solos en segundo plano: cuándo se despiertan, qué recuerdan y cómo le avisan al usuario.
- [[Anthropic - Building effective agent automations]]: Patrones para agentes que corren solos con una agenda: un marcador por fuente, no confundir una lectura fallida con un día en calma, y confirmar el envío antes de registrarlo.
- [[Anthropic - Effective context engineering for AI agents]]: Guía de Anthropic para elegir en cada paso la información mínima y útil que ve un agente, porque el contexto es un presupuesto de atención.
- [[Anthropic - Harness design for long-running apps]]: Cómo Anthropic usa un planificador, un generador y un evaluador para que Claude construya apps completas en corridas de horas, y por qué simplificarlo cuando mejoran los modelos.
- [[Arjun Malhotra - Por qué los agentes todavía no se adoptan]]: Ocho razones por las que los agentes no se masificaron aunque la tecnología ya esté lista.
- [[Birgitta Böckeler - Harness engineering for coding agent users]]: El 'harness' es todo lo que rodea al modelo, y es donde se juega la calidad del trabajo con agentes.
- [[Calvin Grunewald - A Look Inside the Factory]]: Cómo funciona por dentro una fábrica de software casera que convierte objetivos aprobados por una persona en PRs mergeados, y qué se aprendió del human-in-the-loop.
- [[CampusX - AI Engineering Roadmap]]: Roadmap de 16 niveles para volverse AI engineer, de los fundamentos de software a RAG, agentes, evals, LLMOps y entrevistas. _(resumido-parcial)_
- [[Cloudflare - Code Mode]]: En vez de llamar herramientas MCP una por una, el agente escribe código contra una API tipada que corre en un sandbox.
- [[Digital Applied - Agentic AI Maturity Model]]: Modelo de madurez de cinco etapas para la IA agéntica en empresas.
- [[distort - Agent Engineering: las 9 capas alrededor del modelo]]: Mapa de las nueve capas que se construyen alrededor del modelo para que un agente trabaje bien sin supervisión. _(resumido-parcial)_
- [[Google - Agent Quality]]: Whitepaper de Google: cuatro pilares de calidad, evaluación de afuera hacia adentro y observabilidad con logs, trazas y métricas.
- [[Google - Agent Tools and Interoperability with MCP]]: Whitepaper de Google: diseño de herramientas para agentes y MCP, con sus riesgos de seguridad para uso en empresas.
- [[Google - Context Engineering, Sessions and Memory]]: Whitepaper de Google: cómo armar el contexto de un agente con sesiones y memoria de largo plazo.
- [[Google - Introduction to Agents]]: Whitepaper de Google: modelo, herramientas y orquestación, y una taxonomía de cinco niveles de sistemas con agentes.
- [[Google - Prototype to Production]]: Whitepaper de Google: evaluación como compuerta, CI/CD, despliegues graduales, operación y protocolo A2A para llevar agentes a producción.
- [[Hugging Face - Curso de agentes IA]]: Curso gratuito, con versión en español, de los fundamentos de los agentes a smolagents, LangGraph y LlamaIndex.
- [[IMDA - Model AI Governance Framework for Agentic AI]]: Marco de gobierno para agentes: acotar riesgos, responsabilidad humana, controles técnicos y formación de quien los usa. _(resumido-parcial)_
- [[John Suh - Agent platform of 2027]]: Visión de una plataforma de agentes como sistema operativo de la capa de aplicación: actores, filesystem compartido, inbox, listeners y apps que cada usuario modifica.
- [[Kaggle y Google - 5-Day AI Agents Intensive]]: Guía a tu ritmo con cinco whitepapers, podcasts y codelabs de Google y Kaggle sobre agentes, de herramientas a producción.
- [[Kiran Prakash - Long-horizon agents and durable execution]]: Patrón de ejecución durable para agentes que trabajan días o semanas: recuperarse de una falla sin repetir pasos ni perder estado.
- [[LangChain - Building Persistent Agents]]: Qué es un agente persistente (con objetivo, siempre activo, que mejora) y cómo diseñarlo, observarlo y gobernarlo; con tono de producto de LangSmith.
- [[lauren - Automate Anything with Grok Bot]]: Cómo pensar una automatización con un bot (objetivo, proceso, criterio implícito, feedback y disparadores), contado para cualquier persona. _(resumido-parcial)_
- [[Lorna Suriano - Cuál es el número óptimo de agentes]]: Reglas para elegir entre un agente, varios en paralelo o un pipeline, a partir de cuatro estudios.
- [[Lotte Verheyden - How to build an eval set you can maintain]]: Cómo elegir pocas métricas de evaluación, salidas de fallas reales y atadas a una decisión.
- [[Louis Valli - Cómo entregar un agente a un cliente]]: Cómo entregarle un agente de IA a un cliente: tres modelos, desde llave en mano hasta una solución empaquetada. _(resumido-parcial)_
- [[Lucas Biagetti - Sistemas con IA, del organigrama al diagrama de arquitectura]]: Las cuatro capas clásicas aplicadas a sistemas con IA: los modelos como infraestructura y los agentes solo en la capa de aplicación.
- [[Matteo Vaccari - Tests as data]]: Si la IA escribe código y tests, el contrato tiene que estar en datos de test legibles, no en el código de test que el agente puede cambiar.
- [[McKinsey - Transforming tech services for agentic AI]]: La IA agéntica amenaza el negocio de los proveedores de servicios tecnológicos pero también les abre una oportunidad mayor, si reinventan su propuesta. _(resumido-parcial)_
- [[Notion - A new shape for work]]: Guía de un vendor (unos 50 min) sobre contexto compartido y agentes compartidos para equipos.
- [[OpenAI - A practical guide to building agents]]: Guía práctica de OpenAI para diseñar y desplegar agentes.
- [[OWASP - Top 10 2025 de riesgos para LLMs y aplicaciones de IA generativa]]: Los diez riesgos de seguridad más importantes en aplicaciones con LLMs y cómo mitigarlos, en español. _(resumido-parcial)_
- [[Praveen Neppalli Naga - Agentic Pods en Uber]]: Cómo Uber junta a un ingeniero con un experto de negocio para lanzar un agente en dos semanas.
- [[Primo - Cómo evitamos que el AI slop arruine nuestros tests]]: Cómo un equipo argentino-mexicano les enseñó a sus agentes de código a escribir tests que valgan la pena.
- [[roadmap.sh - AI Engineer Roadmap]]: Roadmap interactivo y comunitario para volverse AI engineer: LLMs, prompting, seguridad, embeddings, bases vectoriales, RAG, agentes, multimodal y MCP. _(resumido-parcial)_
- [[Santi - Agentes de IA 101]]: Qué es un agente y de qué piezas está hecho, en español y sin pedir programación.
- [[Santi - Cuándo usar un workflow y cuándo un agente]]: La diferencia entre un workflow y un agente está en quién decide el siguiente paso; autonomía solo cuando hace falta.
- [[Santi - Harness Engineering explicado desde cero]]: Introducción desde cero al harness engineering: las piezas del sistema que rodea al modelo y por qué hay que medirlo y mejorarlo. _(resumido-parcial)_
- [[Sergii Makarevych - Agentic evals]]: Evaluar a un agente por lo que cambió y por si lo resuelve siempre, antes de darle permisos.
- [[Sergii Makarevych - Eval-driven development]]: Escribir las evals antes de construir y usarlas para elegir modelo, retrieval y diseño.
- [[Sergii Makarevych - Evals how to know whether an AI system actually works]]: Introducción a las evals en lenguaje llano: armar pruebas, calificar y validar al evaluador.
- [[Sergii Makarevych - How to write and test agent skills with evals]]: Medir si un agente sigue una skill y si seguirla mejora el resultado.
- [[Stanford - CS 329Z Engineering AI Agents]]: Curso de otoño 2026 de Stanford para construir, evaluar y proteger sistemas con agentes.
- [[Uber - How Uber Evals 1 Million Agent Skill Invocations]]: Cómo Uber distribuye, evalúa y mejora más de 5.000 skills de agentes en toda la empresa.
- [[Uber - Running a Software Factory Efficiently]]: Cómo Uber controla el costo de su fábrica de software con agentes sin frenar la adopción.
- [[Vercel - Agents are users, so your software needs evals]]: Si los agentes usan tu software en nombre de las personas, hay que medir qué tan bien completan tareas con él.
- [[Vercel - Lead Processing Agent]]: Plantilla de referencia de un agente que califica leads entrantes, con aprobación humana.
- [[Will Larson - Facilitating AI adoption at Imprint]]: Cómo una empresa encaró la adopción de IA como esfuerzo de toda la compañía, con líderes que construyen.
- [[Writer - The AI Agent Owner]]: Los roles nuevos que aparecen cuando una empresa empieza a trabajar con agentes.
- [[Yan et al. - What We Learned from a Year of Building with LLMs (Part I)]]: Lecciones tácticas de un año construyendo productos con LLM: prompting, RAG, flujos de trabajo y evaluación.

## Ideas propias

_(Tus notas sobre este tema van en `notas/` y se linkean acá.)_
