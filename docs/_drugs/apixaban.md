---
layout: default
title: Apixaban
parent: Solo Predicción del Modelo (L5)
nav_order: 60
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "APIXABAN"
predicted_indications: ["migraine disorder"]
description: "Apixaban: nueva indicación predicha, Trastorno de migraña (migraine disorder) (nivel de evidencia L5). Indicación original: INHIBIDORES DIRECTOS DEL FACTOR XA"
---

# Apixaban
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Apixaban: Trastorno de migraña (migraine disorder)
{: .text-alpha }

## Resumen en Una Frase

Apixabán es un anticoagulante oral que inhibe directamente el factor Xa de la coagulación.
El modelo TxGNN predice que podría ser útil para el **trastorno de migraña (migraine disorder)**, pero la evidencia actual es de nivel **L5**: no hay ensayos clínicos ni publicaciones que respalden su eficacia en migraña, y los casos descritos muestran empeoramiento o ausencia de mejoría con apixabán.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | INHIBIDORES DIRECTOS DEL FACTOR XA |
| Nueva Indicación Predicha | Trastorno de migraña (migraine disorder) |
| Puntaje de Predicción TxGNN | 0.9902 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 18) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Apixaban (traducción no oficial): «El apixabán es un inhibidor selectivo del FXa. No requiere antitrombina III para ejercer su actividad antitrombótica. El apixabán inhibe el FXa libre y el unido al coágulo, así como la actividad de la protrombinasa. El apixabán no tiene ningún efecto directo sobre la agregación plaquetaria, pero inhibe indirectamente la agregación plaquetaria inducida por la trombina.» Texto original en inglés: "Apixaban is a selective inhibitor of FXa. It does not require antithrombin III for antithrombotic activity. Apixaban inhibits free and clot-bound FXa, and prothrombinase activity. Apixaban has no direct effect on platelet aggregation, but indirectly inhibits platelet aggregation induced by thrombin." ([DailyMed: Eliquis (apixaban) prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41a133ef-e461-48ad-8221-b735bdd0ec25), versión del 2026-09-24; consultado el 2026-11-19). Por su clase, apixabán bloquea el factor Xa y reduce la formación de trombina y de coágulos.

La hipótesis que podría vincularlo con la migraña es que, en la migraña con aura, sobre todo en personas con foramen oval permeable o anticuerpos antifosfolípidos, microtrombos o embolias paradójicas contribuirían a las crisis. En teoría, anticoagular podría reducir los episodios.

