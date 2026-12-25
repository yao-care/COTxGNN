---
layout: default
title: Insulin Degludec
parent: Solo Predicción del Modelo (L5)
nav_order: 345
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-25
description: "Insulin Degludec: nueva indicación predicha, Ooforitis autoinmune (nivel de evidencia L5). Indicación original: Insulina degludec"
monitor_inn: "insulin degludec"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome"]
---

# Insulin Degludec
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

## Insulina Degludec: De Insulina Degludec (diabetes) a Ooforitis autoinmune
{: .text-alpha }

## Resumen en Una Frase

La insulina degludec es una insulina basal análoga de acción ultra larga, registrada en Colombia bajo el nombre TRESIBA® 100 U/ML, cuyo registro sanitario consta únicamente como insulina degludec.
El modelo TxGNN predice que podría ser efectiva para **diabetes mellitus tipo 1**, con **41 ensayos clínicos** y **20 publicaciones** que respaldan esta dirección.
Cabe señalar que esta indicación corresponde esencialmente a un uso ya establecido del fármaco, no a un reposicionamiento en sentido estricto.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Insulina degludec (el registro no detalla el texto de la indicación) |
| Nueva Indicación Predicha | Diabetes mellitus tipo 1 |
| Puntaje de Predicción TxGNN | 0.9923 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Insulin Degludec (traducción no oficial): «La actividad principal de la insulina, incluida TRESIBA, es la regulación del metabolismo de la glucosa. La insulina y sus análogos reducen la glucemia al estimular la captación periférica de glucosa, especialmente por el músculo esquelético y el tejido adiposo, y al inhibir la producción hepática de glucosa.» Texto original en inglés: "The primary activity of insulin, including TRESIBA, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17), versión del 2024-02-22; consultado el 2026-11-19). Según la información conocida, la insulina degludec es un análogo de insulina basal de acción ultra larga que se une al receptor de insulina y reemplaza la insulina endógena deficiente, con una duración de acción superior a 42 horas y menor variabilidad día a día que la insulina glargina.

En la diabetes tipo 1 existe una deficiencia absoluta de insulina, por lo que el reemplazo con insulina basal es la base del tratamiento. El mecanismo es el mismo que el de su uso aprobado (control glucémico en diabetes), por lo que la predicción del modelo es coherente y no constituye un reposicionamiento propiamente dicho.

Esto concuerda con el alto puntaje de TxGNN (0.9923) y con la abundante evidencia clínica disponible. Es importante tener en cuenta que el producto figura en los datos del INVIMA en Colombia (estado actual en el Resumen rápido y en la tabla de Información de Mercado en Colombia), de modo que esta evaluación se limita a la evidencia y no aborda la disponibilidad del producto.

<!-- review:begin co-lic-20261201s-insulin_degludec-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Es importante tener en cuenta que el producto está comercializado en Colombia, con 1 licencia válida de 1, de modo que esta evaluación se limita a la evidencia y no aborda la disponibilidad del producto." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-insulin_degludec-1 -->

---

## Evidencia de Ensayos Clínicos

