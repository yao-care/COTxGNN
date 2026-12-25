---
layout: default
title: Insulin Human
parent: Solo Predicción del Modelo (L5)
nav_order: 348
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Insulin Human: nueva indicación predicha, Ooforitis autoinmune (nivel de evidencia L5). Indicación original: Insulina (humana)"
monitor_inn: "insulin human"
predicted_indications: ["autoimmune oophoritis", "focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "pancreatic agenesis", "idiopathic localized lipodystrophy"]
---

# Insulin Human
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

## Insulina humana: De Insulina (humana) a Ooforitis Autoinmune
{: .text-alpha }

## Resumen en Una Frase

La insulina humana es una hormona de reemplazo utilizada originalmente para el tratamiento de la diabetes (registro INVIMA: "Insulina (humana)").
El modelo TxGNN predice que podría ser efectiva para **ooforitis autoinmune**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; se trata solo de una predicción del modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Insulina (humana) |
| Nueva Indicación Predicha | Ooforitis autoinmune |
| Puntaje de Predicción TxGNN | 0.9984 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Insulin Human (traducción no oficial): «La regulación del metabolismo de la glucosa es la actividad principal de las insulinas, incluida HUMULIN R U-500. Las insulinas reducen la glucosa en sangre al estimular la captación periférica de glucosa por el músculo esquelético y el tejido adiposo, y al inhibir la producción hepática de glucosa.» Texto original en inglés: "Regulation of glucose metabolism is the primary activity of insulins, including HUMULIN R U-500. Insulins lower blood glucose by stimulating peripheral glucose uptake by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Humulin R U-500 Kwikpen (insulin human) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60e8dd0-1d48-4dc9-87fd-e14675255e8c), versión del 2026-07-01; consultado el 2026-11-19). Por conocimiento general, la insulina humana reemplaza la hormona endógena y regula el metabolismo de la glucosa mediante la vía de señalización insulina/PI3K-Akt.

En el caso de la ooforitis autoinmune, **no se establece un vínculo mecanístico directo**. La insulina participa en la esteroidogénesis de las células de la granulosa y de la teca, pero esta enfermedad se debe a la destrucción autoinmune de células esteroidogénicas, y la insulina no tiene un papel inmunomodulador conocido. El puntaje alto probablemente refleja la cercanía en la red de conocimiento con enfermedades endocrinas autoinmunes (por ejemplo, síndromes poliglandulares autoinmunes asociados a diabetes tipo 1), y no un mecanismo terapéutico.

Por ello, la predicción debe interpretarse con cautela: es una señal estadística del modelo sin respaldo clínico en los datos disponibles.

---

## Otras Indicaciones Predichas (contexto)

Las demás predicciones de mayor puntaje tampoco cuentan con ensayos ni publicaciones en los datos compilados:

| Indicación | Puntaje TxGNN | Nivel | Comentario |
|------|------|------|------|
| Síndrome de extremidad rígida focal | 0.9981 | L5 | Asociación indirecta por autoinmunidad anti-GAD65 y comorbilidad con diabetes tipo 1 |
| Síndrome de persona rígida clásico | 0.9981 | L5 | Mismo razonamiento; la puntuación proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica |
| Síndrome de disfunción sensible a tiamina | 0.9980 | L5 | Manejo sintomático de la diabetes asociada, no de la enfermedad de base |
| Opsismodisplasia | 0.9979 | L5 | Vínculo teórico por SHIP2 en la vía de insulina; sin efecto terapéutico demostrado |
| Lipodistrofia localizada inducida por fármacos | 0.9972 | L5 | Probable causalidad inversa: la insulina puede causar lipodistrofia en el sitio de inyección |
| Lipodistrofia centrífuga | 0.9970 | L5 | Sin evidencia clínica |
| Lipoatrofia localizada inducida por presión | 0.9970 | L5 | Efecto adverso, no señal terapéutica |
| Agenesia pancreática | 0.9970 | L4 | Único caso con mecanismo coherente: reemplazo de la hormona ausente en diabetes neonatal; es práctica clínica estándar, no un reposicionamiento novedoso |
| Lipodistrofia localizada idiopática | 0.9968 | L5 | La puntuación proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica, por efecto adverso conocido |

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

<!-- review:begin co-lt-20261225-insulin_human-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Insulin Human como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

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
| [NCT00157339](https://clinicaltrials.gov/study/NCT00157339) | Safety and Efficacy of Inhaled Insulin in Patients With Diabetes and Asthma or COPD | Phase 3 | Completed | 299 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2005-08 – 2008-05 |
| [NCT03429543](https://clinicaltrials.gov/study/NCT03429543) | Diabetes Study of Linagliptin and Empagliflozin in Children and Adolescents (DINAMO)TM | Phase 3 | Completed | 175 | Centro de Diabetes Cardiovascular IPS · Dexa-Diab IPS | 2018-03-20 – 2023-05-31 |
| [NCT04029480](https://clinicaltrials.gov/study/NCT04029480) | Ertugliflozin Type 2 Diabetes Mellitus (T2DM) Pediatric Study (MK-8835/PF-04971729) (MK-8835-059) | Phase 3 | Completed | 166 | Centro De Diabetes Cardiovascular IPS Ltda ( Site 0101) · MedPlus Medicina Prepagada S.A. ( Site 0102) | 2019-10-08 – 2025-04-11 |
| [NCT00851903](https://clinicaltrials.gov/study/NCT00851903) | Evaluation of Insulin Glargine in Combination With Sitagliptin in Type 2 Diabetes Patients: EASIE Extension Trial | Phase 3 | Completed | 112 | Sanofi-Aventis Administrative Office | 2009-06 – 2011-09 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 13 registros; la tabla muestra 12, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-insulin_human-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20061253 | WOSULIN N 100UI/ML SUSPENSIÓN INYECTABLE | SUSPENSION INYECTABLE | INSULINA (HUMANA) | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

Fabricante: Elixym Biopharmaceutical S.A.S.

<!-- review:begin co-lic-20261105-insulin_human-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Fabricante: Elixym Biopharmaceutical S.A.S. No hay registros vigentes para este fármaco en los datos compilados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-insulin_human-1 -->

---

<!-- review:begin co-lf-20261225-insulin_human-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Insulin Human los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SUSPENSION INYECTABLE | 1 |
| Titular del registro | ELIXYM BIOPHARMACEUTICAL S.A.S | 1 |
| Descripción ATC | INSULINA (HUMANA) | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-insulin_human-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 297 interacciones. Entre las listadas, la mayoría son de nivel moderado:
  - Agonistas adrenérgicos/simpaticomiméticos: fenilefrina, epinefrina, pseudoefedrina, salbutamol.
  - Betabloqueadores e inhibidores de la ECA: acebutolol, benazepril.
  - Otros antidiabéticos: metformina, pioglitazona, alogliptina, albiglutida.
  - Hormonas y corticoides: etinilestradiol, estradiol, hidrocortisona.
  - Otros: acetazolamida, doxiciclina, hidroclorotiazida, alpelisib, etanol.
  - De nivel leve: hidrocortisona tópica y alclometasona tópica.

Para advertencias y contraindicaciones, consultar el prospecto. Adicionalmente, la insulina es una causa conocida de lipodistrofia en el sitio de inyección, lo que es relevante para varias de las indicaciones predichas.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe evidencia clínica ni literatura que respalde el uso de insulina en ooforitis autoinmune, y el puntaje del modelo parece reflejar proximidad en la red con enfermedades autoinmunes endocrinas, sin mecanismo terapéutico establecido.

<!-- review:begin co-lic-20261105-insulin_human-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "No existe evidencia clínica ni literatura que respalde el uso de insulina en ooforitis autoinmune, y el puntaje del modelo parece reflejar proximidad en la red con enfermedades autoinmunes endocrinas, sin mecanismo terapéutico establecido. Además, no hay registros sanitarios vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-insulin_human-2 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción de DrugBank y una hipótesis inmunológica plausible para la ooforitis autoinmune.
- Revisión sistemática de literatura que confirme o descarte un papel terapéutico.
- Advertencias y contraindicaciones del prospecto de INVIMA para completar el análisis de seguridad.
- Si se busca una alternativa con mejor fundamento, evaluar la agenesia pancreática (L4), teniendo en cuenta que es reemplazo hormonal estándar y no un reposicionamiento novedoso.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "No hay registros vigentes para este fármaco en los datos compilados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, no hay registros sanitarios vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Humulin R U-500 Kwikpen (insulin human) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60e8dd0-1d48-4dc9-87fd-e14675255e8c) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 12 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