Sin embargo, este vínculo es débil e indirecto. Los casos publicados son contradictorios y apuntan en sentido negativo: una migraña con aura empeoró tras iniciar apixabán, y otra no se resolvió con apixabán pero sí con warfarina. El puntaje alto del modelo es una predicción computacional, no una prueba de eficacia clínica.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00562289](https://clinicaltrials.gov/study/NCT00562289) | Fase 3 | Completado | 664 | Cierre del foramen oval permeable o anticoagulantes frente a antiagregantes para prevenir la recurrencia de ictus. No evalúa migraña como objetivo ni prueba apixabán específicamente. |

Este ensayo no estudia directamente la migraña, por lo que no aporta evidencia de eficacia de apixabán para esta indicación.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [37582651](https://pubmed.ncbi.nlm.nih.gov/37582651/) | 2023 | Reporte de caso con revisión | The Neurologist | Migraña con aura que empeoró tras iniciar apixabán; la literatura sobre anticoagulantes orales directos en migraña es escasa y controvertida. |
| [28960288](https://pubmed.ncbi.nlm.nih.gov/28960288/) | 2017 | Reporte de caso | Headache | Mujer de 55 años con remisión de la migraña con aura durante 12 años con warfarina; los síntomas reaparecieron con apixabán y cedieron al reanudar warfarina. |
| [33402037](https://pubmed.ncbi.nlm.nih.gov/33402037/) | 2021 | Estudio retrospectivo (75 pacientes) | Lupus | Respuesta a terapia antitrombótica en migraña refractaria con anticuerpos antifosfolípidos; no es específico de apixabán. |

<!-- review:begin co-lt-20261225-apixaban-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Apixaban como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02415400](https://clinicaltrials.gov/study/NCT02415400) | A Study of Apixaban in Patients With Atrial Fibrillation, Not Caused by a Heart Valve Problem, Who Are at Risk for Thrombosis (Blood Clots) Due to Hav… | Phase 4 | Completed | 4614 | Local Institution | 2015-06-04 – 2018-11-10 |
| [NCT04512079](https://clinicaltrials.gov/study/NCT04512079) | FREEDOM COVID-19 Anticoagulation Strategy | Phase 4 | Completed | 3460 | Clínica de la Costa · Clínica Shaio · Fundación Cardioinfantil y 3 centro(s) más | 2020-09-08 – 2022-12-30 |
| [NCT00412984](https://clinicaltrials.gov/study/NCT00412984) | Apixaban for the Prevention of Stroke in Subjects With Atrial Fibrillation | Phase 3 | Completed | 20976 | Local Institution | 2006-12-31 – 2011-05-25 |
| [NCT00831441](https://clinicaltrials.gov/study/NCT00831441) | Phase III Acute Coronary Syndrome | Phase 3 | Terminated | 7484 | Local Institution | 2009-03 – 2011-03 |
| [NCT00457002](https://clinicaltrials.gov/study/NCT00457002) | Study of Apixaban for the Prevention of Thrombosis-related Events in Patients With Acute Medical Illness | Phase 3 | Completed | 6758 | Local Institution | 2007-06 – 2011-05 |
| [NCT00496769](https://clinicaltrials.gov/study/NCT00496769) | A Phase III Study of Apixaban in Patients With Atrial Fibrillation | Phase 3 | Completed | 6421 | Local Institution | 2007-08-31 – 2017-05-25 |
| [NCT00452530](https://clinicaltrials.gov/study/NCT00452530) | Study of an Investigational Drug for the Prevention of Thrombosis-related Events Following Knee Replacement Surgery | Phase 3 | Completed | 3221 | Local Institution | 2007-06 – 2009-01 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 7 registros; la tabla muestra 7, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-apixaban-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20040898 | ELIQUIS® 2.5MGTABLETAS RECUBIERTAS | TABLETA RECUBIERTA | INHIBIDORES DIRECTOS DEL FACTOR XA | Vigente |
| 20056956 | ELIQUIS® 5 MG | TABLETA RECUBIERTA | INHIBIDORES DIRECTOS DEL FACTOR XA | Vigente |
| 20128791 | KEIXA 5MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | INHIBIDORES DIRECTOS DEL FACTOR XA | Vigente |
| 20139305 | KEIXA 2.5 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | INHIBIDORES DIRECTOS DEL FACTOR XA | Vigente |
| 20155907 | XALUTEM ® 5 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | INHIBIDORES DIRECTOS DEL FACTOR XA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-apixaban-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La lista de registros puede estar incompleta." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra y que los datos de este informe solo incluyen parte de los registros. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-apixaban-1 -->

<!-- review:begin co-lf-20261225-apixaban-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Apixaban los datos contienen 20 registro(s): 18 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 18 |
| Titular del registro | PFIZER S.A.S. | 2 |
| Titular del registro | XINETIX PHARMA S.A.S. | 2 |
| Titular del registro | MEGALABS COLOMBIA S.A.S | 2 |
| Titular del registro | GENFAR S.A | 2 |
| Titular del registro | DR. REDDY´S LABORATORIES LIMITED | 2 |
| Titular del registro | SRS LIFE SCIENCES COLOMBIA S.A.S. | 2 |
| Titular del registro | otros 6 valor(es) | 6 |
| Descripción ATC | INHIBIDORES DIRECTOS DEL FACTOR XA | 18 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 18 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-apixaban-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones en total. Entre las de nivel mayor figuran ácido acetilsalicílico, cobicistat, deferasirox, ibritumomab tiuxetán y tositumomab. Entre las de nivel moderado figuran aprepitant, claritromicina, clotrimazol, dexametasona, miconazol, rolapitant y sugammadex.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Ningún estudio respalda el uso de apixabán en migraña (nivel de evidencia L5): los reportes de caso describen empeoramiento o falta de resolución con apixabán, y el ensayo de Fase 3 identificado no evalúa migraña. El puntaje del modelo no compensa esta ausencia de evidencia.

**Para avanzar se necesita:**
- Estudios clínicos que evalúen directamente apixabán en migraña, idealmente en subgrupos con migraña con aura, foramen oval permeable o anticuerpos antifosfolípidos
- Datos del mecanismo de acción para analizar el vínculo mecanístico
- Revisión del prospecto con advertencias y contraindicaciones
- Evaluación del riesgo de sangrado frente a un beneficio no demostrado

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Eliquis (apixaban) prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41a133ef-e461-48ad-8221-b735bdd0ec25) |
| 2026-11-24 | Eliminado: "La lista de registros puede estar incompleta." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Ya no aparece tras regenerar el informe (2026-12-22: Informe regenerado el 2026-12-22; la frase original ya no figura en la página.; antes: Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente) | [DailyMed: Eliquis (apixaban) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7be1f4c1-bb2f-4ded-ae9a-515d2a22f93e) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Ya no aparece tras regenerar el informe (2026-12-22: Informe regenerado el 2026-12-22; la frase original ya no figura en la página.; antes: Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente) | [DailyMed: Eliquis (apixaban) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7be1f4c1-bb2f-4ded-ae9a-515d2a22f93e) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 18 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 7 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

