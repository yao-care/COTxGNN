---
layout: default
title: Vortioxetine
parent: Solo Predicción del Modelo (L5)
nav_order: 665
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-25
monitor_inn: "vortioxetine"
predicted_indications: ["neurotic disorder", "benign paroxysmal torticollis of infancy"]
description: "Vortioxetine: nueva indicación predicha, Trastorno neurótico (neurotic disorder) (nivel de evidencia L5). Indicación original: VORTIOXETINA"
---

# Vortioxetine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Vortioxetine: Trastorno neurótico (neurotic disorder)
{: .text-alpha }

## Resumen en Una Frase

Vortioxetina es un antidepresivo multimodal, registrado en Colombia bajo la denominación "VORTIOXETINA" y utilizado en el trastorno depresivo mayor.
El modelo TxGNN predice que podría ser efectivo para **trastorno neurótico** (primera predicción, puntaje 0.9924), pero la evidencia directa es mínima: **0 ensayos clínicos** y **1 publicación** vinculados a esa predicción.
Las predicciones siguientes (neurosis depresiva, melancolía, distimia) son en realidad reetiquetados o subpoblaciones de la depresión ya aprobada, no reposicionamientos genuinos.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | VORTIOXETINA |
| Nueva Indicación Predicha | Trastorno neurótico (neurotic disorder) |
| Puntaje de Predicción TxGNN | 0.9924 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 12 de 12) |
| Número de Registros Sanitarios | 12 (vigentes: 12) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Vortioxetine (traducción no oficial): «El mecanismo del efecto antidepresivo de la vortioxetina no se comprende completamente, pero se cree que está relacionado con su potenciación de la actividad serotoninérgica en el SNC mediante la inhibición de la recaptación de serotonina (5-HT). También tiene otras actividades, entre ellas el antagonismo del receptor 5-HT3 y el agonismo del receptor 5-HT1A.» Texto original en inglés: "The mechanism of the antidepressant effect of vortioxetine is not fully understood, but is thought to be related to its enhancement of serotonergic activity in the CNS through inhibition of the reuptake of serotonin (5-HT). It also has several other activities including 5-HT3 receptor antagonism and 5-HT1A receptor agonism." ([DailyMed: Trintellix (vortioxetine) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bd0107e5-1cb9-4b40-a6af-fa65fcbe6b4e), versión del 2026-04-23; consultado el 2026-11-19). Según la literatura revisada, vortioxetina es un antidepresivo con actividad multimodal: inhibe el transportador de serotonina (SERT) y modula los receptores 5-HT1A (agonista), 5-HT1B (agonista parcial), 5-HT1D, 5-HT3 y 5-HT7 (antagonistas). Esto aumenta la neurotransmisión serotoninérgica, noradrenérgica, dopaminérgica, colinérgica, histaminérgica y glutamatérgica.

"Trastorno neurótico" es una categoría diagnóstica antigua y amplia que se solapa con los trastornos depresivos y de ansiedad. El puntaje alto del modelo probablemente refleja ese solapamiento con la indicación aprobada (depresión mayor), y no existe evidencia mecanística directa para esta etiqueta específica.

Lo mismo ocurre con las otras predicciones de la lista:
- Es un reetiquetado de una indicación existente.
- Los ensayos disponibles se realizaron en poblaciones con depresión mayor general, no en cohortes melancólicas.
- **Tortícolis paroxístico benigno de la infancia** (0.9907): sin vínculo mecanístico identificable; la puntuación proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica; además, el uso de antidepresivos en lactantes plantearía serias preocupaciones de seguridad.

---

## Evidencia de Ensayos Clínicos

Para la predicción principal (trastorno neurótico) actualmente no hay ensayos clínicos relacionados registrados.

