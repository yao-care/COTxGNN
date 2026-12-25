---
layout: default
title: Carfilzomib
parent: Solo Predicción del Modelo (L5)
nav_order: 138
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-25
monitor_inn: "CARFILZOMIB"
predicted_indications: ["CMM7", "pediatric leptomeningeal melanoma", "epithelioid cell uveal melanoma", "vulvar melanoma (disease)", "melanoma"]
description: "Carfilzomib: nueva indicación predicha, CMM7 (nivel de evidencia L5). Indicación original: CARFILZOMIB"
---

# Carfilzomib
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

## Carfilzomib: CMM7
{: .text-alpha }

## Resumen en Una Frase

Carfilzomib es un inhibidor del proteasoma que cuenta con registros sanitarios en Colombia, aunque el texto de indicación registrado solo repite el nombre del fármaco, por lo que no se dispone de una indicación original descrita.
El modelo TxGNN predice que podría ser efectivo para **CMM7** (un subtipo o locus de susceptibilidad de melanoma maligno cutáneo), con un puntaje de 0.9937.
Actualmente hay **0 ensayos clínicos** y **0 publicaciones** directamente asociados a esta predicción, por lo que se trata de una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CARFILZOMIB |
| Nueva Indicación Predicha | CMM7 |
| Puntaje de Predicción TxGNN | 0.9937 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 7 de 8) |
| Número de Registros Sanitarios | 8 (vigentes: 7) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Carfilzomib (traducción no oficial): «Carfilzomib es un inhibidor del proteasoma de tipo tetrapéptido epoxicetona que se une de forma irreversible a los sitios activos que contienen treonina N-terminal del proteasoma 20S, la partícula central proteolítica del proteasoma 26S. In vitro, carfilzomib mostró actividad antiproliferativa y proapoptótica en células de tumores sólidos y hematológicos.» Texto original en inglés: "Carfilzomib is a tetrapeptide epoxyketone proteasome inhibitor that irreversibly binds to the N-terminal threonine-containing active sites of the 20S proteasome, the proteolytic core particle within the 26S proteasome. Carfilzomib had antiproliferative and proapoptotic activities in vitro in solid and hematologic tumor cells." ([DailyMed: Kyprolis (carfilzomib) prescribing information, Onyx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea66eb30-e665-4693-99a1-a9d3b4bbe2d6), versión del 2025-06-18; consultado el 2026-11-19). Según la información conocida, carfilzomib es un inhibidor irreversible de la actividad tipo quimotripsina del proteasoma 20S, usado en oncología (principalmente mieloma múltiple). Al bloquear el proteasoma se acumulan proteínas mal plegadas y reguladoras, lo que genera estrés del retículo endoplásmico y apoptosis.

CMM7 parece corresponder a un subtipo o locus de susceptibilidad de melanoma maligno cutáneo. Un vínculo plausible es que la inhibición del proteasoma cause estrés proteotóxico y muerte celular en las células de melanoma. Sin embargo, esta relación se infiere del contexto general del melanoma y no está respaldada por datos directos sobre CMM7.

Es importante señalar que la similitud entre la indicación original y la nueva no pudo evaluarse con los datos disponibles.

