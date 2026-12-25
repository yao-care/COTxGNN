---
layout: default
title: Trifluoperazine
parent: Solo Predicción del Modelo (L5)
nav_order: 645
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-01
description: "Trifluoperazine: nueva indicación predicha, Trastorno bipolar afectivo maníaco (nivel de evidencia L5). Indicación original: TRIFLUOPERAZINA"
monitor_inn: "trifluoperazine"
predicted_indications: ["manic bipolar affective disorder"]
---

# Trifluoperazine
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

## Trifluoperazina: De Antipsicótico (Amitriptilina y Psicolépticos / Trifluoperazina) a Trastorno Bipolar Afectivo Maníaco
{: .text-alpha }

## Resumen en Una Frase

Trifluoperazina es un antipsicótico de la clase de las fenotiazinas, registrado en Colombia en productos que la contenían sola o combinada con amitriptilina.
El modelo TxGNN predice que podría ser efectiva para el **trastorno bipolar afectivo maníaco**,
pero **no hay ensayos clínicos registrados** y las **20 publicaciones** halladas son en su mayoría revisiones, reportes de caso o estudios antiguos sin relación directa con esta indicación.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | TRIFLUOPERAZINA |
| Nueva Indicación Predicha | Trastorno bipolar afectivo maníaco |
| Puntaje de Predicción TxGNN | 0.9951 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