A modo de referencia, se muestran los ensayos vinculados a la predicción de **melancolía**, todos realizados en depresión mayor (no específicos del subtipo melancólico):

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT01163266](https://clinicaltrials.gov/study/NCT01163266) | Fase 3 | Completado | 462 | Placebo-controlado, doble ciego; dosis fijas de 10 y 20 mg en depresión mayor aguda |
| [NCT01153009](https://clinicaltrials.gov/study/NCT01153009) | Fase 3 | Completado | 614 | Placebo-controlado con duloxetina como referencia; dosis de 15 y 20 mg |
| [NCT00735709](https://clinicaltrials.gov/study/NCT00735709) | Fase 3 | Completado | 560 | Placebo-controlado; 3 dosis fijas en depresión mayor aguda |
| [NCT01255787](https://clinicaltrials.gov/study/NCT01255787) | Fase 2/3 | Completado | 600 | Estudio de rango de dosis, placebo-controlado |
| [NCT01152996](https://clinicaltrials.gov/study/NCT01152996) | Fase 3 | Completado | 1075 | Extensión abierta a largo plazo; seguridad y tolerabilidad (15 y 20 mg) |
| [NCT00707980](https://clinicaltrials.gov/study/NCT00707980) | Fase 3 | Completado | 836 | Extensión abierta a largo plazo; seguridad y tolerabilidad (también vinculado a distimia) |

---

## Evidencia de Literatura

**Trastorno neurótico** (1 publicación):

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31006795](https://pubmed.ncbi.nlm.nih.gov/31006795/) | 2019 | Revisión / reporte de caso | Zhurnal nevrologii i psikhiatrii | Caso de depresión neurótica; ventajas de combinar antidepresivos con psicoterapia cognitivo-conductual (no es específico de vortioxetina) |

**Neurosis depresiva y melancolía** (literatura sobre depresión mayor, selección):

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [29477251](https://pubmed.ncbi.nlm.nih.gov/29477251/) | 2018 | Metaanálisis en red | Lancet | Eficacia y aceptabilidad comparativas de 21 antidepresivos en depresión mayor aguda |
| [38957929](https://pubmed.ncbi.nlm.nih.gov/38957929/) | 2024 | Metaanálisis dosis-respuesta de ECA | Psychiatry Clin Neurosci | Relación dosis-respuesta de vortioxetina en depresión del adulto |
| [36253442](https://pubmed.ncbi.nlm.nih.gov/36253442/) | 2023 | Metaanálisis en red | Mol Psychiatry | Antidepresivos en la fase de mantenimiento de la depresión mayor |
| [25016186](https://pubmed.ncbi.nlm.nih.gov/25016186/) | 2015 | Revisión | Pharmacol Ther | Datos preclínicos y clínicos de vortioxetina; perfil multimodal |
| [29189941](https://pubmed.ncbi.nlm.nih.gov/29189941/) | 2018 | Revisión | Clin Pharmacokinet | Farmacocinética lineal, vida media ~66 h, biodisponibilidad 75% e interacciones |
| [37424409](https://pubmed.ncbi.nlm.nih.gov/37424409/) | 2023 | Revisión | Clin Psychopharmacol Neurosci | Anhedonia como síntoma central de la depresión y factor de riesgo suicida |
| [34029378](https://pubmed.ncbi.nlm.nih.gov/34029378/) | 2021 | Metaanálisis en red | Cochrane | Antidepresivos de nueva generación en niños y adolescentes |
| [37032427](https://pubmed.ncbi.nlm.nih.gov/37032427/) | 2023 | Guía farmacogenética | Clin Pharmacol Ther | Guía CPIC sobre genotipos (CYP2D6, CYP2C19, etc.) y antidepresivos |

Estas publicaciones respaldan la eficacia de vortioxetina en depresión mayor, no en las etiquetas predichas.

<!-- review:begin co-lic-20261105-vortioxetine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El único registro (titular: MEGALABS COLOMBIA S.A.S) está cancelado; actualmente no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-vortioxetine-1 -->

---

<!-- review:begin co-lt-20261225-vortioxetine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Vortioxetine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02709746](https://clinicaltrials.gov/study/NCT02709746) | Active Reference (Fluoxetine) Fixed-dose Study of Vortioxetine in Paediatric Patients Aged 12 to 17 Years With Major Depressive Disorder (MDD) | Phase 3 | Completed | 784 | CO1003 · CO1001 · CO1004 y 1 centro(s) más | 2016-05 – 2019-07-30 |
| [NCT02709655](https://clinicaltrials.gov/study/NCT02709655) | Active Reference (Fluoxetine) Fixed-dose Study of Vortioxetine in Paediatric Participants Aged 7 to 11 Years With Major Depressive Disorder (MDD) | Phase 3 | Completed | 683 | E.S.E. Hospital Mental de Antioquia HOMO · Centro de Investigaciones y Proyectos en Neurociencias CIPNA LTDA IPS. · Centro de investigaciones del Sistema Nervioso SAS Grupo CISNE SAS y 1 centro(s) más | 2016-05-18 – 2022-01-21 |
| [NCT02871297](https://clinicaltrials.gov/study/NCT02871297) | Long-term, Open-label, Flexible-dose, Extension Study of Vortioxetine in Child and Adolescent Participants With Major Depressive Disorder (MDD) From 7… | Phase 3 | Terminated | 662 | E.S.E. Hospital Mental de Antioquia HOMO · Centro de Investigaciones y Proyectos en Neurociencias CIPNA LTDA IPS. · Centro de investigaciones del Sistema Nervioso SAS Grupo CISNE SAS y 1 centro(s) más | 2016-08-17 – 2022-04-19 |
| [NCT00788034](https://clinicaltrials.gov/study/NCT00788034) | Relapse-prevention Study With Lu AA21004 (Vortioxetine) in Patients With Generalized Anxiety Disorder | Phase 3 | Completed | 459 | CO003 · CO001 · CO005 y 4 centro(s) más | 2008-10 – 2010-07 |
| [NCT05014919](https://clinicaltrials.gov/study/NCT05014919) | Vortioxetine to Prevent Return of Symptoms in Children With Depression | Phase 3 | Terminated | 35 | Centro de Investigaciones y Proyectos en Neurociencias CIPNA LTDA IPS. · Centro de investigaciones del Sistema Nervioso SAS Grupo CISNE SAS · Psynapsis Salud Mental S.A. | 2021-08-10 – 2022-04-28 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 5 registros; la tabla muestra 5, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-vortioxetine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20080353 | BRINTELLIX® 20 MG | TABLETA RECUBIERTA | VORTIOXETINA | Vigente |
| 20088450 | BRINTELLIX® 10 MG | TABLETA RECUBIERTA | VORTIOXETINA | Vigente |
| 20215223 | ACSODIX® 5 TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | VORTIOXETINA | Vigente |
| 20215225 | ACSODIX® 10MG COMPRIMIDOS RECUBIERTOS (TABLETAS RECUBIERTAS) | TABLETA RECUBIERTA | VORTIOXETINA | Vigente |
| 20215227 | ACSODIX® 20 TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | VORTIOXETINA | Vigente |

Se muestran 5 de 12 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-vortioxetine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Vortioxetine los datos contienen 12 registro(s): 12 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 12 |
| Titular del registro | MEGALABS COLOMBIA S.A.S | 3 |
| Titular del registro | MSN LABORATORIES PRIVATE LIMITED | 3 |
| Titular del registro | EXELTIS S. A.S. | 3 |
| Titular del registro | LUNDBECK COLOMBIA SAS | 1 |
| Titular del registro | LUNDBECK COLOMBIA S.A.S. | 1 |
| Titular del registro | ALTADIS FARMACEUTICA S.A.S. | 1 |
| Descripción ATC | VORTIOXETINA | 12 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 12 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-vortioxetine-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 151 interacciones en total. Las de nivel **Mayor** incluyen:
  - Bupropión
  - Lorcaserina
  - Dietilpropión
  - Fentermina
  - Dolasetrón
  - Palonosetrón

  Entre las de nivel **Moderado** figuran morfina, ácido acetilsalicílico, dexametasona, clorpropamida, glimepirida, eliglustat, picosulfato, polietilenglicol con electrolitos, sulfato de sodio e insulinas (aspart, degludec, detemir, glargina, glulisina).
- **Perfil de efectos adversos (literatura)**: la literatura revisada describe efectos adversos gastrointestinales, hiperhidrosis y disfunción sexual como efectos frecuentes de los antidepresivos de segunda generación.
- **Poblaciones especiales**: el uso en lactantes (relevante para la predicción de tortícolis paroxística) plantearía serias preocupaciones de seguridad.

Consultar el prospecto para advertencias y contraindicaciones, que no están disponibles en los datos compilados.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción principal (trastorno neurótico) tiene nivel de evidencia L5: solo una publicación indirecta, sin ensayos clínicos, y se trata de una categoría diagnóstica obsoleta que se solapa con la depresión ya aprobada. Las predicciones con mayor respaldo (neurosis depresiva y melancolía, nivel L1 por la evidencia en depresión mayor) corresponden a reetiquetados o subpoblaciones de la indicación existente, no a un reposicionamiento genuino.

<!-- review:begin co-lic-20261105-vortioxetine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Las predicciones con mayor respaldo (neurosis depresiva y melancolía, nivel L1 por la evidencia en depresión mayor) corresponden a reetiquetados o subpoblaciones de la indicación existente, no a un reposicionamiento genuino. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-vortioxetine-2 -->

**Para avanzar se necesita:**
- Aclarar si se busca realmente reposicionamiento o solo mapear etiquetas históricas a la indicación vigente (depresión mayor y distimia).
- Estudios específicos de subtipo (melancolía) o de distimia con vortioxetina, ya que los ensayos actuales son en depresión mayor general.
- Datos del mecanismo de acción verificados en DrugBank.
- Descargar y analizar el prospecto en INVIMA para obtener advertencias y contraindicaciones.
- Evaluar la vía regulatoria en Colombia para la nueva indicación.
- Descartar la predicción de tortícolis paroxística benigna de la infancia por falta de plausibilidad y por riesgo de seguridad.

<!-- review:begin co-lic-20261125-vortioxetine-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "Aclarar el motivo de la cancelación del registro 20215225 y evaluar si existe otro registro vigente o una vía de nuevo registro." Corregido según los datos del INVIMA: el registro 20215225 (ACSODIX® 10 MG) figura como vigente y vortioxetina tiene otros registros vigentes; se quitó la premisa de una cancelación. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125-vortioxetine-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "El único registro (titular: MEGALABS COLOMBIA S.A.S) está cancelado; actualmente no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Trintellix (vortioxetine) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bd0107e5-1cb9-4b40-a6af-fa65fcbe6b4e) |
| 2026-11-25 | «Aclarar el motivo de la cancelación del registro 20215225 y evaluar si…» → «Evaluar la vía regulatoria en Colombia para la nueva indicación» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 12 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 5 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

