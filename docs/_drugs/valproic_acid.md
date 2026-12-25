---
layout: default
title: Valproic Acid
parent: Solo Predicción del Modelo (L5)
nav_order: 652
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Valproic Acid: nueva indicación predicha, Neoplasia del nervio trigémino (nivel de evidencia L5). Indicación original: Ácido valproico"
monitor_inn: "valproic acid"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia"]
---

# Valproic Acid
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

## Ácido valproico: De Indicación Registrada (sin descripción específica) a Neoplasia del Nervio Trigémino
{: .text-alpha }

## Resumen en Una Frase

El ácido valproico es un fármaco antiepiléptico de amplio espectro; en Colombia sus registros sanitarios solo indican el nombre del principio activo, sin detallar la indicación. El modelo TxGNN predice que podría ser efectivo para **neoplasia del nervio trigémino**, pero sin ensayos clínicos y con solo **1 publicación** (una serie de casos sobre síndrome de Sturge-Weber, que no aborda esta indicación), por lo que la evidencia real es prácticamente nula.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Ácido valproico (el registro no detalla una indicación específica) |
| Nueva Indicación Predicha | Neoplasia del nervio trigémino |
| Puntaje de Prediccion TxGNN | 0.9997 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 5) |
| Decision Recomendada | Hold |

---

## Por que es Razonable esta Prediccion?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Valproic Acid (traducción no oficial): «El ácido valproico se disocia en el ion valproato en el tubo digestivo. No se han establecido los mecanismos por los que el valproato ejerce sus efectos antiepilépticos. Se ha sugerido que su actividad en la epilepsia está relacionada con el aumento de las concentraciones cerebrales de ácido gamma-aminobutírico (GABA).» Texto original en inglés: "Valproic acid dissociates to the valproate ion in the gastrointestinal tract. The mechanisms by which valproate exerts its antiepileptic effects have not been established. It has been suggested that its activity in epilepsy is related to increased brain concentrations of gamma-aminobutyric acid (GABA)." ([DailyMed: Valproic (valproic acid) prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34a0d45a-4388-7d8b-e063-6394a90a6c3f), versión del 2025-05-23; consultado el 2026-11-19). Según la información conocida, el ácido valproico es un antiepiléptico establecido que potencia la transmisión GABAérgica y modula los canales de sodio y de calcio tipo T. Además, se le atribuye actividad como inhibidor de histona desacetilasas (HDAC), con posible efecto antineoplásico.

La relación entre la indicación original y la nueva es débil. El uso antiepiléptico no se relaciona directamente con una neoplasia del nervio trigémino. El único vínculo plausible sería la actividad antineoplásica por inhibición de HDAC, o el control de crisis en síndromes neurocutáneos, pero ambos son indirectos y no específicos para esta indicación.

El análisis de los datos concluye que no se ha establecido un vínculo mecanístico creíble. El puntaje alto del modelo no está respaldado por evidencia clínica y debe interpretarse como una hipótesis computacional.

---

## Evidencia de Ensayos Clinicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Serie de casos | Anales españoles de pediatría | Revisión de 14 casos de síndrome de Sturge-Weber en 25 años (características clínicas, evolución y respuesta terapéutica). Es un trastorno vascular neurocutáneo, no una neoplasia del trigémino; relevancia indirecta. |

---

## Informacion de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19955370 | FERBIN ® JARABE | JARABE | VALPROICO ACIDO | Vigente |
| 20016549 | FERBIN® C.L. 250 MG CAPSULA | CAPSULA DURA | VALPROICO ACIDO | Vigente |
| 40284 | DEPAKENE® JARABE | JARABE | VALPROICO ACIDO | Vigente |
| 40407 | DEPAKENE® CAPSULAS | CAPSULA BLANDA | VALPROICO ACIDO | Vigente |
| 47792 | FERBIN CAPSULA BLANDA | CAPSULA BLANDA | VALPROICO ACIDO | Vigente |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-valproic_acid-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Valproic Acid los datos contienen 5 registro(s): 5 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | JARABE | 2 |
| Forma farmacéutica | CAPSULA BLANDA | 2 |
| Forma farmacéutica | CAPSULA DURA | 1 |
| Titular del registro | NOVAMED S.A.S. | 3 |
| Titular del registro | LABORATORIO FRANCO COLOMBIANO LAFRANCOL S.A.S. | 1 |
| Titular del registro | LABORATORIO FRANCO COLOMBIANO/ LA FRANCOL S.A.S. | 1 |
| Descripción ATC | VALPROICO ACIDO | 5 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 5 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-valproic_acid-1 -->

<!-- review:begin co-lt-20261225-valproic_acid-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Valproic Acid como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT03914534](https://clinicaltrials.gov/study/NCT03914534) | Bioequivalence Study of Sodium Divalproate Tablets 500 mg | Phase 4 | Completed | 30 | Universidad de la Sabana | 2017-04-17 – 2019-02-12 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-valproic_acid-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no del prospecto):** el grafo de conocimiento del modelo asocia el fármaco con contraindicación en trastorno de ansiedad, trastorno neurótico, trastorno distímico, deficiencia de carbamoil fosfato sintetasa I, porfiria hereditaria y otros trastornos del metabolismo de las porfirinas, enfermedad renal, hiperargininemia, citrulinemia, enfermedad hematológica, pancreatitis, trastorno cognitivo, enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia y piouréter. Estas relaciones no provienen del texto del prospecto y deben verificarse.
- **Interacciones Farmacológicas:** se identificaron 248 interacciones. La de mayor gravedad es con **glicerol fenilbutirato (Mayor)**. Entre las moderadas figuran bupropión, morfina, ácido acetilsalicílico, claritromicina, difenoxina, difenoxilato, carbón activado, dronabinol, metoclopramida y nabilona. Entre las menores figuran cimetidina, esomeprazol y antiácidos (hidróxido de aluminio, carbonato de calcio, óxido e hidróxido de magnesio, magaldrato).

No se dispone de las advertencias ni contraindicaciones del prospecto de INVIMA; consultar el prospecto para información de seguridad completa.

---

## Conclusion y Proximos Pasos

**Decision: Hold**

**Justificacion:**
No hay ensayos clínicos, la única publicación recuperada no trata la indicación predicha y no se ha establecido un vínculo mecanístico creíble. El puntaje de 0.9997 no basta por sí solo para justificar avanzar.

<!-- review:begin co-lic-20261105-valproic_acid-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, los dos registros sanitarios en Colombia están cancelados. El puntaje de 0.9997 no basta por sí solo para justificar avanzar." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-valproic_acid-1 -->

**Para avanzar se necesita:**
- Evidencia preclínica o clínica específica del ácido valproico en tumores del nervio trigémino (por ejemplo, estudios sobre inhibición de HDAC en esas neoplasias).
- Datos del mecanismo de acción (consultar DrugBank).
- Advertencias y contraindicaciones del prospecto de INVIMA.
- Aclarar la situación regulatoria en Colombia.
- Evaluar si otras indicaciones predichas con mayor respaldo (p. ej., neuralgia del trigémino o epilepsias reflejas como la epilepsia por sobresalto) son prioridades más viables.

<!-- review:begin co-lic-20261105-valproic_acid-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria en Colombia, ya que no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-valproic_acid-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, los dos registros sanitarios en Colombia están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "ya que no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Valproic (valproic acid) prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34a0d45a-4388-7d8b-e063-6394a90a6c3f) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 5 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

