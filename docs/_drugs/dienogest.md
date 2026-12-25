---
layout: default
title: Dienogest
parent: Solo Predicción del Modelo (L5)
nav_order: 220
evidence_level: L5
indication_count: 10
drugbank_id: DB09123
last_modified_at: 2026-12-23
description: "Dienogest: nueva indicación predicha, Amenorrea (nivel de evidencia L5). Indicación original: Dienogest y Etinilestradiol"
monitor_inn: "DIENOGEST"
predicted_indications: ["amenorrhea (disease)", "primary ovarian failure", "breast fibrocystic disease", "isolated growth hormone deficiency", "symptomatic form of fragile X syndrome in female carrier", "blepharophimosis-epicanthus inversus-ptosis", "hypogonadotropic hypogonadism with or without anosmia", "partial trisomy/tetrasomy of the short arm of chromosome 5", "blepharophimosis-epicanthus inversus-ptosis due to 3q23 rearrangement syndrome", "partial trisomy/tetrasomy of the short arm of chromosome 18"]
---

# Dienogest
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

## Dienogest: De Dienogest y Etinilestradiol a Amenorrea
{: .text-alpha }

## Resumen en Una Frase

Dienogest es un progestágeno que, según el registro sanitario de INVIMA, figuraba con la indicación "Dienogest y Etinilestradiol" (anticoncepción hormonal combinada). El modelo TxGNN predice que podría ser efectivo para **amenorrea**, pero no hay ensayos clínicos registrados y solo se dispone de **7 publicaciones** de apoyo indirecto, por lo que esta predicción debe considerarse una pregunta de investigación y no una indicación terapéutica.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Dienogest y Etinilestradiol |
| Nueva Indicación Predicha | Amenorrea |
| Puntaje de Predicción TxGNN | 0.9971 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 17) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Dienogest es (traducción no oficial): «Desconocido». Texto original en inglés: "Unknown" ([ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, dienogest es un progestágeno de cuarta generación con actividad antiovulatoria y supresora del endometrio. Reduce la producción ovárica de estradiol y provoca atrofia endometrial.

Aquí hay un punto importante: la amenorrea es un **efecto farmacológico esperado** de dienogest, sobre todo en el tratamiento de la endometriosis, y no una enfermedad que el fármaco cure. En la amenorrea hipoestrogénica o anovulatoria, un progestágeno solo podría usarse para provocar sangrado por deprivación o proteger el endometrio, lo cual no trata la causa de fondo.

Por lo tanto, el puntaje alto de TxGNN probablemente refleja una asociación entre dienogest y los cambios en el patrón menstrual, y no una relación terapéutica real. La relación con la indicación original (anticoncepción hormonal) es de tipo farmacodinámico, pero no demuestra beneficio clínico en amenorrea como enfermedad.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [39090694](https://pubmed.ncbi.nlm.nih.gov/39090694/) | 2024 | Revisión sistemática/Metaanálisis | BMC Pharmacol Toxicol | Resume los eventos adversos de dienogest en endometriosis y adenomiosis, y su prevalencia durante el tratamiento |
| [29161960](https://pubmed.ncbi.nlm.nih.gov/29161960/) | 2018 | Estudio de cohorte retrospectivo | Reprod Sci | 514 mujeres con endometrioma ovárico tratadas con dienogest 2 mg; evalúa eficacia, seguridad y recurrencia a largo plazo (>12 meses) |
| [34405378](https://pubmed.ncbi.nlm.nih.gov/34405378/) | 2022 | Revisión | Rev Endocr Metab Disord | Base endocrina de los tratamientos hormonales de la endometriosis (dependencia de estrógenos y resistencia a progesterona) |
| [41329046](https://pubmed.ncbi.nlm.nih.gov/41329046/) | 2026 | Estudio clínico/mecanístico | Eur J Contracept Reprod Health Care | Dienogest 2 mg en endometriosis; los tratamientos hormonales buscan inducir amenorrea y un ambiente hipoestrogénico |
| [40543564](https://pubmed.ncbi.nlm.nih.gov/40543564/) | 2025 | Revisión/Imagen | J Pediatr Adolesc Gynecol | Visualización avanzada (3D/RV) en anomalías müllerianas obstructivas; relación solo indirecta |
| [34918698](https://pubmed.ncbi.nlm.nih.gov/34918698/) | 2021 | Reporte de caso | Medicine | Tumor de células de la granulosa ovárica en paciente con síndrome de ovario poliquístico; relación solo indirecta |
| [42438810](https://pubmed.ncbi.nlm.nih.gov/42438810/) | 2026 | Reporte de caso | JCEM Case Reports | Hiperparatiroidismo primario que se manifestó tras iniciar dienogest 0.5 mg dos veces al día por menorragia |

Ninguna de estas publicaciones demuestra que dienogest trate la amenorrea como enfermedad.

---

<!-- review:begin co-lt-20261225-dienogest-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Dienogest como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02599077](https://clinicaltrials.gov/study/NCT02599077) | Impact vs. Dienogest: A Combined Oral Contraceptive in the Size of Endometriomas | Phase 2/3 | Suspended | 50 | Fundación Santa Fe de Bogota | 2015-11 – 2018-11 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-dienogest-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20001058 | BELLAFACE® | TABLETA CUBIERTA CON PELICULA | DIENOGEST Y ETINILESTRADIOL | Vigente |
| 20005233 | GIANDA® TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | DIENOGEST Y ETINILESTRADIOL | Vigente |
| 20005723 | QLAIRA | TABLETA | DIENOGEST Y ESTRADIOL | Vigente |
| 20016014 | YAEL® | TABLETA RECUBIERTA | DIENOGEST Y ETINILESTRADIOL | Vigente |
| 20018592 | VISANNE® | TABLETA | DIENOGEST | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-dienogest-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Dienogest los datos contienen 20 registro(s): 17 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 8 |
| Forma farmacéutica | TABLETA | 5 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 2 |
| Forma farmacéutica | COMPRIMIDO | 2 |
| Titular del registro | LABORATORIO FRANCO COLOMBIANO - LAFRANCOL S.A.S. | 4 |
| Titular del registro | BAYER A.G. | 2 |
| Titular del registro | EXELTIS S.A.S | 2 |
| Titular del registro | EXELTIS S. A.S. | 2 |
| Titular del registro | GRÜNENTHAL COLOMBIANA S.A. | 1 |
| Titular del registro | PROCAPS S.A. | 1 |
| Titular del registro | otros 5 valor(es) | 5 |
| Descripción ATC | DIENOGEST | 7 |
| Descripción ATC | DIENOGEST Y ETINILESTRADIOL | 6 |
| Descripción ATC | DIENOGEST Y ESTRADIOL | 2 |
| Descripción ATC | DIENOGEST Y ESTROGENO | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 17 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-dienogest-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (relaciones fármaco-enfermedad de TxGNN, no texto de prospecto): hipertensión, epilepsia, trastornos de ansiedad y neuróticos, distimia, porfiria, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, hipotiroidismo, lupus eritematoso sistémico, asma, diabetes mellitus y cetoacidosis diabética, hipertrigliceridemia, hipercalcemia y nefrocalcinosis, trastornos del metabolismo del fósforo, carcinoma de mama femenino y tromboflebitis.
- **Interacciones farmacológicas**: se identificaron 37 interacciones. Entre las de nivel **mayor** figuran sugammadex, griseofulvina, bexaroteno, brigatinib, dabrafenib y encorafenib. Entre las de nivel **moderado** se incluyen linaclotida, metreleptina, prucaloprida, miltefosina, adalimumab, alefacept, anakinra, asparaginasa, canakinumab, certolizumab pegol, cladribina, emapalumab y enasidenib. Con etanol la interacción es de nivel menor.
- **Reporte de caso relevante**: un caso de hiperparatiroidismo primario que se hizo evidente tras el uso de dienogest sugiere vigilar el metabolismo del calcio.

No se dispone del texto de advertencias y contraindicaciones del prospecto de INVIMA; consultarlo antes de cualquier avance.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La amenorrea es un efecto esperado de dienogest y no una enfermedad tratable con él; no existen ensayos clínicos y la literatura es solo indirecta (nivel L4).

<!-- review:begin co-lic-20261105-dienogest-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La amenorrea es un efecto esperado de dienogest y no una enfermedad tratable con él; no existen ensayos clínicos y la literatura es solo indirecta (nivel L4). Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dienogest-1 -->

**Para avanzar se necesita:**
- Replantear la pregunta: definir si el interés real es el manejo del sangrado o la endometriosis, indicaciones donde la evidencia de dienogest es más sólida
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones)
- Complementar los datos del mecanismo de acción desde DrugBank
- Evaluar la situación regulatoria actual en Colombia
- Definir un plan de seguridad que tenga en cuenta las contraindicaciones del grafo de conocimiento y las interacciones de nivel mayor

<!-- review:begin co-lic-20261105-dienogest-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar la situación regulatoria actual en Colombia, dado que no hay registro vigente" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dienogest-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registro vigente" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 17 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

