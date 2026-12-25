---
layout: default
title: Duloxetine
parent: Solo Predicción del Modelo (L5)
nav_order: 240
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Duloxetine: nueva indicación predicha, Tortícolis paroxístico benigno de la infancia (nivel de evidencia L5). Indicación original: DULOXETINA"
monitor_inn: "duloxetine"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia", "obsessive-compulsive disorder", "schizotypal personality disorder", "histrionic personality disorder (disease)", "schizoid personality disorder", "paranoid personality disorder", "Ohdo syndrome and variants", "ligneous conjunctivitis", "blepharophimosis - intellectual disability syndrome, Ohdo type"]
---

# Duloxetine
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

## Duloxetina: De Duloxetina (indicación sin detallar) a Tortícolis paroxístico benigno de la infancia
{: .text-alpha }

## Resumen en Una Frase

La duloxetina es un inhibidor de la recaptación de serotonina y noradrenalina (IRSN), cuyos registros sanitarios en Colombia solo mencionan "duloxetina" como indicación, sin detallar la enfermedad aprobada.
El modelo TxGNN predice como primera opción el **tortícolis paroxístico benigno de la infancia**, pero **sin ensayos clínicos ni publicaciones** que respalden esta predicción.
Entre las predicciones evaluadas, la mejor respaldada es el **trastorno obsesivo-compulsivo (TOC)**, con **3 ensayos clínicos** y **19 publicaciones**.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | DULOXETINA (el registro no detalla la enfermedad aprobada) |
| Nueva Indicación Predicha | Tortícolis paroxístico benigno de la infancia |
| Puntaje de Predicción TxGNN | 0.9985 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 10 de 11) |
| Número de Registros Sanitarios | 11 (vigentes: 10) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Duloxetine (traducción no oficial): «Aunque se desconocen los mecanismos exactos de las acciones antidepresiva, inhibidora central del dolor y ansiolítica de la duloxetina en los seres humanos, se cree que estas acciones están relacionadas con su potenciación de la actividad serotoninérgica y noradrenérgica en el SNC.» Texto original en inglés: "Although the exact mechanisms of the antidepressant, central pain inhibitory and anxiolytic actions of duloxetine in humans are unknown, these actions are believed to be related to its potentiation of serotonergic and noradrenergic activity in the CNS." ([DailyMed: Duloxetine Delayed-Release (duloxetine hydrochloride) prescribing information, Golden State Medical Supply, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00628e5e-4c5b-2573-e063-6294a90a0e3b), versión del 2026-08-20; consultado el 2026-11-19). Según la información conocida, la duloxetina es un IRSN: aumenta la disponibilidad de serotonina y noradrenalina en el sistema nervioso central.

Para la primera predicción (tortícolis paroxístico benigno de la infancia) **no hay respaldo clínico ni bibliográfico**. Se trata de un trastorno pediátrico relacionado con la migraña, a menudo vinculado al gen CACNA1A, y la plausibilidad de la inhibición de recaptación de serotonina-noradrenalina es débil. Además, la duloxetina no está establecida para uso en lactantes. El puntaje elevado proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

Como referencia, entre las 10 predicciones principales, la que tiene mayor respaldo es el **TOC** (puesto 3; puntaje 0.9984). La inhibición de la recaptación de serotonina es el mecanismo central de los tratamientos eficaces del TOC. La **agorafobia** (puesto 2) tiene respaldo indirecto a través del trastorno de pánico. Las demás predicciones (trastornos de personalidad, síndrome de Ohdo, conjuntivitis leñosa) carecen de evidencia y de vínculo mecanístico plausible.

---

## Evidencia de Ensayos Clínicos

Para la predicción principal:

Actualmente no hay ensayos clínicos relacionados registrados.

