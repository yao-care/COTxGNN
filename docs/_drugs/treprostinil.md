---
layout: default
title: Treprostinil
parent: Solo Predicción del Modelo (L5)
nav_order: 642
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "TREPROSTINIL"
predicted_indications: ["pulmonary arteriovenous malformation (disease)", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "malformation syndrome with odontal and/or periodontal component", "Ambras type hypertrichosis universalis congenita"]
description: "Treprostinil: nueva indicación predicha, Pulmonary arteriovenous malformation (disease) (nivel de evidencia L5). Indicación original: TREPROSTINILO"
---

# Treprostinil
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Treprostinil: Pulmonary arteriovenous malformation (disease)
{: .text-alpha }

## Resumen en Una Frase

Treprostinil es un análogo de la prostaciclina, registrado en Colombia como TREPROSTINILO en presentaciones inhalada e inyectable, cuyo texto de indicación aprobada no especifica la enfermedad.
El modelo TxGNN predice que podría ser efectivo para la **hipertensión arterial pulmonar asociada a cardiopatía congénita**, con **0 ensayos clínicos** y **20 publicaciones** recuperadas (en su mayoría revisiones, series de casos y estudios observacionales) que respaldan esta dirección de forma indirecta.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | TREPROSTINILO |
| Nueva Indicación Predicha | Pulmonary arteriovenous malformation (disease) |
| Puntaje de Predicción TxGNN | 0.9970 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 11 de 11) |
| Número de Registros Sanitarios | 11 (vigentes: 11) |
| Decisión Recomendada | Hold |

**Nota sobre la selección:** la primera predicción de la lista (malformación arteriovenosa pulmonar, 0.9970) carece de evidencia (L5) y de una justificación biológica sólida; incluso la vasodilatación podría empeorar el cortocircuito. Por ello, este informe se centra en la predicción de mayor evidencia, la hipertensión arterial pulmonar asociada a cardiopatía congénita (segunda en el ranking).

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Treprostinil (traducción no oficial): «El treprostinil es un análogo de la prostaciclina. Las principales acciones farmacológicas del treprostinil son la vasodilatación directa de los lechos vasculares arteriales pulmonar y sistémico y la inhibición de la agregación plaquetaria.» Texto original en inglés: "Treprostinil is a prostacyclin analogue. The major pharmacologic actions of treprostinil are direct vasodilation of pulmonary and systemic arterial vascular beds and inhibition of platelet aggregation." ([DailyMed: Tyvaso (treprostinil) prescribing information, United Therapeutics Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbc31ab1-a80f-4b50-a3b1-39910b0fb609), versión del 2026-04-14; consultado el 2026-11-19). Según la información conocida, treprostinil es un análogo estable de la prostaciclina que activa los receptores IP, con efecto vasodilatador pulmonar, inhibición de la agregación plaquetaria y acción antiproliferativa sobre el músculo liso vascular.

La indicación original registrada (TREPROSTINILO) no especifica la enfermedad, pero el fármaco es una terapia establecida para la hipertensión arterial pulmonar (HAP) del Grupo 1. La HAP asociada a cardiopatía congénita pertenece a ese mismo grupo y comparte la patología vascular pulmonar (remodelado y vasoconstricción) sobre la que actúa el fármaco.

Como matiz de seguridad, un estudio de terapia continua con prostaciclinas en adultos con HAP asociada a cardiopatía congénita señala la preocupación teórica de que se agrave el cortocircuito derecha-izquierda. Esto debe evaluarse caso por caso.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Se muestran las publicaciones más relevantes (prioridad a estudios de cohorte sobre revisiones y casos).

