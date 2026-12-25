---
layout: default
title: Tranexamic Acid
parent: Solo Predicción del Modelo (L5)
nav_order: 636
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-25
description: "Tranexamic Acid: nueva indicación predicha, Amenorrea (nivel de evidencia L5). Indicación original: No especificada en los registros (solo figura \"Ácido tranexámico\")"
monitor_inn: "tranexamic acid"
predicted_indications: ["amenorrhea (disease)"]
---

# Tranexamic Acid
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

## Ácido tranexámico: De Ácido tranexámico (indicación no detallada en el registro) a Amenorrea
{: .text-alpha }

## Resumen en Una Frase

El ácido tranexámico es un antifibrinolítico cuyos registros sanitarios en Colombia no detallan la indicación aprobada (solo figura el nombre del principio activo); en la práctica se conoce su uso para reducir el sangrado menstrual abundante.
El modelo TxGNN predice que podría ser efectivo para **Amenorrea**, pero hay **0 ensayos clínicos** y solo **2 publicaciones** de tipo revisión, que además tratan sobre sangrado uterino y supresión de la menstruación, no sobre amenorrea.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en los registros (solo figura "Ácido tranexámico") |
| Nueva Indicación Predicha | Amenorrea |
| Puntaje de Predicción TxGNN | 0.9919 |
| Nivel de Evidencia | L5 (sin ensayos clínicos; solo revisiones narrativas indirectas y razonamiento de mecanismo) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 13 de 18) |
| Número de Registros Sanitarios | 18 (vigentes: 13) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tranexamic Acid (traducción no oficial): «El ácido tranexámico es un derivado sintético del aminoácido lisina que disminuye la disolución de la fibrina hemostática por la plasmina. En presencia de ácido tranexámico, los sitios de unión del receptor de lisina de la plasmina para la fibrina están ocupados, lo que impide la unión a los monómeros de fibrina y, de este modo, preserva y estabiliza la estructura de la matriz de fibrina.» Texto original en inglés: "Tranexamic acid is a synthetic lysine amino acid derivative, which diminishes the dissolution of hemostatic fibrin by plasmin. In the presence of tranexamic acid, the lysine receptor binding sites of plasmin for fibrin are occupied, preventing binding to fibrin monomers, thus preserving and stabilizing fibrin's matrix structure." ([DailyMed: Cyklokapron (tranexamic acid) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e89a7d9-4da4-42aa-b7f8-c602c24eefe5), versión del 2025-09-03; consultado el 2026-11-19). Según el conocimiento farmacológico general, el ácido tranexámico es un antifibrinolítico, análogo de la lisina, que bloquea la unión del plasminógeno a la fibrina y así reduce la degradación de los coágulos. Está establecido para disminuir el sangrado menstrual abundante.

La amenorrea es el estado clínico opuesto: ausencia de menstruación. Por ello, el puntaje alto de TxGNN (0.9919) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas (por ejemplo, trastornos menstruales como el sangrado uterino anormal), no evidencia biológica de un efecto terapéutico real sobre la amenorrea.

