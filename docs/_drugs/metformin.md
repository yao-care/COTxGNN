---
layout: default
title: Metformin
parent: Solo Predicción del Modelo (L5)
nav_order: 434
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-23
description: "Metformin: nueva indicación predicha, Síndrome de la persona rígida clásico (nivel de evidencia L5). Indicación original: METFORMINA"
monitor_inn: "Metformin"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy"]
---

# Metformin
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

## Metformina: De Metformina (indicación sin detallar) a Síndrome de la Persona Rígida Clásico
{: .text-alpha }

## Resumen en Una Frase

Metformina está registrada en Colombia con una indicación aprobada que solo figura como "METFORMINA", sin detalle de la enfermedad tratada.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de la persona rígida clásico**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | METFORMINA (el registro sanitario no detalla la enfermedad; el texto aprobado solo repite el nombre del fármaco) |
| Nueva Indicación Predicha | Síndrome de la persona rígida clásico |
| Puntaje de Predicción TxGNN | 0.9945 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 19) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Metformin (traducción no oficial): «La metformina es un antihiperglucemiante que mejora la tolerancia a la glucosa en pacientes con diabetes mellitus de tipo 2 y reduce tanto la glucosa plasmática basal como la posprandial. La metformina disminuye la producción hepática de glucosa, disminuye la absorción intestinal de glucosa y mejora la sensibilidad a la insulina al aumentar la captación y la utilización periféricas de glucosa.» Texto original en inglés: "Metformin is an antihyperglycemic agent which improves glucose tolerance in patients with type 2 diabetes mellitus, lowering both basal and postprandial plasma glucose. Metformin decreases hepatic glucose production, decreases intestinal absorption of glucose, and improves insulin sensitivity by increasing peripheral glucose uptake and utilization." ([DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574), versión del 2026-09-21; consultado el 2026-11-19). Según la información conocida, metformina es un antidiabético oral cuya acción se asocia a la activación de AMPK, y podría tener efectos inmunomoduladores de forma especulativa.

El síndrome de la persona rígida es un trastorno neurológico autoinmune, típicamente asociado a anticuerpos anti-GAD65, con alteración de la señalización GABAérgica. No se ha establecido un vínculo mecanístico directo con metformina. Además, este síndrome suele coexistir con diabetes tipo 1, lo cual es un factor de confusión y no una evidencia a favor.

El puntaje alto (0.994) es solo una predicción computacional. La variante "síndrome de la extremidad rígida focal" tiene exactamente el mismo puntaje, lo que sugiere que la predicción proviene de la similitud entre nodos de enfermedad y no de evidencia independiente.

**Otras predicciones del modelo (todas L5, sin evidencia, recomendación Hold):**

| Enfermedad | Puntaje TxGNN | Comentario |
|------|------|------|
| Síndrome de la extremidad rígida focal | 0.9945 | Variante del espectro de la persona rígida; misma justificación especulativa |
| Opsismodisplasia | 0.9940 | Displasia esquelética por mutaciones en INPPL1; posible solapamiento especulativo en rutas PI3K/AKT/mTOR |
| Síndrome de disfunción sensible a tiamina | 0.9940 | Metformina solo podría aliviar el componente diabético; además se asocia a alteración de vitamina B12 |
| Lipodistrofia localizada inducida por fármacos | 0.9906 | Racional indirecto por uso en otras lipodistrofias; sin evidencia para la forma localizada |

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

