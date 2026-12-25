---
layout: default
title: Ticagrelor
parent: Solo Predicción del Modelo (L5)
nav_order: 626
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-23
description: "Ticagrelor: nueva indicación predicha, Arteriosclerosis intracraneal (nivel de evidencia L5). Indicación original: No especificada en los registros"
monitor_inn: "TICAGRELOR"
predicted_indications: ["intracranial arteriosclerosis", "Monckeberg arteriosclerosis", "priapism", "ischemic disease", "May-Thurner syndrome", "livedo reticularis", "vascular ectasia", "angiodysplasia", "venous thromboembolism"]
---

# Ticagrelor
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Ticagrelor: De Indicación No Especificada a Arteriosclerosis Intracraneal
{: .text-alpha }

## Resumen en Una Frase

Ticagrelor es un antiagregante plaquetario inhibidor del receptor P2Y12; en los registros sanitarios colombianos el texto de indicación aprobada solo repite el nombre del fármaco, sin especificar una enfermedad.
El modelo TxGNN predice que podría ser efectivo para **arteriosclerosis intracraneal**, con **2 ensayos clínicos** y **2 publicaciones** que actualmente respaldan esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en los registros (el texto registrado es solo "Ticagrelor") |
| Nueva Indicación Predicha | Arteriosclerosis intracraneal |
| Puntaje de Predicción TxGNN | 0.9997 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 12) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ticagrelor (traducción no oficial): «El ticagrelor y su metabolito principal interactúan de forma reversible con el receptor plaquetario de ADP P2Y 12 para impedir la transducción de señales y la activación plaquetaria. El ticagrelor y su metabolito activo tienen una potencia aproximadamente equivalente.» Texto original en inglés: "Ticagrelor and its major metabolite reversibly interact with the platelet P2Y 12 ADP-receptor to prevent signal transduction and platelet activation. Ticagrelor and its active metabolite are approximately equipotent." ([DailyMed: Brilinta (ticagrelor) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f7b3f443-e83d-4bf2-0e96-023448fed9a8), versión del 2026-05-07; consultado el 2026-11-19). Según la información conocida, ticagrelor es un inhibidor reversible del receptor plaquetario P2Y12, que reduce la agregación plaquetaria y la formación de trombos sobre placas ateroscleróticas.

La arteriosclerosis intracraneal sintomática provoca ictus por embolia arterio-arterial y trombosis in situ, procesos en los que participan las plaquetas. Por ello, la inhibición de P2Y12 tiene una base mecanística directa. El tratamiento habitual actual combina clopidogrel y aspirina durante 90 días, seguido de aspirina sola, pero el riesgo de ictus recurrente sigue siendo alto durante los primeros 12 meses.