El único vínculo plausible es indirecto: la literatura asociada trata sobre la supresión o profilaxis de la menstruación, donde el ácido tranexámico reduce el sangrado como medida sintomática. No trata ni revierte la amenorrea en sí. Por tanto, esta predicción debe considerarse con mucha cautela.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [21701432](https://pubmed.ncbi.nlm.nih.gov/21701432/) | 2011 | Revisión | Menopause | Revisa las terapias farmacológicas para el sangrado uterino anormal; son eficaces y en general bien toleradas, y la elección depende de la causa, la cantidad de sangrado, la necesidad de anticoncepción y el estado perimenopáusico |
| [39043214](https://pubmed.ncbi.nlm.nih.gov/39043214/) | 2024 | Revisión | J Oncol Pharm Pract | Enfoque sistemático para la profilaxis y supresión de la menstruación en mujeres premenopáusicas con cáncer hematológico; señala escasez de datos comparativos entre terapias |

---

<!-- review:begin co-lt-20261225-tranexamic_acid-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Tranexamic Acid como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT06648265](https://clinicaltrials.gov/study/NCT06648265) | EFFECTS OF TRANEXAMIC ACID IN TUMESCENT SOLUTION FOR LIPOSUCTION PROCEDURES | Phase 4 | Completed | 78 | Clinica Dhara | 2022-01-20 – 2024-06-13 |
| [NCT04430777](https://clinicaltrials.gov/study/NCT04430777) | Use of Tranexamic Acid in Liposculpture | Phase 2/3 | Completed | 141 | Dhara clinic | 2019-01-17 – 2020-02-22 |
| [NCT01655927](https://clinicaltrials.gov/study/NCT01655927) | Efficacy of Tranexamic Acid in Brain Tumor Resections | Phase 3 | Unknown | 100 | Colombian foundation center for epilepsy and neurological disease | 2012-07 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 3 registros; la tabla muestra 3, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-tranexamic_acid-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19983141 | TRANEXAM® 500 MG | TABLETA | TRANEXAMICO ACIDO | Vigente |
| 20093424 | TAREXA® | SOLUCION INYECTABLE | TRANEXAMICO ACIDO | Vigente |
| 20105871 | CLINTRANEX® | SOLUCION INYECTABLE | TRANEXAMICO ACIDO | Vigente |
| 20108229 | ACIDO TRANEXAMICO INY 500 MG / 5 ML | SOLUCION INYECTABLE | TRANEXAMICO ACIDO | Vigente |
| 20119728 | ZOCILED® 500 MG / 5 ML SOLUCIÓN INYECTABLE | SOLUCION INYECTABLE | TRANEXAMICO ACIDO | Vigente |

Se muestran 5 de 18 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-tranexamic_acid-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Tranexamic Acid los datos contienen 18 registro(s): 13 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 8 |
| Forma farmacéutica | TABLETA | 3 |
| Forma farmacéutica | TABLETA RECUBIERTA | 2 |
| Titular del registro | ROPSOHN THERAPEUTICS S.A.S. | 2 |
| Titular del registro | VITALIS S.A.C.I. | 1 |
| Titular del registro | PROCLIN PHARMA S.A. | 1 |
| Titular del registro | SETAA PHARMA S.A.S. | 1 |
| Titular del registro | KNOVEL PHARMA S.A.S | 1 |
| Titular del registro | SALUS PHARMA LABS S.A.S. | 1 |
| Titular del registro | otros 6 valor(es) | 6 |
| Descripción ATC | TRANEXAMICO ACIDO | 13 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 13 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-tranexamic_acid-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones sugeridas por el grafo de conocimiento (no provienen del prospecto):** hipertensión, trastornos de ansiedad y neuróticos, distimia, porfiria, enfermedad hepática y de la vesícula biliar, hiperglucemia, diabetes mellitus y cetoacidosis diabética, edema cerebral, hipertrigliceridemia e hiperlipidemia, carcinoma de mama femenino, cáncer de endometrio, tromboflebitis, migraña, enfermedad arterial coronaria, obesidad, accidente cerebrovascular y trastornos cerebrovasculares.
- **Interacciones farmacológicas:** se identificaron 35 interacciones, de las cuales se listan las principales:
  - **Mayores:** estrógenos y anticonceptivos hormonales (etinilestradiol, estradiol, estrógenos conjugados, estrógenos esterificados, estrona, dietilestilbestrol, estramustina, noretisterona, drospirenona, etonogestrel), complejo coagulante anti-inhibidor, complejo de factor IX humano y carfilzomib.
  - **Moderadas:** alteplasa y anistreplasa.

  Las combinaciones con estrógenos y anticonceptivos son especialmente relevantes en una población de mujeres con trastornos menstruales, por el posible aumento del riesgo trombótico.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto aprobado.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos y la literatura disponible (dos revisiones narrativas) aborda el sangrado uterino, no la amenorrea. Además, el efecto antifibrinolítico del fármaco es opuesto al estado clínico que se pretende tratar, por lo que el puntaje alto del modelo parece un artefacto de proximidad en la red.

<!-- review:begin co-lic-20261105-tranexamic_acid-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el efecto antifibrinolítico del fármaco es opuesto al estado clínico que se pretende tratar, por lo que el puntaje alto del modelo parece un artefacto de proximidad en la red. A esto se suma que los cuatro registros sanitarios en Colombia están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-tranexamic_acid-1 -->

**Para avanzar se necesita:**
- Obtener el prospecto de INVIMA con advertencias y contraindicaciones oficiales (brecha bloqueante para el tamizaje de seguridad).
- Complementar los datos del mecanismo de acción desde DrugBank.
- Confirmar si existe una hipótesis clínica real para amenorrea o si la señal corresponde a otra indicación (p. ej., sangrado menstrual abundante).
- Revisar la indicación aprobada en los registros y la razón de su cancelación.
- Evaluar el riesgo trombótico y las interacciones con estrógenos y anticonceptivos antes de cualquier consideración clínica.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "A esto se suma que los cuatro registros sanitarios en Colombia están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Cyklokapron (tranexamic acid) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e89a7d9-4da4-42aa-b7f8-c602c24eefe5) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 13 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 3 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

