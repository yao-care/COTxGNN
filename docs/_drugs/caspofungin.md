---
layout: default
title: Caspofungin
parent: Solo Predicción del Modelo (L5)
nav_order: 140
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-23
description: "Caspofungin: nueva indicación predicha, Anomalía de la secreción de gastrina (nivel de evidencia L5). Indicación original: Caspofungina"
monitor_inn: "caspofungin"
predicted_indications: ["gastrin secretion abnormality"]
---

# Caspofungin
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

## Caspofungina: De Indicación Original (caspofungina, según registro INVIMA) a Anomalía de la Secreción de Gastrina
{: .text-alpha }

## Resumen en Una Frase

Caspofungina es un antifúngico de la clase de las equinocandinas; en el registro sanitario colombiano figura únicamente con el texto "CASPOFUNGIN" como indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **anomalía de la secreción de gastrina**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Caspofungina (el registro no detalla la indicación clínica) |
| Nueva Indicación Predicha | Anomalía de la secreción de gastrina |
| Puntaje de Predicción TxGNN | 0.9944 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 12 de 18) |
| Número de Registros Sanitarios | 18 (vigentes: 12) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según las secciones «Mechanism of Action» y «Microbiology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Caspofungin (traducción no oficial): «La caspofungina es un fármaco antifúngico de la clase de las equinocandinas. […] La caspofungina, una equinocandina, inhibe la síntesis del beta (1,3)-D-glucano, un componente esencial de la pared celular de las especies sensibles de Aspergillus y de Candida. El beta (1,3)-D-glucano no está presente en las células de los mamíferos.» Texto original en inglés: "Caspofungin is an echinocandin antifungal drug. […] Caspofungin, an echinocandin, inhibits the synthesis of beta (1,3)-D-glucan, an essential component of the cell wall of susceptible Aspergillus species and Candida species. Beta (1,3)-D-glucan is not present in mammalian cells." ([DailyMed: Cancidas (caspofungin acetate) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3bad23a6-09a6-4194-9182-093ed61bc71c), versión del 2024-10-11; consultado el 2026-11-19). Según el conocimiento general, caspofungina es una equinocandina que inhibe la enzima beta-(1,3)-D-glucano sintasa, necesaria para la pared celular de los hongos. Por eso se utiliza en infecciones fúngicas.

La secreción de gastrina depende de las células G, del pH gástrico y de señales vagales y peptídicas. Ninguno de estos elementos es una diana conocida de caspofungina. Por lo tanto, no se identifica un vínculo mecanístico establecido entre la indicación original y la nueva indicación.

El puntaje alto de TxGNN (0.9944) proviene solo de una predicción del modelo TxGNN (aprendizaje profundo), sin una justificación a nivel de vías biológicas. Cualquier relación sería especulativa (por ejemplo, un efecto indirecto por colonización fúngica gastrointestinal o un efecto fuera de diana), y los datos disponibles no la respaldan.

<!-- review:begin co-lt-20261225-caspofungin-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Caspofungin como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT05421858](https://clinicaltrials.gov/study/NCT05421858) | A Phase 3 Efficacy and Safety Study of Fosmanogepix for the Treatment of Adult Participants With Candidemia and/or Invasive Candidiasis. | Phase 3 | Recruiting | 450 | Cardiomet CEQUIN Foundation, Department of Nephrology · Hospital Alma Mater de Antioquia · Luz Castro de Gutierrez Medellin General Hospital, Research Center y 3 centro(s) más | 2024-12-11 – 2028-01-30 |
| [NCT03667690](https://clinicaltrials.gov/study/NCT03667690) | Study of Rezafungin Compared to Caspofungin in Subjects With Candidemia and/or Invasive Candidiasis | Phase 3 | Completed | 199 | CEQUIN Foundation Cardiomet · De La Costa Clinic Ltd. · University IPS - Leon XIII Clinic | 2018-10-07 – 2021-10-07 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-caspofungin-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20095165 | KAFUM 50 MG/VIAL | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | CASPOFUNGIN | Vigente |
| 20107146 | CASPONGYN® 50 MG | POLVO PARA SOLUCIÓN INYECTABLE | CASPOFUNGIN | Vigente |
| 20121784 | ESTASIN® 50 | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CASPOFUNGIN | Vigente |
| 20121786 | ESTASIN® 70 | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | CASPOFUNGIN | Vigente |
| 20134349 | CASPOFUNGINA POLVO LIOFILIZADO PARA SOLUCION INYECTABLE 50 MG | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | CASPOFUNGIN | Vigente |

Se muestran 5 de 18 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-caspofungin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Caspofungin los datos contienen 18 registro(s): 12 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 7 |
| Forma farmacéutica | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | 3 |
| Forma farmacéutica | POLVO PARA SOLUCIÓN INYECTABLE | 2 |
| Titular del registro | CIPLA LTD | 2 |
| Titular del registro | XINETIX PHARMA S.A.S. | 2 |
| Titular del registro | DR. REDDYS LABORATORIES LIMITED | 1 |
| Titular del registro | PROCAPS S.A. | 1 |
| Titular del registro | AVALON PHARMACEUTICAL S.A | 1 |
| Titular del registro | GALENICUM HEALTH COLOMBIA S.A.S. | 1 |
| Titular del registro | otros 4 valor(es) | 4 |
| Descripción ATC | CASPOFUNGIN | 12 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 12 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-caspofungin-1 -->

## Consideraciones de Seguridad

- **Enfermedades asociadas a contraindicación en el grafo de conocimiento** (relaciones fármaco-enfermedad del grafo PrimeKG, no texto del prospecto): enfermedad hepática, enfermedad de la vesícula biliar y deficiencia de potasio.
- **Interacciones farmacológicas**: se identificaron 81 interacciones potenciales. Las principales:
  - **Mayor**: dexametasona.
  - **Moderada**: naltrexona.
  - **Nivel no clasificado**: entre otras, calcitriol, pantoprazol, doxiciclina, morfina, omeprazol, lansoprazol, vancomicina, sucralfato, lactulosa, prednisona, simvastatina, nistatina, epinefrina, anfotericina B, hidrocortisona, manitol, cloruro de potasio y prednisolona.

Para advertencias y contraindicaciones del prospecto, consultar el prospecto del producto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (L5), sin ensayos clínicos ni literatura, y no existe un vínculo mecanístico plausible entre la inhibición de la glucano sintasa fúngica y la secreción de gastrina.

<!-- review:begin co-lic-20261105-caspofungin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa únicamente en el modelo (L5), sin ensayos clínicos ni literatura, y no existe un vínculo mecanístico plausible entre la inhibición de la glucano sintasa fúngica y la secreción de gastrina. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-caspofungin-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción desde DrugBank y análisis de posibles vías que conecten caspofungina con la regulación de la gastrina.
- Revisión sistemática de literatura y de registros de ensayos para identificar cualquier evidencia preclínica o clínica.
- Obtención y análisis del prospecto de INVIMA (advertencias y contraindicaciones), pendiente para el tamizaje de seguridad.
- Evaluación de la compatibilidad de la vía de administración (caspofungina es inyectable) con la nueva indicación.
- Aclarar la situación regulatoria en Colombia.

<!-- review:begin co-lic-20261105-caspofungin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria en Colombia, dado que no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-caspofungin-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Cancidas (caspofungin acetate) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3bad23a6-09a6-4194-9182-093ed61bc71c) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 12 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