Otras predicciones de alto puntaje para este fármaco también corresponden a melanomas, con diferentes limitaciones:
- **Melanoma leptomeníngeo pediátrico** (0.9930): se espera una mala penetración de carfilzomib a través de la barrera hematoencefálica, además de preocupaciones adicionales de seguridad en población pediátrica.
- **Melanoma uveal de células epitelioides** (0.9923): es biológicamente distinto del melanoma cutáneo (dependiente de GNAQ/GNA11), por lo que los datos cutáneos no son extrapolables directamente.
- **Melanoma vulvar** (0.9919): el melanoma mucoso difiere genéticamente del cutáneo y la extrapolación no está validada.
- **Melanoma** en general (0.9903, nivel L4): existe respaldo preclínico (ver abajo).

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Para CMM7 no hay literatura disponible. Como referencia contextual, para la indicación más amplia de **melanoma** se identificaron los siguientes estudios, todos preclínicos o computacionales:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33671902](https://pubmed.ncbi.nlm.nih.gov/33671902/) | 2021 | Estudio preclínico in vitro | Biology | Carfilzomib combinado con bortezomib aumenta la muerte celular apoptótica en células de melanoma B16-F1, con activación de caspasas 3, 8, 9 y 12 |
| [36134605](https://pubmed.ncbi.nlm.nih.gov/36134605/) | 2023 | Estudio computacional | J Biomol Struct Dyn | Acoplamiento molecular y simulaciones para reposicionar fármacos contra dianas de cinasas en varios cánceres, incluido el melanoma |
| [31540997](https://pubmed.ncbi.nlm.nih.gov/31540997/) | 2019 | Estudio mecanístico preclínico | Mol Cancer Res | El gen AIRAP-L (ZFAND2A) regula la supervivencia celular en melanoma humano, con participación de la ligasa E3 cIAP2 |
| [27016342](https://pubmed.ncbi.nlm.nih.gov/27016342/) | 2016 | Estudio mecanístico preclínico | Matrix Biol | Bortezomib y carfilzomib activan NF-κB e inducen la expresión de heparanasa, asociada a un fenotipo tumoral más agresivo |

Los tres últimos estudios ofrecen solo apoyo indirecto o contextual. El último, de hecho, sugiere un posible efecto no deseado de los inhibidores del proteasoma.

<!-- review:begin co-lic-20261105-carfilzomib-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los cuatro registros se encuentran cancelados; actualmente no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-carfilzomib-1 -->

---

<!-- review:begin co-lt-20261225-carfilzomib-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Carfilzomib como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT05552976](https://clinicaltrials.gov/study/NCT05552976) | A Study to Evaluate Mezigdomide in Combination With Carfilzomib and Dexamethasone (MeziKD) Versus Carfilzomib and Dexamethasone (Kd) in Participants W… | Phase 3 | Active Not Recruiting | 606 | Local Institution - 0153 · Local Institution - 0156 · Local Institution - 0154 y 2 centro(s) más | 2023-01-10 – 2029-07-25 |
| [NCT02303821](https://clinicaltrials.gov/study/NCT02303821) | Study of Carfilzomib in Combination With Induction Chemotherapy in Children With Relapsed or Refractory Acute Lymphoblastic Leukemia | Phase 1 | Completed | 141 | Sociedad de Oncologia y Hematologia del Cesar · Clinica Imbanaco S.A.S | 2015-02-16 – 2024-06-28 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-carfilzomib-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20087826 | KYPROLIS® | POLVO LIOFILIZADO | CARFILZOMIB | Vigente |
| 20171879 | XAFILRED 60 MG/VIAL | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CARFILZOMIB | Vigente |
| 20228189 | ALCAF ELEA® 60MGPOLVO LIOFILIZADO | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | CARFILZOMIB | Vigente |
| 20243309 | CARPRIN® 60 MG/VIAL. POLVO LIOFILIZADO PARA INYECCIÓN | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | CARFILZOMIB | Vigente |
| 20252729 | GLENCARFIL® | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | CARFILZOMIB | Vigente |

Se muestran 5 de 8 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor del proteasoma) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto (en la práctica clínica se describen trombocitopenia y neutropenia) |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal, electrolitos |
| Protección en Manejo | Seguir las regulaciones de manejo de fármacos citotóxicos/antineoplásicos |

---

<!-- review:begin co-lf-20261225-carfilzomib-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Carfilzomib los datos contienen 8 registro(s): 7 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 3 |
| Forma farmacéutica | POLVO LIOFILIZADO | 2 |
| Forma farmacéutica | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | 2 |
| Titular del registro | AMGEN INC. | 1 |
| Titular del registro | DR REDDY´S LABORATORIES LIMITED | 1 |
| Titular del registro | LABORATORIO ELEA COLOMBIA S.A.S | 1 |
| Titular del registro | MSN LABORATORIES PRIVATE LIMITED | 1 |
| Titular del registro | GLENMARK PHARMACEUTICALS COLOMBIA S.A.S. | 1 |
| Titular del registro | EUGIA PHARMA SPECIALITIES LIMITED | 1 |
| Titular del registro | otros 1 valor(es) | 1 |
| Descripción ATC | CARFILZOMIB | 7 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 7 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-carfilzomib-1 -->

## Consideraciones de Seguridad

**Interacciones Farmacológicas:** se identificaron 100 interacciones en total (fuente: DDInter). Entre las de nivel **Mayor** destacan:
- Esteroides anabolizantes: oxandrolona, oximetolona, estanozolol
- Deferiprona
- Samario (153Sm) lexidronam
- Factores de coagulación y hemostáticos: factor antihemofílico recombinante, ácido aminocaproico, factor de von Willebrand, factor VIIa recombinante, factor X humano, inhibidor de C1-esterasa humano, conestat alfa
- Avatrombopag

Entre las de nivel **Moderado** se incluyen metronidazol, tinidazol, naltrexona, rosuvastatina, simvastatina, palifermina y cloruro de estroncio Sr-89.

No se dispone de advertencias ni contraindicaciones del prospecto en los datos compilados; consultar el prospecto para esa información.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción de CMM7 se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura directa. Además, faltan datos de seguridad y mecanismo.

<!-- review:begin co-lic-20261105-carfilzomib-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, los registros sanitarios en Colombia están cancelados y faltan datos de seguridad y mecanismo." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-carfilzomib-2 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto (advertencias y contraindicaciones), un faltante que bloquea el tamizaje de seguridad
- Completar los datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Aclarar qué es CMM7 y su relación con el melanoma cutáneo
- Generar evidencia preclínica específica (líneas celulares, modelos in vivo) y valorar la indicación más amplia de melanoma (L4) como pregunta de investigación
- Aclarar la situación regulatoria y la disponibilidad del producto en Colombia, dado que está comercializado y cuenta con 7 registros vigentes

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los cuatro registros se encuentran cancelados; actualmente no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "los registros sanitarios en Colombia están cancelados y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-12 | Número de registros vigentes: 4 → 7 | Ya no aparece tras una corrección del programa (2026-11-24: el número de registros sanitarios de esta frase lo actualiza ahora un programa según los datos del INVIMA (scripts/rewrite_license_counts.py), por lo que esta corrección puntual ya no se muestra; antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Kyprolis (carfilzomib) prescribing information, Onyx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea66eb30-e665-4693-99a1-a9d3b4bbe2d6) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 7 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