Se muestran los ensayos más relevantes, priorizando fase 3 completados y aquellos con degludec como intervención directa.

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT02034513](https://clinicaltrials.gov/study/NCT02034513) | Fase 3 | Completado | 501 | SWITCH 1: degludec vs. glargina, ambas con aspart, en DM1; ensayo cruzado doble ciego de seguridad y eficacia |
| [NCT05463744](https://clinicaltrials.gov/study/NCT05463744) | Fase 3 | Completado | 692 | Insulina semanal efsitora alfa vs. degludec en DM1 con múltiples inyecciones diarias |
| [NCT02500706](https://clinicaltrials.gov/study/NCT02500706) | Fase 3 | Completado | 1108 | Insulina aspart de acción rápida vs. NovoRapid®, ambas con degludec, en adultos con DM1 |
| [NCT02670915](https://clinicaltrials.gov/study/NCT02670915) | Fase 3 | Completado | 834 | Insulina aspart de acción rápida vs. NovoRapid®, ambas con degludec, en niños y adolescentes con DM1 |
| [NCT03740919](https://clinicaltrials.gov/study/NCT03740919) | Fase 3 | Completado | 751 | LY900014 vs. Humalog en niños y adolescentes con DM1; degludec probablemente como basal de fondo |
| [NCT03952130](https://clinicaltrials.gov/study/NCT03952130) | Fase 3 | Completado | 354 | LY900014 vs. lispro, en combinación con glargina o degludec, en adultos con DM1 |
| [NCT00978627](https://clinicaltrials.gov/study/NCT00978627) | Fase 3 | Completado | 548 | Degludec/aspart (IDegAsp) más aspart vs. detemir más aspart en DM1 (BOOST™: T1) |
| [NCT01835431](https://clinicaltrials.gov/study/NCT01835431) | Fase 3 | Completado | 362 | IDegAsp una vez al día vs. detemir en niños y adolescentes con DM1 |
| [NCT01569841](https://clinicaltrials.gov/study/NCT01569841) | Fase 3 | Completado | 24 | Degludec vs. glargina en control glucémico mediante monitoreo continuo de glucosa en DM1 |
| [NCT04075513](https://clinicaltrials.gov/study/NCT04075513) | Fase 4 | Completado | 343 | Glargina 300 U/ml vs. degludec 100 U/ml (TRESIBA®) en rango glucémico y variabilidad con monitoreo continuo |

Además, existen numerosos estudios de fase 1 (farmacodinamia y farmacocinética), estudios de fase 4 y estudios observacionales (por ejemplo, NCT02392117 con 1262 participantes en práctica real) que complementan el perfil del fármaco.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39270686](https://pubmed.ncbi.nlm.nih.gov/39270686/) | 2024 | ECA | Lancet | QWINT-5: ensayo de fase 3 de no inferioridad de efsitora semanal frente a degludec diaria en adultos con DM1 |
| [37863084](https://pubmed.ncbi.nlm.nih.gov/37863084/) | 2023 | ECA | Lancet | ONWARDS 6: icodec semanal vs. degludec diaria en régimen basal-bolo en DM1 |
| [36623517](https://pubmed.ncbi.nlm.nih.gov/36623517/) | 2023 | ECA | Lancet Diabetes Endocrinol | EXPECT: degludec vs. detemir, ambas con aspart, en embarazadas con DM1 |
| [40903851](https://pubmed.ncbi.nlm.nih.gov/40903851/) | 2025 | ECA | Diabetes Obes Metab | Degludec temprana con infusión intravenosa de insulina en cetoacidosis diabética |
| [36763996](https://pubmed.ncbi.nlm.nih.gov/36763996/) | 2022 | Metaanálisis | Clin Ther | Eficacia y tolerabilidad de degludec frente a otros análogos basales de acción prolongada en DM1 y DM2 |
| [40627908](https://pubmed.ncbi.nlm.nih.gov/40627908/) | 2025 | Revisión sistemática y metaanálisis | J Diabetes Complications | Comparación de eficacia y seguridad entre efsitora y degludec |
| [33662147](https://pubmed.ncbi.nlm.nih.gov/33662147/) | 2021 | Revisión sistemática (Cochrane) | Cochrane Database Syst Rev | Insulinas análogas de acción (ultra)larga en DM1 |
| [29477399](https://pubmed.ncbi.nlm.nih.gov/29477399/) | 2018 | Revisión sistemática y metaanálisis en red | Value Health | Eficacia y seguridad relativas de regímenes de insulina basal en adultos con DM1 |
| [35147781](https://pubmed.ncbi.nlm.nih.gov/35147781/) | 2022 | Estudio observacional | Acta Diabetol | Resultados del embarazo en mujeres con DM1 que usan degludec en condiciones reales |
| [40742780](https://pubmed.ncbi.nlm.nih.gov/40742780/) | 2025 | Análisis post hoc | Diabetes Technol Ther | Métricas de monitoreo continuo de glucosa en ONWARDS 6 (icodec vs. degludec) |

---

<!-- review:begin co-lt-20261225-insulin_degludec-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Insulin Degludec como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT05767255](https://clinicaltrials.gov/study/NCT05767255) | Risk of Hypoglycemia in the Transition From Inpatient to Outpatient Setting. Comparative Study of Basal-bolus Insulin Versus Basal Insulin Plus GLP-1… | Phase 3 | Unknown | 66 | Hospital Universitario San Ignacio | 2022-12-01 – 2023-08-30 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-insulin_degludec-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20059262 | TRESIBA® 100 U/ML | SOLUCION INYECTABLE | INSULINA DEGLUDEC | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-insulin_degludec-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Insulin Degludec los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | NOVO NORDISK A/S | 1 |
| Descripción ATC | INSULINA DEGLUDEC | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-insulin_degludec-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas:** se identificaron 351 interacciones registradas. Entre las clasificadas como moderadas se encuentran:
  - Agonistas adrenérgicos y simpaticomiméticos: fenilefrina, epinefrina, pseudoefedrina, salbutamol, formoterol.
  - Betabloqueadores: acebutolol.
  - Otros antidiabéticos: metformina, pioglitazona, alogliptina, albiglutida.
  - Hormonas: estradiol, levonorgestrel, noretisterona, hidrocortisona.
  - Otros: doxiciclina, hidroclorotiazida, alpelisib, etanol.
  
  Las interacciones menores incluyen corticoides tópicos (hidrocortisona tópica, aclometasona tópica). En general, estas combinaciones pueden modificar el efecto hipoglucemiante, por lo que requieren vigilancia de la glucemia.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existen múltiples ensayos de fase 3 completados y metaanálisis que respaldan el uso de la insulina degludec en diabetes tipo 1, por lo que la evidencia es sólida (L1). Sin embargo, se trata de un uso ya establecido, no de un reposicionamiento.

<!-- review:begin co-lic-20261105-insulin_degludec-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Sin embargo, se trata de un uso ya establecido, no de un reposicionamiento, y el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-insulin_degludec-1 -->

**Para avanzar se necesita:**
- Verificar la situación regulatoria.
- Obtener el prospecto del INVIMA para completar el análisis de advertencias y contraindicaciones.
- Completar los datos del mecanismo de acción desde DrugBank.
- Plan de monitoreo de hipoglucemia y de interacciones, en especial con otros antidiabéticos, betabloqueadores y simpaticomiméticos.

<!-- review:begin co-lic-20261125b-insulin_degludec-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: ": confirmar si existe o se puede solicitar un registro sanitario vigente en Colombia" Corregido según los datos del INVIMA: el medicamento cuenta con registros sanitarios vigentes; se quitó la premisa de que no hay registros vigentes o de que habría que reactivar o volver a solicitar el registro. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125b-insulin_degludec-1 -->

**Otras indicaciones predichas (rangos 2 a 6):** autoinmune ooforitis, opsismodisplasia, síndrome de disfunción sensible a tiamina, síndrome de persona rígida clásico y síndrome de extremidad rígida focal. Ninguna cuenta con ensayos clínicos ni literatura en los datos compilados (nivel L5), y los vínculos mecanísticos son especulativos o se basan en comorbilidad. La recomendación para todas ellas es **Hold**.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17) |
| 2026-11-25 | Eliminado: «confirmar si existe o se puede solicitar un registro sanitario…» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | „comercializado, 1 licencia válida de 1“ → figura en los datos del INVIMA (ver Resumen rápido y tabla) | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

