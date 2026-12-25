---
layout: default
title: Insulin Glargine
parent: Solo Predicción del Modelo (L5)
nav_order: 346
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Insulin Glargine: nueva indicación predicha, Ooforitis autoinmune (nivel de evidencia L5). Indicación original: Insulina glargina"
monitor_inn: "Insulin glargine"
predicted_indications: ["autoimmune oophoritis", "thiamine-responsive dysfunction syndrome", "focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "pancreatic agenesis", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy"]
---

# Insulin Glargine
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

## Insulina glargina: De Diabetes Mellitus (Insulina Glargina) a Ooforitis Autoinmune
{: .text-alpha }

## Resumen en Una Frase

La insulina glargina es una insulina basal de acción prolongada, registrada en Colombia para el control de la glucemia (según el registro, como insulina glargina sola o combinada con lixisenatida).
El modelo TxGNN predice que podría ser efectiva para **ooforitis autoinmune**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Insulina glargina (el registro sanitario no detalla una enfermedad específica) |
| Nueva Indicación Predicha | Ooforitis autoinmune |
| Puntaje de Predicción TxGNN | 0.9988 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 6) |
| Número de Registros Sanitarios | 6 (vigentes: 5) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Insulin Glargine (traducción no oficial): «La actividad principal de la insulina, incluidos los productos de insulina glargina, es la regulación del metabolismo de la glucosa. La insulina y sus análogos disminuyen la glucemia al estimular la captación periférica de glucosa, especialmente por el músculo esquelético y el tejido adiposo, y al inhibir la producción hepática de glucosa.» Texto original en inglés: "The primary activity of insulin, including insulin glargine products, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Langlara (insulin glargine-aldy) prescribing information, Lanexa Biologics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5328761e-59d3-ca7a-e063-6394a90ae810), versión del 2026-10-15; consultado el 2026-11-19). Según la información conocida, la insulina glargina actúa sobre el receptor de insulina para regular el metabolismo de la glucosa.

Para la ooforitis autoinmune **no se identifica un vínculo mecanístico directo** con este fármaco. No existe una vía establecida que conecte la insulina glargina con la patología autoinmune del ovario. El puntaje alto de TxGNN (0.9988) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni un efecto terapéutico demostrado.

Por lo tanto, esta predicción debe considerarse una hipótesis sin respaldo y no una oportunidad de reposicionamiento validada.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para ooforitis autoinmune.

---

## Otras Predicciones del Modelo (Contexto)

Para dar contexto, estas son las demás indicaciones predichas. Ninguna cuenta con ensayos clínicos.

| Rango | Indicación Predicha | Puntaje TxGNN | Nivel | Comentario |
|---|---|---|---|---|
| 2 | Síndrome de disfunción sensible a tiamina | 0.9961 | L5 | La insulina podría manejar la diabetes asociada (control sintomático), sin evidencia aportada |
| 3 | Síndrome de rigidez focal de extremidad | 0.9960 | L5 | Probable artefacto por asociación autoinmune/anti-GAD con diabetes |
| 4 | Síndrome clásico de persona rígida | 0.9960 | L5 | La insulina trata la diabetes comórbida, no la enfermedad neurológica |
| 5 | Opsismodisplasia | 0.9959 | L5 | Vínculo teórico vía INPPL1/vía de señalización de insulina, no probado |
| 6 | Agenesia pancreática | 0.9943 | L4 | Reemplazo hormonal racional, pero no es reposicionamiento propiamente; literatura solo indirecta |
| 7 | Lipodistrofia localizada inducida por fármacos | 0.9942 | L5 | La insulina inyectada puede causar esta condición; uso no recomendable |
| 8 | Lipodistrofia centrífuga | 0.9939 | L5 | Puntaje del modelo TxGNN (deep learning); puede reflejar similitudes aprendidas entre enfermedades, sin evidencia biológica |
| 9 | Lipoatrofia localizada inducida por presión | 0.9938 | L5 | Racional teórico débil; las inyecciones se asocian a lipodistrofia |
| 10 | Lipodistrofia localizada idiopática | 0.9934 | L5 | Probable asociación por lipodistrofia relacionada con insulina |

La única predicción con literatura asociada es la **agenesia pancreática**; esta consiste en revisiones sobre terapia con insulina en diabetes tipo 2 y diabetes secundaria, un estudio en gatos diabéticos y un caso de MODY5 tratado con un agonista del receptor de GLP-1. Ninguna es un ensayo en agenesia pancreática.

---