<!-- review:begin co-lic-20261105-treprostinil-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros pertenecen a Ferrer Internacional S.A. y están cancelados; no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-treprostinil-1 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [29436381](https://pubmed.ncbi.nlm.nih.gov/29436381/) | 2018 | Cohorte | Heart | Evalúa la eficacia y seguridad de treprostinil subcutáneo a 12 meses en adultos con HAP asociada a cardiopatía congénita |
| [23890862](https://pubmed.ncbi.nlm.nih.gov/23890862/) | 2013 | Cohorte | Int J Cardiol | Efectos hemodinámicos y clínicos a largo plazo de prostaciclinas continuas en 8 adultos con HAP-cardiopatía congénita; aborda el riesgo teórico de empeorar el cortocircuito |
| [35000655](https://pubmed.ncbi.nlm.nih.gov/35000655/) | 2022 | Reporte de caso | Cardiol Young | Mejora hemodinámica y de capacidad de ejercicio al pasar de selexipag oral a treprostinil subcutáneo en un niño con trisomía 21 |
| [41201625](https://pubmed.ncbi.nlm.nih.gov/41201625/) | 2026 | Registro retrospectivo | J Heart Lung Transplant | Registro COMPERA: análogos parenterales de prostaciclina como terapia adicional en HAP, incluida la asociada a cardiopatía congénita |
| [35412560](https://pubmed.ncbi.nlm.nih.gov/35412560/) | 2022 | Revisión | JAMA | Revisión general del diagnóstico y tratamiento de la HAP |
| [18473715](https://pubmed.ncbi.nlm.nih.gov/18473715/) | 2008 | Revisión | Expert Opin Pharmacother | Revisión de treprostinil en hipertensión pulmonar, incluida la asociada a cardiopatía congénita |
| [36983605](https://pubmed.ncbi.nlm.nih.gov/36983605/) | 2023 | Cohorte | J Pers Med | Satisfacción de pacientes con una bomba de infusión dedicada para treprostinil subcutáneo en HAP |
| [41868707](https://pubmed.ncbi.nlm.nih.gov/41868707/) | 2026 | Reporte de caso | Respir Med Case Rep | Mejoría con sotatercept en HAP refractaria asociada a cardiopatía congénita compleja corregida |

---

<!-- review:begin co-lt-20261225-treprostinil-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Treprostinil como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT07179380](https://clinicaltrials.gov/study/NCT07179380) | Efficacy and Safety Study of Treprostinil Palmitil Inhalation Powder (TPIP) in Participants With Pulmonary Hypertension Associated With Interstitial L… | Phase 3 | Recruiting | 344 | COL003 · COL004 · COL002 y 1 centro(s) más | 2026-01-07 – 2028-12-30 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-treprostinil-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20054990 | REMODULIN ® INYECCIÓN5 MG / ML | SOLUCION INYECTABLE | TREPROSTINILO | Vigente |
| 20087950 | REMODULIN® INYECCION 2.5 MG/ ML | SOLUCION INYECTABLE | TREPROSTINILO | Vigente |
| 20087951 | REMODULIN ® INYECCIÓN 1 MG/ML | SOLUCION INYECTABLE | TREPROSTINILO | Vigente |
| 20088578 | REMODULIN ® INYECCIÓN 10 MG / ML | SOLUCION INYECTABLE | TREPROSTINILO | Vigente |
| 20154250 | TYVASO® 0.6 MG/ML AMPOLLA | SOLUCION PARA INHALACION | TREPROSTINILO | Vigente |

Se muestran 5 de 11 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-treprostinil-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Treprostinil los datos contienen 11 registro(s): 11 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 10 |
| Forma farmacéutica | SOLUCION PARA INHALACION | 1 |
| Titular del registro | FERRER INTERNACIONAL S.A | 3 |
| Titular del registro | DR. REDDY´S LABORATORIES LIMITED | 3 |
| Titular del registro | TUTEUR S.A.C.I.F.I.A. | 3 |
| Titular del registro | FERRER INTERNACIONAL S.A. | 2 |
| Descripción ATC | TREPROSTINILO | 11 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 11 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-treprostinil-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no del prospecto):** el grafo de conocimiento TxGNN asocia al fármaco con enfermedad renal, pioureter, enfermedad hepática, enfermedad de la vesícula biliar, trastornos hipotensivos, enfermedades de la coagulación sanguínea y enfermedad pulmonar. Estas relaciones no provienen del texto del prospecto y deben verificarse.
- **Interacciones farmacológicas:** se identificaron 100 interacciones en total. Las de nivel moderado incluyen epinefrina, ácido acetilsalicílico, canagliflozina, dapagliflozina, empagliflozina, ertugliflozina, manitol, dexfenfluramina, fenfluramina, efedrina, glicerina, papaverina y sibutramina. Otras, de nivel no clasificado, incluyen pantoprazol, omeprazol, lansoprazol, prednisona, simvastatina y cloruro de potasio.
- **Riesgo específico de la indicación:** posible empeoramiento del cortocircuito derecha-izquierda en cardiopatía congénita (ver sección de mecanismo).

No se dispone de advertencias ni contraindicaciones del prospecto; consultar el prospecto para esa información.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La evidencia es de nivel L3, basada en estudios observacionales, revisiones y reportes de caso, sin ensayos clínicos registrados para este subgrupo. Además, faltan los datos de seguridad del prospecto, lo que impide avanzar a la evaluación de seguridad.

<!-- review:begin co-lic-20261105-treprostinil-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, no hay registros sanitarios vigentes en Colombia y faltan los datos de seguridad del prospecto, lo que impide avanzar a la evaluación de seguridad." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-treprostinil-2 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del INVIMA (advertencias y contraindicaciones).
- Completar los datos del mecanismo de acción desde DrugBank.
- Revisar la evidencia de los ensayos pivotales de treprostinil subcutáneo en HAP del Grupo 1, que incluyeron pacientes con cardiopatía congénita.
- Evaluar el riesgo de agravar el cortocircuito en pacientes con cardiopatía congénita.
- Definir la compatibilidad de vías de administración (inhalada, subcutánea, intravenosa) con la población objetivo.

<!-- review:begin co-lic-20261105-treprostinil-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria: ambos registros están cancelados, por lo que se requeriría una nueva solicitud o reactivación. / Definir la compatibilidad de vías de administración (inhalada, subcutánea, intravenosa) con la población objetivo." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-treprostinil-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Ambos registros pertenecen a Ferrer Internacional S.A. y están cancelados; no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "no hay registros sanitarios vigentes en Colombia y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Aclarar la situación regulatoria: ambos registros están cancelados, por lo que se requeriría una nueva solicitud o reactivación" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tyvaso (treprostinil) prescribing information, United Therapeutics Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbc31ab1-a80f-4b50-a3b1-39910b0fb609) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 11 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