Debe señalarse que la evidencia es indirecta para ticagrelor: el ensayo de Fase 3 CAPTIVA compara estrategias de anticoagulación y antiagregación, y ticagrelor no es claramente el agente experimental principal. Su papel se apoya sobre todo en datos de dosificación neurointervencionista y en datos de ictus/AIT con pérdida de función de CYP2C19 (CHANCE-2).

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT05047172](https://clinicaltrials.gov/study/NCT05047172) | Fase 3 | Activo, sin reclutar | 1683 | CAPTIVA: evalúa si rivaroxabán, ticagrelor o ambos superan a clopidogrel para reducir ictus isquémico, hemorragia intracerebral o muerte vascular al año. Sin resultados aún |
| [NCT06714526](https://clinicaltrials.gov/study/NCT06714526) | No aplica | Reclutando | 100 | Piloto de selección de inhibidor de P2Y12 guiada por genotipo frente a clopidogrel convencional en enfermedad aterosclerótica intracraneal sintomática. Poca potencia estadística |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39658130](https://pubmed.ncbi.nlm.nih.gov/39658130/) | 2025 | Cohorte | J Neurointerv Surg | Experiencia con ticagrelor 60 mg dos veces al día más aspirina 81 mg frente al régimen estándar de aspirina y clopidogrel en el implante de stents intracraneales |
| [39862061](https://pubmed.ncbi.nlm.nih.gov/39862061/) | 2025 | Revisión | Int J Stroke | Diseño y avance inicial del ensayo CAPTIVA en estenosis aterosclerótica intracraneal |

---

<!-- review:begin co-lt-20261225-ticagrelor-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ticagrelor como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01225562](https://clinicaltrials.gov/study/NCT01225562) | Prevention of Cardiovascular Events (eg, Death From Heart or Vascular Disease, Heart Attack, or Stroke) in Patients With Prior Heart Attack Using Tica… | Phase 3 | Completed | 21379 | Research Site | 2010-10 – 2014-12 |
| [NCT01991795](https://clinicaltrials.gov/study/NCT01991795) | A Study Comparing Cardiovascular Effects of Ticagrelor Versus Placebo in Patients With Type 2 Diabetes Mellitus | Phase 3 | Completed | 19271 | Research Site | 2014-02-10 – 2019-01-25 |
| [NCT02298088](https://clinicaltrials.gov/study/NCT02298088) | Ticagrelor in Patients With ST Elevation Myocardial Infarction Treated With Pharmacological Thrombolysis | Phase 3 | Completed | 3799 | Foundation Cardiomet Cequin · Centro de Diagnostico Cardiologico Ltda | 2015-08 – 2019-01 |
| [NCT02164864](https://clinicaltrials.gov/study/NCT02164864) | Evaluation of Dual Therapy With Dabigatran vs. Triple Therapy With Warfarin in Patients With AF That Undergo a PCI With Stenting (REDUAL-PCI) | Phase 3 | Completed | 2725 | Fundación Clínica Abood Shaio · Fundación Santa Fe de Bogotá · Centro Médico Imbanaco de Cali S.A. y 3 centro(s) más | 2014-07-22 – 2017-06-05 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ticagrelor-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20039341 | BRILINTA® 90 MG | TABLETA CUBIERTA CON PELICULA | TICAGRELOR | Vigente |
| 20097742 | BRILINTA® 60 MG | TABLETA CUBIERTA CON PELICULA | TICAGRELOR | Vigente |
| 20144810 | TICAGREL 60 | TABLETA RECUBIERTA | TICAGRELOR | Vigente |
| 20148906 | TICAGREL90 | TABLETA RECUBIERTA | TICAGRELOR | Vigente |
| 20163351 | TIARE® TABLETAS 90 MG | TABLETA RECUBIERTA | TICAGRELOR | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-ticagrelor-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ticagrelor los datos contienen 20 registro(s): 12 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 10 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 2 |
| Titular del registro | ALKEM LABORATORIES LTD | 2 |
| Titular del registro | MSN LABORATORIES PRIVATE LIMITED | 2 |
| Titular del registro | THE LABS S.A.S. | 2 |
| Titular del registro | ANNORA PHARMA PRIVATE LIMITED | 2 |
| Titular del registro | ASTRAZENECA COLOMBIA S.A.S. | 1 |
| Titular del registro | ASTRAZENECA COLOMBIA S.A.S | 1 |
| Titular del registro | otros 2 valor(es) | 2 |
| Descripción ATC | TICAGRELOR | 12 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 12 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ticagrelor-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento (no provienen del prospecto):** insuficiencia hepática, enfermedad hepática, enfermedad de la vesícula biliar y hemorragia intracraneal.
- **Interacciones Farmacológicas:** se identificaron 100 interacciones; entre las principales mostradas:
  - **Mayor:** claritromicina.
  - **Moderadas:** aprepitant, morfina, ácido acetilsalicílico, dexametasona, budesonida, saxagliptina, eliglustat, naldemedina, metreleptina, miconazol, nitisinona, rolapitant, simvastatina, cisaprida, clotrimazol, dexfenfluramina.
  - **Menores:** naloxegol, prucaloprida.
- **Consideraciones adicionales:** riesgo de sangrado, carga de interacciones (inhibidores e inductores de CYP3A4) y dosis de aspirina concomitante.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Aunque el puntaje de TxGNN es muy alto y existe un ensayo de Fase 3 en curso en la misma enfermedad, ticagrelor no es claramente el agente experimental, no hay resultados disponibles, y no se dispone de la información de advertencias y contraindicaciones del prospecto aprobado, lo que impide avanzar al tamizaje de seguridad. La clasificación L2 es la asignada en los datos compilados; los resultados de CAPTIVA aún no se han publicado.

<!-- review:begin co-lic-20261105-ticagrelor-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, no existe actualmente un registro sanitario vigente en Colombia. La clasificación L2 es la asignada en los datos compilados; los resultados de CAPTIVA aún no se han publicado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ticagrelor-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones), dato bloqueante pendiente.
- Obtener datos del mecanismo de acción desde DrugBank.
- Esperar los resultados de CAPTIVA (finalización estimada en enero de 2027) y del piloto guiado por genotipo.
- Definir un plan de gestión del riesgo hemorrágico, dada la contraindicación por hemorragia intracraneal señalada en el grafo de conocimiento, y un plan de manejo de interacciones (CYP3A4).

<!-- review:begin co-lic-20261105-ticagrelor-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Confirmar la situación regulatoria: los tres registros están cancelados. / Definir un plan de gestión del riesgo hemorrágico, dada la contraindicación por hemorragia intracraneal señalada en el grafo de conocimiento, y un plan de manejo de interacciones (CYP3A4)." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ticagrelor-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, no existe actualmente un registro sanitario vigente en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Confirmar la situación regulatoria: los tres registros están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Brilinta (ticagrelor) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f7b3f443-e83d-4bf2-0e96-023448fed9a8) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 12 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