<!-- review:begin co-lt-20261225-insulin_glargine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Insulin Glargine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01121835](https://clinicaltrials.gov/study/NCT01121835) | Insulins Glargine and gluLisine strAtegy Versus Premixed Insulin strAteGy: a cOmparative Study | Phase 4 | Completed | 934 | Investigational Site Number 170001 · Investigational Site Number 170002 · Investigational Site Number 170003 y 2 centro(s) más | 2010-02 – 2012-03 |
| [NCT00751114](https://clinicaltrials.gov/study/NCT00751114) | Evaluation of Insulin Glargine Versus Sitagliptin in Insulin-naive Patients | Phase 4 | Completed | 515 | Sanofi-Aventis Administrative Office | 2008-11 – 2011-07 |
| [NCT03760991](https://clinicaltrials.gov/study/NCT03760991) | Evaluation of the Efficacy and Safety of Insulin Glargine 300 U/mL in Patients With Type 2 Diabetes Mellitus Uncontrolled on Other Kinds of Insulin | Phase 4 | Completed | 372 | investigational site COLOMBIA | 2018-12-18 – 2020-09-23 |
| [NCT01204593](https://clinicaltrials.gov/study/NCT01204593) | baSal BoluS Therapy in patIenTs With TypE 1 Diabetes Mellitus | Phase 4 | Completed | 206 | Investigational Site Number 17003 · Investigational Site Number 17004 · Investigational Site Number 17005 y 2 centro(s) más | 2010-11 – 2013-01 |
| [NCT00069784](https://clinicaltrials.gov/study/NCT00069784) | The ORIGIN Trial (Outcome Reduction With Initial Glargine Intervention) | Phase 3 | Completed | 12537 | Sanofi-Aventis Administrative Office | 2003-08 – 2011-12 |
| [NCT02320721](https://clinicaltrials.gov/study/NCT02320721) | Comparison of the Safety and Efficacy of HOE901-U300 With Lantus in Older Patients With Type2 Diabetes Insufficiently Controlled on Their Current Anti… | Phase 3 | Completed | 1014 | Investigational Site Number 170004 · Investigational Site Number 170007 · Investigational Site Number 170001 y 2 centro(s) más | 2015-01 – 2016-05 |
| [NCT02294474](https://clinicaltrials.gov/study/NCT02294474) | Comparison of SAR342434 to Humalog as the Rapid Acting Insulin in Adult Patients With Type 2 Diabetes Mellitus Also Using Insulin Glargine | Phase 3 | Completed | 505 | Investigational Site Number 170203 | 2015-01 – 2016-02 |
| [NCT00975286](https://clinicaltrials.gov/study/NCT00975286) | 24-week Treatment With Lixisenatide in Type 2 Diabetes Insufficiently Controlled With Metformin and Insulin Glargine | Phase 3 | Completed | 446 | Sanofi-Aventis Investigational Site Number 170204 · Sanofi-Aventis Investigational Site Number 170201 · Sanofi-Aventis Investigational Site Number 170202 | 2009-10 – 2011-08 |
| [NCT00851903](https://clinicaltrials.gov/study/NCT00851903) | Evaluation of Insulin Glargine in Combination With Sitagliptin in Type 2 Diabetes Patients: EASIE Extension Trial | Phase 3 | Completed | 112 | Sanofi-Aventis Administrative Office | 2009-06 – 2011-09 |
| [NCT05767255](https://clinicaltrials.gov/study/NCT05767255) | Risk of Hypoglycemia in the Transition From Inpatient to Outpatient Setting. Comparative Study of Basal-bolus Insulin Versus Basal Insulin Plus GLP-1… | Phase 3 | Unknown | 66 | Hospital Universitario San Ignacio | 2022-12-01 – 2023-08-30 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 10 registros; la tabla muestra 10, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-insulin_glargine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19914262 | LANTUS ® 100 U / ML | SOLUCION INYECTABLE | INSULINA GLARGINA | Vigente |
| 19914312 | LANTUS® 100 IU/ML | SOLUCION INYECTABLE | INSULINA GLARGINA | Vigente |
| 20060088 | GLARITUS 100UI/ML SOLUCIÓN INYECTABLE. | SOLUCION INYECTABLE | INSULINA GLARGINA | Vigente |
| 20111469 | SOLIQUA® 10-40 | SOLUCION INYECTABLE | INSULINA GLARGINA + LIXISENATIDA | Vigente |
| 20128168 | SOLIQUA® 30-60 | SOLUCION INYECTABLE | INSULINA GLARGINA + LIXISENATIDA | Vigente |

Se muestran 5 de 6 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-insulin_glargine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Insulin Glargine los datos contienen 6 registro(s): 5 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 5 |
| Titular del registro | SANOFI-AVENTIS DE COLOMBIA S.A. | 2 |
| Titular del registro | SANOFI AVENTIS DE COLOMBIA S.A | 2 |
| Titular del registro | ELIXYM BIOPHARMACEUTICAL S.A.S | 1 |
| Descripción ATC | INSULINA GLARGINA | 3 |
| Descripción ATC | INSULINA GLARGINA + LIXISENATIDA | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 5 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-insulin_glargine-1 -->

## Consideraciones de Seguridad

**Interacciones Farmacológicas:** se identificaron 100 interacciones potenciales; las más relevantes de la muestra compilada son:

- **Moderadas:** fenilefrina, acebutolol, acetazolamida, formoterol, pseudoefedrina, doxiciclina, epinefrina, etinilestradiol, hidrocortisona, albiglutida, salbutamol, etanol, hidroclorotiazida, alogliptina, metformina, pioglitazona, estradiol y alpelisib. Estas pueden alterar el control glucémico (hipo o hiperglucemia).
- **Menores:** hidrocortisona tópica y alclometasona tópica.

Consultar el prospecto para información adicional de advertencias y contraindicaciones.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para ooforitis autoinmune es solo computacional (L5), sin ensayos ni literatura, y sin vínculo mecanístico plausible.

<!-- review:begin co-lic-20261105-insulin_glargine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción para ooforitis autoinmune es solo computacional (L5), sin ensayos ni literatura, y sin vínculo mecanístico plausible. Además, no hay registros sanitarios vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-insulin_glargine-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) desde DrugBank
- Advertencias y contraindicaciones del prospecto de INVIMA (brecha de datos bloqueante para el tamizaje de seguridad)
- Revisión sistemática de la literatura sobre insulina y ooforitis autoinmune
- Si se desea priorizar otra indicación, evaluar la agenesia pancreática (L4) entendiéndola como reemplazo hormonal, no como reposicionamiento
- Confirmar la situación regulatoria en Colombia

<!-- review:begin co-lic-20261105-insulin_glargine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Confirmar la situación regulatoria en Colombia, ya que los tres registros están cancelados" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-insulin_glargine-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, no hay registros sanitarios vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "ya que los tres registros están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Langlara (insulin glargine-aldy) prescribing information, Lanexa Biologics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5328761e-59d3-ca7a-e063-6394a90ae810) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 5 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 10 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