**Referencia: TOC (predicción alternativa con mayor evidencia)**

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00464698](https://clinicaltrials.gov/study/NCT00464698) | Fase 4 | Completado | 20 | Eficacia de duloxetina en TOC; directamente relevante, pero pequeño y probablemente abierto |
| [NCT01404871](https://clinicaltrials.gov/study/NCT01404871) | N/A | Completado | 26 | Predicción de respuesta a medicamentos en TOC (clomipramina o escitalopram; duloxetina para quienes ya los habían probado) |
| [NCT02476136](https://clinicaltrials.gov/study/NCT02476136) | N/A | Desconocido | 8800 | Metaanálisis de datos individuales sobre gravedad inicial y eficacia de antidepresivos en trastornos de ansiedad; evidencia indirecta |

---

## Evidencia de Literatura

Para la predicción principal:

Actualmente no hay literatura relacionada disponible.

**Referencia: TOC (principales publicaciones)**

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [27811556](https://pubmed.ncbi.nlm.nih.gov/27811556/) | 2016 | ECA | J Clin Psychopharmacol | Ensayo doble ciego controlado de potenciación con duloxetina en TOC resistente |
| [25637377](https://pubmed.ncbi.nlm.nih.gov/25637377/) | 2015 | Estudio abierto | Int J Neuropsychopharmacol | Eficacia de duloxetina en TOC |
| [31749717](https://pubmed.ncbi.nlm.nih.gov/31749717/) | 2019 | Revisión sistemática | Front Psychiatry | Uso de duloxetina en trastornos psiquiátricos más allá de depresión y ansiedad generalizada |
| [16669725](https://pubmed.ncbi.nlm.nih.gov/16669725/) | 2006 | Revisión | J Clin Psychiatry | Revisión crítica de IRSN en TOC |
| [28477500](https://pubmed.ncbi.nlm.nih.gov/28477500/) | 2017 | Metaanálisis | J Affect Disord | Menor respuesta a placebo y antidepresivos en TOC frente a otros trastornos de ansiedad |
| [18208931](https://pubmed.ncbi.nlm.nih.gov/18208931/) | 2008 | Serie de casos | J Psychopharmacol | Cambio de inhibidores de recaptación de serotonina a duloxetina en TOC resistente |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20015007 | ALACIR® 30 | TABLETA CON CUBIERTA ENTERICA CON PELICULA | DULOXETINA | Vigente |
| 20015009 | ALACIR® 60 | TABLETA DE LIBERACION RETARDADA | DULOXETINA | Vigente |
| 20019446 | DUXETINA ® 60 MG CAPSULA DE LIBERACION RETARDADA. | CAPSULA DURA | DULOXETINA | Vigente |
| 20038991 | DUXETINA® 30 MG CÁPSULAS DE LIBERACIÓN RETARDADA | CAPSULA CON CUBIERTA ENTERICA | DULOXETINA | Vigente |
| 20083249 | NOVAFLEX® 60MG CAPSULAS DE LIBERACION RETARDADA | CAPSULA CON CUBIERTA ENTERICA | DULOXETINA | Vigente |

Se muestran 5 de 11 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-duloxetine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Duloxetine los datos contienen 11 registro(s): 10 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 4 |
| Forma farmacéutica | CAPSULA CON CUBIERTA ENTERICA | 4 |
| Forma farmacéutica | TABLETA CON CUBIERTA ENTERICA CON PELICULA | 1 |
| Forma farmacéutica | TABLETA DE LIBERACION RETARDADA | 1 |
| Titular del registro | MEGALABS COLOMBIA S.A.S. | 2 |
| Titular del registro | LABORATORIOS BUSSIÉ S.A. | 2 |
| Titular del registro | HETERO LABS LIMITED | 2 |
| Titular del registro | LABORATORIOS LEGRAND S.A. | 1 |
| Titular del registro | ALKEM LABORATORIES LTD | 1 |
| Titular del registro | MOMENTA FARMACEUTICA S.A.S. | 1 |
| Titular del registro | otros 1 valor(es) | 1 |
| Descripción ATC | DULOXETINA | 10 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 10 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-duloxetine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones y condiciones de riesgo (según el grafo de conocimiento, no el prospecto):** hipertensión, hipotensión ortostática, atrofia multisistémica, síndrome de taquicardia postural ortostática, epilepsia, trastorno bipolar y trastornos afectivos mayores, enfermedad hepática (cirrosis, hígado graso, hepatitis), enfermedad de la vesícula biliar, hiperglucemia, abuso/dependencia de sustancias, trastornos de la coagulación, glaucoma de ángulo cerrado, síndrome neuroléptico maligno, síndrome de secreción inadecuada de ADH (incluida la forma nefrogénica) y síndrome serotoninérgico.
- **Interacciones farmacológicas:** se identificaron 329 interacciones. Entre las de nivel **mayor** figuran bupropión, lorcaserina, dietilpropión, dolasetrón y dexfenfluramina. Entre las de nivel **moderado**: epinefrina, morfina, ácido acetilsalicílico, cimetidina, difenoxina, difenoxilato, dronabinol, ácido picosúlfurico y polietilenglicol con electrolitos. Entre las **menores**: famotidina, ranitidina, rabeprazol, dexlansoprazol, hidróxido de aluminio y carbonato de calcio.

Para advertencias y contraindicaciones del prospecto, consultar el prospecto oficial.

---

## Conclusión y Próximos Pasos

**Decisión: Hold** (para la predicción principal: tortícolis paroxístico benigno de la infancia)

**Justificación:**
La predicción carece de ensayos clínicos y literatura (nivel L5), no hay vínculo mecanístico plausible, y la duloxetina no está establecida en población infantil.

<!-- review:begin co-lic-20261105-duloxetine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción carece de ensayos clínicos y literatura (nivel L5), no hay vínculo mecanístico plausible, y la duloxetina no está establecida en población infantil. Además, los dos registros sanitarios colombianos están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-duloxetine-1 -->

**Para avanzar se necesita:**
- Reorientar la evaluación hacia el **TOC refractario** (nivel L2; ECA pequeño de potenciación, estudio abierto y ensayo de Fase 4), o hacia la agorafobia/trastorno de pánico como línea de investigación (L3), según prioridades.
- Un ECA de Fase 3 con muestra adecuada para respaldar cualquier nueva indicación.
- Descargar y analizar el prospecto de INVIMA para completar el cribado de seguridad (advertencias y contraindicaciones; brecha bloqueante).
- Datos detallados del mecanismo de acción (consulta a DrugBank).
- Aclarar la indicación original aprobada, ya que el registro solo indica "duloxetina".
- Verificar la situación regulatoria: el medicamento está comercializado en Colombia y cuenta con 10 registros vigentes.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, los dos registros sanitarios colombianos están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-12 | Número de registros vigentes: 2 → 10 | Ya no aparece tras una corrección del programa (2026-11-24: el número de registros sanitarios de esta frase lo actualiza ahora un programa según los datos del INVIMA (scripts/rewrite_license_counts.py), por lo que esta corrección puntual ya no se muestra; antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Duloxetine Delayed-Release (duloxetine hydrochloride) prescribing information, Golden State Medical Supply, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00628e5e-4c5b-2573-e063-6294a90a0e3b) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 10 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

