---
layout: default
title: Ceftriaxona
parent: Solo Predicción del Modelo (L5)
nav_order: 168
evidence_level: L5
indication_count: 5
drugbank_id: DB01212
monitor_inn: "Ceftriaxone"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "chronic otitis media"]
last_modified_at: 2026-12-22
description: "Ceftriaxona: nueva indicación predicha, Hiperamilasemia (hyperamylasemia) (nivel de evidencia L5). Indicación original: CEFTRIAXONA"
---

# Ceftriaxona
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

## Ceftriaxona: Hiperamilasemia (hyperamylasemia)
{: .text-alpha }

## Resumen en Una Frase

Ceftriaxona es un antibiótico inyectable con numerosos registros sanitarios vigentes en Colombia.
El modelo TxGNN predice que podría ser efectivo para **Hiperamilasemia (hyperamylasemia)**,
pero actualmente no hay ensayos clínicos registrados y solo **3 publicaciones** aparecen en los datos compilados, ninguna de las cuales estudia directamente el tratamiento de esta condición con ceftriaxona.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CEFTRIAXONA |
| Nueva Indicación Predicha | Hiperamilasemia (hyperamylasemia) |
| Puntaje de Predicción TxGNN | 0.9939 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 6 de 11) |
| Número de Registros Sanitarios | 11 (vigentes: 6) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ceftriaxona (traducción no oficial): «La ceftriaxona es un fármaco antibacteriano. […] La ceftriaxona es un agente bactericida que actúa mediante la inhibición de la síntesis de la pared celular bacteriana. La ceftriaxona tiene actividad en presencia de algunas betalactamasas, tanto penicilinasas como cefalosporinasas, de bacterias gramnegativas y grampositivas.» Texto original en inglés: "Ceftriaxone is an antibacterial drug. […] Ceftriaxone is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Ceftriaxone has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467), versión del 2022-01-13; consultado el 2026-12-21). Por conocimiento general, ceftriaxona es una cefalosporina de tercera generación que actúa contra bacterias; no existe, con los datos disponibles, un vínculo mecanístico demostrado con la hiperamilasemia.

La hiperamilasemia es una elevación de la amilasa en sangre. Los datos compilados no incluyen un análisis de similitud entre la indicación original y esta nueva indicación, por lo que la predicción debe considerarse una hipótesis del modelo y no una conclusión respaldada por estudios.

Una posible conexión indirecta es el contexto biliar y pancreático: un estudio describe el uso preventivo de ceftriaxona tras papilosfinterotomía endoscópica, procedimiento en el que puede haber elevación de enzimas pancreáticas. Esta relación no está confirmada por los datos y debe verificarse.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [10458061](https://pubmed.ncbi.nlm.nih.gov/10458061/) | 1999 | Estudio comparativo (30 pacientes con ceftriaxona 1 g preventiva vs. 30 sin antibiótico) | Bratislavske lekarske listy | Evalúa el efecto profiláctico de ceftriaxona tras papilosfinterotomía endoscópica; las bacterias biliares halladas (Pseudomonas aeruginosa y E. coli) fueron sensibles a ceftriaxona. No se centra en la hiperamilasemia. |
| [7522351](https://pubmed.ncbi.nlm.nih.gov/7522351/) | 1994 | Estudio clínico | Southern Medical Journal | Describe hiperamilasemia de origen pancreático sin pancreatitis en pacientes con hemorragia intracraneal (38 pacientes). No involucra ceftriaxona. |
| [36263834](https://pubmed.ncbi.nlm.nih.gov/36263834/) | 2023 | Reporte de caso | Revista Española de Enfermedades Digestivas | Síndrome de Weil con hemorragia digestiva alta. No evalúa ceftriaxona para hiperamilasemia. |

<!-- review:begin co-lt-20261225-ceftriaxona-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ceftriaxona como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | Universidad de La Sabana | 2016-04-11 – 2029-02 |
| [NCT00431678](https://clinicaltrials.gov/study/NCT00431678) | Efficacy and Safety of Sequential IV/PO Moxifloxacin in Comparison to IV Levofloxacin Plus IV Ceftriaxone Followed by PO Levofloxacin, in the Treatmen… | Phase 3 | Completed | 738 | Bogotá · Bucaramanga | 2004-01 – 2005-07 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ceftriaxona-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19914040 | AXTAR®1G POLVO ESTERIL PARA INYECCION | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFTRIAXONA | Vigente |
| 19919587 | CEFTRIAXONA PARA INYECCION1000 MG | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFTRIAXONA | Vigente |
| 20028604 | CEFTRIDELT® | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFTRIAXONA | Vigente |
| 20166360 | CEFTRIAXONA 1.0 G POLVO LIOFILIZADO PARA RECONSTITUIR | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFTRIAXONA | Vigente |
| 20208606 | CEFTRIAXONA PARA INYECCIÓN 1 G | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CEFTRIAXONA | Vigente |

Se muestran 5 de 11 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

El detalle de los registros sanitarios lo incorpora el programa del sitio.

<!-- review:begin co-lf-20261225-ceftriaxona-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ceftriaxona los datos contienen 11 registro(s): 6 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | 5 |
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | GRUPO UNIPHARM S.A. Y/O LABORATORIOS UNI S.A. | 1 |
| Titular del registro | AUROBINDO PHARMA LTD | 1 |
| Titular del registro | LABORATORIOS DELTA S.A.S. | 1 |
| Titular del registro | PROCLIN PHARMA S.A. | 1 |
| Titular del registro | SETAA PHARMA S.A.S. | 1 |
| Titular del registro | VITALIS S.A.C.I. | 1 |
| Descripción ATC | CEFTRIAXONA | 6 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 6 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ceftriaxona-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo: no hay ensayos clínicos y ninguna de las publicaciones identificadas estudia directamente ceftriaxona para tratar la hiperamilasemia, por lo que el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y de un posible vínculo mecanístico con la hiperamilasemia
- Estudios clínicos u observacionales que evalúen directamente ceftriaxona en esta condición
- Información de seguridad del prospecto (advertencias y contraindicaciones) aún no disponible en los datos compilados
- Revisión de si la elevación de amilasa es un efecto adverso o un hallazgo clínico asociado al uso de ceftriaxona, y no un objetivo terapéutico

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 6 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