<!-- review:begin co-lt-20261225-metformin-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Metformin como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01528254](https://clinicaltrials.gov/study/NCT01528254) | VERIFY:A Study to Compare Combination Regimen With Vildagliptin & Metformin Versus Metformin in Treatment-naïve Patients With Type 2 Diabetes Mellitus | Phase 4 | Completed | 2004 | Novartis Investigative Site | 2012-03-30 – 2019-04-04 |
| [NCT00751114](https://clinicaltrials.gov/study/NCT00751114) | Evaluation of Insulin Glargine Versus Sitagliptin in Insulin-naive Patients | Phase 4 | Completed | 515 | Sanofi-Aventis Administrative Office | 2008-11 – 2011-07 |
| [NCT02007278](https://clinicaltrials.gov/study/NCT02007278) | Glycemic Excursions in Type 2 Diabetic Patients With Vildagliptin and Metformin Versus Vildagliptin and Glimepiride | Phase 4 | Completed | 40 | Novartis Investigative Site | 2014-01-03 – 2016-02-22 |
| [NCT01106677](https://clinicaltrials.gov/study/NCT01106677) | The CANTATA-D Trial (CANagliflozin Treatment and Trial Analysis - DPP-4 Inhibitor Comparator Trial) | Phase 3 | Completed | 1284 | Barranquilla · Bogotá · Medellín | 2010-05 – 2012-05 |
| [NCT00707031](https://clinicaltrials.gov/study/NCT00707031) | GLP-1 Receptor Agonist Lixisenatide Versus Exenatide in Patients With Type 2 Diabetes for Glycemic Control and Safety Evaluation, on Top of Metformin | Phase 3 | Completed | 639 | Sanofi-Aventis Administrative Office | 2008-06 – 2010-11 |
| [NCT01459809](https://clinicaltrials.gov/study/NCT01459809) | Efficacy and Safety Comparison of Metformin/Glimepiride Combination Versus Each Compound Alone in New Diagnosed Type 2 Diabetes Patients | Phase 3 | Completed | 538 | Investigational Site Number 17003 · Investigational Site Number 170001 | 2012-02 – 2014-01 |
| [NCT00570739](https://clinicaltrials.gov/study/NCT00570739) | Effects of Metformin Hydrochloride (HCl) in Combination With Colesevelam HCl, Compared to Metformin HCl Alone, in Patients With Type 2 Diabetes Mellit… | Phase 3 | Completed | 502 | Barranquilla · Bogota · Bucaramanga | 2007-11 – 2009-05 |
| [NCT00763451](https://clinicaltrials.gov/study/NCT00763451) | GLP-1 Receptor Agonist Lixisenatide in Patients With Type 2 Diabetes for Glycemic Control and Safety Evaluation, on Top of Metformin | Phase 3 | Completed | 484 | Sanofi-Aventis Administrative Office | 2008-09 – 2011-01 |
| [NCT00975286](https://clinicaltrials.gov/study/NCT00975286) | 24-week Treatment With Lixisenatide in Type 2 Diabetes Insufficiently Controlled With Metformin and Insulin Glargine | Phase 3 | Completed | 446 | Sanofi-Aventis Investigational Site Number 170204 · Sanofi-Aventis Investigational Site Number 170201 · Sanofi-Aventis Investigational Site Number 170202 | 2009-10 – 2011-08 |
| [NCT00960076](https://clinicaltrials.gov/study/NCT00960076) | An 18 Week Efficacy and Safety Study of Saxagliptin and Metformin XR Combination in Subjects With Type 2 Diabetes | Phase 3 | Completed | 282 | Research Site | 2009-08 – 2010-10 |
| [NCT03429543](https://clinicaltrials.gov/study/NCT03429543) | Diabetes Study of Linagliptin and Empagliflozin in Children and Adolescents (DINAMO)TM | Phase 3 | Completed | 175 | Centro de Diabetes Cardiovascular IPS · Dexa-Diab IPS | 2018-03-20 – 2023-05-31 |
| [NCT04029480](https://clinicaltrials.gov/study/NCT04029480) | Ertugliflozin Type 2 Diabetes Mellitus (T2DM) Pediatric Study (MK-8835/PF-04971729) (MK-8835-059) | Phase 3 | Completed | 166 | Centro De Diabetes Cardiovascular IPS Ltda ( Site 0101) · MedPlus Medicina Prepagada S.A. ( Site 0102) | 2019-10-08 – 2025-04-11 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 14 registros; la tabla muestra 12, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-metformin-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19924741 | GLUCOVANCE 500/2.5 MG TABLETAS | TABLETA CUBIERTA CON PELICULA | METFORMINA Y SULFONILUREAS | Vigente |
| 19926882 | GLUCOPHAGE 1000 MG TABLETAS | TABLETA CUBIERTA CON PELICULA | METFORMINA | Vigente |
| 19936956 | METFORMINA CLORHIDRATO TABLETAS 850 MG | TABLETA RECUBIERTA | METFORMINA | Vigente |
| 19941292 | GLUCOPHAGE ® XR TABLETA DE LIBERACION PROLONGADA | TABLETA DE LIBERACION PROLONGADA | METFORMINA | Vigente |
| 19944665 | METFORMINA CLORHIDRATO 850 MG | TABLETA RECUBIERTA | METFORMINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-metformin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Metformin los datos contienen 20 registro(s): 19 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 7 |
| Forma farmacéutica | TABLETA RECUBIERTA | 6 |
| Forma farmacéutica | TABLETA DE LIBERACION PROLONGADA | 5 |
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | MERCK S.A. | 5 |
| Titular del registro | SANOFI-AVENTIS DE COLOMBIA S.A. | 3 |
| Titular del registro | LABORATORIOS SILANES S.A. DE C.V. | 3 |
| Titular del registro | MERCK SHARP & DOHME LLC | 2 |
| Titular del registro | ANGLOPHARMA S.A. | 1 |
| Titular del registro | COLMED LTDA | 1 |
| Titular del registro | otros 4 valor(es) | 4 |
| Descripción ATC | METFORMINA | 8 |
| Descripción ATC | METFORMINA Y SULFONILUREAS | 7 |
| Descripción ATC | METFORMINA / VILDAGLIPTINA | 3 |
| Descripción ATC | METFORMINA Y SITAGLIPTINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 19 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-metformin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** insuficiencia hepática y enfermedad hepática, enfermedad renal, pancreatitis, enfermedad de la vesícula biliar, insuficiencia cardíaca congestiva, insuficiencia adrenocortical, enfermedad del timo, piouréter, y diversos déficits hipofisarios e hipogonadismos hipogonadotróficos (incluido el síndrome de Kallmann y el síndrome de Sheehan).
- **Interacciones farmacológicas:** se identificaron 100 interacciones; entre las mostradas, las de nivel **mayor** son:
  - Acetazolamida
  - Etanol (alcohol)

  Entre las de nivel moderado se encuentran dolutegravir, abemaciclib, fenilefrina, ranitidina, formoterol, pseudoefedrina, ketorolaco, nifedipino, epinefrina, ibuprofeno, etinilestradiol, hidrocortisona, salbutamol, hidroclorotiazida y acetohexamida.
- Las advertencias y contraindicaciones del prospecto no están disponibles; consultar el prospecto para esa información.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo computacional (nivel L5), sin ensayos clínicos, literatura ni vínculo mecanístico establecido. Además, la indicación original no está detallada.

<!-- review:begin co-lic-20261105-metformin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado y la indicación original no está detallada." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-metformin-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del INVIMA (advertencias y contraindicaciones), requisito para la evaluación de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Buscar y verificar literatura preclínica o clínica sobre metformina en síndrome de la persona rígida (considerando el sesgo por la comorbilidad con diabetes tipo 1).
- Aclarar la indicación original aprobada y la situación regulatoria actual.
- Evaluar la compatibilidad de vías de administración y la similitud con la indicación original (actualmente pendientes).

<!-- review:begin co-lic-20261105-metformin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la indicación original aprobada y la situación regulatoria actual, dado que no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-metformin-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "el único registro sanitario en Colombia está cancelado y" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 19 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 12 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