<!-- review:begin co-lic-20261201y-trifluoperazine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Indicación Original / AMITRIPTILINA Y SICOLEPTICOS" El texto anterior era la indicación o el ATC de un producto de varios componentes (CUAIT - D COMPRIMIDOS.), en el que Trifluoperazine es solo uno de los componentes; se reemplazó por el texto del registro del producto propio de este fármaco. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201y-trifluoperazine-1 -->

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Trifluoperazine es (traducción no oficial): «Antagonista del receptor de serotonina 2a (5-HT2a); antagonista del receptor de serotonina 2c (5-HT2c); antagonista de los receptores de dopamina de tipo D2». Texto original en inglés: "Serotonin 2a (5-HT2a) receptor antagonist; Serotonin 2c (5-HT2c) receptor antagonist; D2-like dopamine receptor antagonist" ([ChEMBL CHEMBL1257040 (trifluoperazine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1257040), CC BY-SA 3.0; consultado el 2026-12-01). Según el conocimiento general de la clase, la trifluoperazina es una fenotiazina cuya actividad se atribuye principalmente al antagonismo de los receptores de dopamina D2. Esta descripción se basa en la farmacología general de la clase y no en datos específicos del fármaco.

El bloqueo de D2 es el mecanismo compartido por los antipsicóticos que se usan en la manía aguda, lo que hace biológicamente plausible la predicción del modelo (puntaje 0,9951). Además, existen publicaciones antiguas sobre el uso de trifluoperazina en depresiones agitadas y psicosis, y revisiones sobre antipsicóticos en trastornos del estado de ánimo.

Sin embargo, esta predicción no es una señal genuina de reposicionamiento: la trifluoperazina ya es un antipsicótico y la nueva indicación está muy cerca de su uso psiquiátrico existente.

<!-- review:begin co-lic-20261031-trifluoperazine-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Sin embargo, esta predicción no es una señal genuina de reposicionamiento: la trifluoperazina ya es un antipsicótico y la nueva indicación está muy cerca de su uso psiquiátrico existente. No hay evidencia específica del fármaco a nivel de ensayos, y el estado de mercado (solo registros cancelados) limita el valor práctico del desarrollo." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-trifluoperazine-1 -->

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Se listan las publicaciones más relevantes con resumen disponible (prioridad: revisión > reporte de caso). Ninguna evalúa directamente trifluoperazina en manía bipolar.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [17017818](https://pubmed.ncbi.nlm.nih.gov/17017818/) | 2006 | Revisión | J Clin Psychiatry | Revisión de la eficacia de antipsicóticos típicos y atípicos en síntomas o trastornos de ansiedad, primarios o comórbidos con depresión mayor o trastorno bipolar |
| [11279762](https://pubmed.ncbi.nlm.nih.gov/11279762/) | 2001 | Revisión | Cochrane Database Syst Rev | Clotiapina para enfermedades psicóticas agudas con agitación; evidencia de otro neuroléptico |
| [40926568](https://pubmed.ncbi.nlm.nih.gov/40926568/) | 2026 | Revisión | J Appl Toxicol | Derivados de fenotiazina y su efecto en la apoptosis; uso como antipsicóticos en esquizofrenia y manía bipolar |
| [39202628](https://pubmed.ncbi.nlm.nih.gov/39202628/) | 2024 | Revisión | Medicina (Kaunas) | Revisión sistemática del síndrome del "conejo" (discinesia vertical oral), inducido principalmente por fármacos |
| [19461391](https://pubmed.ncbi.nlm.nih.gov/19461391/) | 2009 | Revisión | J Psychiatr Pract | Uso y seguridad de antipsicóticos durante el embarazo |
| [30601177](https://pubmed.ncbi.nlm.nih.gov/30601177/) | 2021 | Revisión | Am J Ther | Sistema de puntuación de seguridad de psicotrópicos durante la lactancia |
| [42813637](https://pubmed.ncbi.nlm.nih.gov/42813637/) | 2026 | Revisión | Curr Drug Targets | Aleatorización mendeliana del genoma farmacológico para identificar dianas terapéuticas en trastorno bipolar |
| [24943390](https://pubmed.ncbi.nlm.nih.gov/24943390/) | 2014 | Cohorte | J Clin Psychopharmacol | Patrones de prescripción de psicotrópicos en hospitales psiquiátricos de Uganda |
| [20851282](https://pubmed.ncbi.nlm.nih.gov/20851282/) | 2010 | Reporte de caso | Gen Hosp Psychiatry | Tartamudez inducida por risperidona; menciona casos previos con trifluoperazina |
| [19164500](https://pubmed.ncbi.nlm.nih.gov/19164500/) | 2010 | Reporte de caso | J Psychopharmacol | Orgasmo espontáneo con ziprasidona; menciona casos con trifluoperazina |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 29529 | CUAIT - D COMPRIMIDOS. | COMPRIMIDO | AMITRIPTILINA Y SICOLEPTICOS | Vigente |
| 44895 | MODIUR® 1 MG | COMPRIMIDO | TRIFLUOPERAZINA | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Todos los registros pertenecen a Laboratorios Bagó de Colombia S.A.S.

<!-- review:begin co-lic-20261105-trifluoperazine-2 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Ambos registros pertenecen a Laboratorios Bagó de Colombia S.A.S. y están cancelados; no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Además, «Ambos registros» se cambió por «Todos los registros» para no fijar una cifra. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-trifluoperazine-2 -->

---

<!-- review:begin co-lf-20261225-trifluoperazine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Trifluoperazine los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | COMPRIMIDO | 2 |
| Titular del registro | LABORATORIOS BAGO DE COLOMBIA S.A.S. | 2 |
| Descripción ATC | AMITRIPTILINA Y SICOLEPTICOS | 1 |
| Descripción ATC | TRIFLUOPERAZINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-trifluoperazine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según relaciones fármaco-enfermedad del grafo de conocimiento TxGNN, no del prospecto):** hipotensión ortostática, síndrome de taquicardia postural ortostática, atrofia multisistémica, hipotensión, epilepsia, enfermedad hepática, cirrosis, hígado graso, hepatitis, enfermedad de la vesícula biliar, trombocitopenia, neutropenia, agranulocitosis, anemia (incluida la macrocítica), hiperplasia prostática benigna, glaucoma, trastornos de la visión, ceguera, enfermedad de la retina, retinitis, carcinoma de mama femenino, enfermedad de Alzheimer, síndrome neuroléptico maligno, discinesia tardía y discinesia lingual-facial-bucal.
- **Interacciones Farmacológicas:** se identificaron 267 interacciones. Entre las principales de nivel **mayor** están **bupropión** y **morfina**. Entre las de nivel moderado se incluyen antidiabéticos (acarbosa, metformina, pioglitazona, alogliptina, albiglutida, canagliflozina, clorpropamida), anticolinérgicos (atropina, hiosciamina, glicopirronio), epinefrina, hidrocortisona, famotidina, anfotericina B, loperamida, lorcaserina y bisacodilo.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es plausible por el mecanismo de clase (antagonismo D2), pero no hay ensayos clínicos ni evidencia específica de trifluoperazina en manía bipolar (nivel L4). Además, no es un reposicionamiento genuino, y el medicamento figura en los datos del INVIMA en Colombia (estado actual en el Resumen rápido y en la tabla de Información de Mercado en Colombia).

<!-- review:begin co-lic-20261201s-trifluoperazine-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Además, no es un reposicionamiento genuino, y los 2 registros colombianos están vigentes (2 de 2 licencias válidas), por lo que el medicamento está comercializado." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-trifluoperazine-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción de trifluoperazina (por ejemplo, desde DrugBank)
- Prospecto de INVIMA con advertencias y contraindicaciones oficiales
- Revisión de ensayos o metaanálisis que comparen trifluoperazina con otros antipsicóticos en manía aguda
- Evaluación de la viabilidad comercial
- Plan de seguridad que considere el perfil de riesgo (discinesia tardía, síndrome neuroléptico maligno, alteraciones hematológicas) y las interacciones de nivel mayor

<!-- review:begin co-lic-20261105-trifluoperazine-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluación de la viabilidad comercial dado que no hay registros vigentes en Colombia" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-trifluoperazine-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "No hay evidencia específica del fármaco a nivel de ensayos, y el estado de mercado (solo registros cancelados) limita el valor práctico del " | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Eliminado: "y están cancelados; no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | „2 registros vigentes (2 de 2) … comercializado“ → figura en los datos del INVIMA (ver Resumen rápido y tabla) | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Indicación Original: «AMITRIPTILINA Y SICOLEPTICOS» → «TRIFLUOPERAZINA» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | description: «AMITRIPTILINA Y SICOLEPTICOS» → «TRIFLUOPERAZINA» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [ChEMBL CHEMBL1257040 (trifluoperazine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1257040) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

