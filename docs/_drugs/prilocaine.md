---
layout: default
title: Prilocaine
parent: Solo Predicción del Modelo (L5)
nav_order: 533
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Prilocaine: nueva indicación predicha, Conjuntivitis papilar (nivel de evidencia L5). Indicación original: Lidocaína combinaciones (anestesia local)"
monitor_inn: "prilocaine"
predicted_indications: ["papillary conjunctivitis", "manic bipolar affective disorder", "bronchitis", "migraine disorder", "neuralgia", "migraine with brainstem aura", "atopic eczema", "allergic asthma", "rhinitis", "rosacea conjunctivitis"]
---

# Prilocaine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
{: .fs-6 .fw-300 }

---

## Índice
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Informe de evaluación farmacéutica

</div>

## Prilocaína: De Lidocaína en Combinaciones (anestesia local) a Conjuntivitis Papilar
{: .text-alpha }

## Resumen en Una Frase

La prilocaína es un anestésico local de tipo amida, registrado en Colombia como producto único y en combinación con lidocaína (crema tópica y soluciones inyectables).
El modelo TxGNN predice que podría ser efectiva para **conjuntivitis papilar**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; es solo una predicción computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Lidocaína combinaciones (anestesia local) |
| Nueva Indicación Predicha | Conjuntivitis papilar |
| Puntaje de Predicción TxGNN | 0.9978 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Prilocaine (traducción no oficial): «La prilocaína estabiliza la membrana neuronal al inhibir los flujos iónicos necesarios para el inicio y la conducción de los impulsos, con lo que produce la acción anestésica local.» Texto original en inglés: "Prilocaine stabilizes the neuronal membrane by inhibiting the ionic fluxes required for the initiation and conduction of impulses, thereby effecting local anesthetic action." ([DailyMed: Citanest Plain (prilocaine hydrochloride) prescribing information, Dentsply Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=db23a56f-1e41-4843-9220-1b2e3059db41), versión del 2021-11-10; consultado el 2026-11-19). Según la información conocida, la prilocaína es un anestésico local de tipo amida que bloquea los canales de sodio dependientes de voltaje, lo que impide la conducción del impulso nervioso. Su eficacia como anestésico local está bien establecida.

La relación con la conjuntivitis papilar, una enfermedad inflamatoria o alérgica de la superficie ocular, es débil. No se identificó un mecanismo plausible que conecte el bloqueo de canales de sodio con el control de la inflamación alérgica ocular, por lo que cualquier vínculo sería especulativo.

Además, la exposición ocular a anestésicos locales conlleva riesgo de toxicidad corneal. La puntuación alta del modelo debe interpretarse como una hipótesis para explorar, no como una señal de eficacia.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20023782 | PRESTIGE® PRILOCAINA CLORHIDRATO AL 4% | SOLUCION INYECTABLE | PRILOCAINA | Vigente |
| 20227791 | PRILOTEKAL® | SOLUCION INYECTABLE | PRILOCAINA | Vigente |
| 218965 | ANESTECIN® CREMA | CREMA TOPICA | LIDOCAINA COMBINACIONES | Vigente |
| 20231452 | EMLA® CREMA | CREMA TOPICA | LIDOCAINA COMBINACIONES | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-prilocaine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Prilocaine los datos contienen 4 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 2 |
| Forma farmacéutica | CREMA TOPICA | 2 |
| Titular del registro | PRODUCTORA Y COMERCIALIZADORA ODONTOLOGICANEW STETIC S.A. | 1 |
| Titular del registro | B BRAUN MELSUNGEN AG. | 1 |
| Titular del registro | ROPSOHN THERAPEUTICS S.A.S. | 1 |
| Titular del registro | ASPEN LABS S.A. DE C.V.. | 1 |
| Descripción ATC | PRILOCAINA | 2 |
| Descripción ATC | LIDOCAINA COMBINACIONES | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-prilocaine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (relaciones fármaco-enfermedad del modelo, no texto de prospecto): hipertensión, epilepsia, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, diabetes mellitus y cetoacidosis diabética, enfermedad coronaria e infarto de miocardio, hemoglobinopatías, paro cardíaco súbito, trastornos de la conducción cardíaca y bloqueo auriculoventricular, insuficiencia respiratoria, glaucoma de ángulo cerrado, miastenia gravis y enfermedades de la unión neuromuscular, deficiencia de butirilcolinesterasa, enfermedad cardiovascular, hipertiroidismo (enfermedad de Graves, tirotoxicosis).
- **Interacciones farmacológicas**: se registraron 22 interacciones, de las cuales se detallan 20 en los datos compilados: 18 de nivel mayor, 1 moderada (morfina liposomal) y 1 menor (hialuronidasa). Las principales de nivel mayor son:
  - Fármacos asociados a metahemoglobinemia: dapsona (sistémica y tópica), primaquina, tafenoquina, cloroquina, quinina, nitrito de amilo, ácido nitroso, óxido nítrico, rasburicasa, sulfasalazina.
  - Otros anestésicos locales: lidocaína (sistémica y tópica), benzocaína tópica, cincocaína tópica.
  - Otros: metoclopramida, nitrato de plata y sulfadiazina de plata tópicos.
- **Riesgo ocular específico**: el uso de anestésicos locales en el ojo puede causar toxicidad corneal, lo que es relevante para las indicaciones oculares predichas.

El texto de advertencias y contraindicaciones del prospecto de INVIMA no está disponible. Consultar el prospecto para información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para conjuntivitis papilar (0.9978) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. No hay un mecanismo plausible que la sustente y el uso ocular de anestésicos locales implica riesgo de toxicidad corneal. El medicamento está comercializado y cuenta con 4 registros sanitarios vigentes.

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción y un análisis mecanístico que justifique un posible efecto en la inflamación alérgica ocular.
- Estudios preclínicos que evalúen eficacia y tolerabilidad ocular (incluida la seguridad corneal).
- Obtener y analizar el prospecto de INVIMA para completar el tamizaje de seguridad.
- Evaluar la viabilidad regulatoria.
- Considerar priorizar otras indicaciones predichas con más respaldo. Por ejemplo, para **neuralgia** (puntaje 0.9934) existen un ensayo de Fase 2 completado con la crema de lidocaína/prilocaína y varias publicaciones clínicas (nivel L2, "Proceed with Guardrails"). Su evidencia se limita a estudios pequeños y antiguos, mayormente con la combinación con lidocaína, y exigiría vigilancia de metahemoglobinemia.

<!-- review:begin co-lic-20261105-prilocaine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar la viabilidad regulatoria, dado que no hay registros vigentes ni una vía de administración ocular compatible." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-prilocaine-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes ni una vía de administración ocular compatible" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Citanest Plain (prilocaine hydrochloride) prescribing information, Dentsply Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=db23a56f-1e41-4843-9220-1b2e3059db41) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

