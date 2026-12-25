---
layout: default
title: Dasatinib
parent: Evidencia Alta (L1-L2)
nav_order: 197
evidence_level: L2
indication_count: 9
last_modified_at: 2026-11-25
description: "Dasatinib: nueva indicación predicha, Sarcoma de Ewing (nivel de evidencia L2). Indicación original: DASATINIB"
monitor_inn: "DASATINIB"
predicted_indications: ["Ewing sarcoma", "liposarcoma", "fibromatosis, gingival", "dermatofibrosarcoma protuberans", "ovarian myxoid liposarcoma", "ganglioneuroblastoma (disease)", "vertebral anomalies and variable endocrine and T-cell dysfunction", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung"]
---

# Dasatinib
{: .fs-9 }

Nivel de evidencia: **L2** | Indicaciones predichas: **9** 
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

## Dasatinib: De Indicación Original (sin texto descriptivo en el registro) a Sarcoma de Ewing
{: .text-alpha }

## Resumen en Una Frase

Dasatinib es un inhibidor oral de tirosina cinasas (BCR-ABL y familia SRC) con registros sanitarios en Colombia, aunque el texto de indicación registrado solo repite el nombre del principio activo.
El modelo TxGNN predice que podría ser efectivo para **Sarcoma de Ewing**, con **2 ensayos clínicos** y **10 publicaciones** que actualmente respaldan esta dirección, de los cuales ninguno demuestra eficacia específica en esta enfermedad.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | DASATINIB (el registro no detalla una indicación específica) |
| Nueva Indicación Predicha | Sarcoma de Ewing |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L2 según la clasificación de los datos compilados; sin embargo, los ensayos son un ensayo de Fase 2 en sarcomas mixtos y un ensayo de Fase 1/2 terminado con 7 pacientes, por lo que la evidencia específica para Ewing es débil y se interpreta con cautela |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 16 de 16) |
| Número de Registros Sanitarios | 16 (vigentes: 16) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Dasatinib (traducción no oficial): «El dasatinib, a concentraciones nanomolares, inhibe las siguientes cinasas: BCR-ABL, familia SRC (SRC, LCK, YES, FYN), c-KIT, EPHA2 y PDGFRβ. Según estudios de modelización, se prevé que el dasatinib se una a múltiples conformaciones de la cinasa ABL.» Texto original en inglés: "Dasatinib, at nanomolar concentrations, inhibits the following kinases: BCR-ABL, SRC family (SRC, LCK, YES, FYN), c-KIT, EPHA2, and PDGFRβ. Based on modeling studies, dasatinib is predicted to bind to multiple conformations of the ABL kinase." ([DailyMed: Sprycel (dasatinib) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4764f37b-c9e6-4ede-bcc2-8a03b7c521df), versión del 2026-10-16; consultado el 2026-11-19). Según la información conocida, dasatinib es un inhibidor multicinasa que bloquea BCR-ABL y las cinasas de la familia SRC, además de c-KIT y PDGFR. Su eficacia está comprobada en leucemia mieloide crónica y en leucemia linfoblástica aguda Ph+.

En el sarcoma de Ewing, estudios preclínicos indican que la señalización Src/FAK impulsa la invasión, la migración y la formación de invadopodios. Dasatinib mostró actividad antiproliferativa y antimigratoria en líneas celulares de sarcoma de Ewing in vitro. Esto aporta un vínculo mecanístico plausible entre su acción sobre SRC y esta neoplasia.

Sin embargo, la plausibilidad biológica no ha sido confirmada en clínica. Una revisión de 2022 señala que dasatinib fracasó como agente único en el ensayo de Fase 2 en sarcomas avanzados, en los subtipos Ewing y rabdomiosarcoma. Las líneas de investigación actuales exploran combinaciones (por ejemplo, el esquema RIST: rapamicina, irinotecán, dasatinib y temozolomida).

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00464620](https://clinicaltrials.gov/study/NCT00464620) | Fase 2 | Completado | 366 | Respuesta y supervivencia libre de progresión a 6 meses con dasatinib en sarcomas avanzados; población mixta, sin eficacia específica en Ewing establecida |
| [NCT00788125](https://clinicaltrials.gov/study/NCT00788125) | Fase 1/2 | Terminado | 7 | Dasatinib con ifosfamida, carboplatino y etopósido en población pediátrica; terminado con solo 7 pacientes, aporta información mínima |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [35655525](https://pubmed.ncbi.nlm.nih.gov/35655525/) | 2022 | Revisión | Sarcoma | Dasatinib como agente único falló en Ewing y rabdomiosarcoma en el ensayo de Fase 2; se discute el blanco del complejo FAK-Src |
| [26170970](https://pubmed.ncbi.nlm.nih.gov/26170970/) | 2015 | Revisión | Oncology Letters | Importancia de la señalización Src en sarcomas y su viabilidad como blanco terapéutico |
| [42804591](https://pubmed.ncbi.nlm.nih.gov/42804591/) | 2026 | Serie de casos | J Pediatr Hematol Oncol | Experiencia descriptiva de un centro con el régimen RIST (incluye dasatinib) en sarcoma de Ewing recaído |
| [18202781](https://pubmed.ncbi.nlm.nih.gov/18202781/) | 2008 | In vitro | Oncology Reports | Actividad antiproliferativa y antimigratoria de dasatinib en líneas de neuroblastoma y sarcoma de Ewing |
| [17363602](https://pubmed.ncbi.nlm.nih.gov/17363602/) | 2007 | In vitro | Cancer Research | Dasatinib inhibe migración e invasión en líneas de sarcoma e induce apoptosis en sarcomas óseos dependientes de SRC |
| [27566104](https://pubmed.ncbi.nlm.nih.gov/27566104/) | 2016 | In vitro | Neoplasia | El estrés microambiental activa invadopodios y migración dependientes de Src en sarcoma de Ewing |
| [31521948](https://pubmed.ncbi.nlm.nih.gov/31521948/) | 2019 | In vitro | Neoplasia | Cooperación entre tenascina C y Src en la formación de invadopodios en sarcoma de Ewing |

---

<!-- review:begin co-lt-20261225-dasatinib-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Dasatinib como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT05944783](https://clinicaltrials.gov/study/NCT05944783) | Bioequivalence Studies of Dasatinib 100 Mg | Phase 4 | Not Yet Recruiting | 46 | CAIMED | 2025-09-01 – 2026-04-30 |
| [NCT00481247](https://clinicaltrials.gov/study/NCT00481247) | A Phase III Study of Dasatinib vs Imatinib in Patients With Newly Diagnosed Chronic Phase Chronic Myeloid Leukemia | Phase 3 | Completed | 547 | Local Institution | 2007-09 – 2015-12 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-dasatinib-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19980917 | SPRYCEL® 70 MG TABLETA RECUBIERTA | TABLETA RECUBIERTA | DASATINIB | Vigente |
| 19980918 | SPRYCEL® 50 MGTABLETA RECUBIERTA | TABLETA RECUBIERTA | DASATINIB | Vigente |
| 19980919 | SPRYCEL® 20 MG TABLETA RECUBIERTA | TABLETA RECUBIERTA | DASATINIB | Vigente |
| 20002502 | SPRYCEL ® 100 MG TABLETA RECUBIERTA | TABLETA RECUBIERTA | DASATINIB | Vigente |
| 20034231 | SPRYCEL ® 140 MG TABLETA RECUBIERTA | TABLETA RECUBIERTA | DASATINIB | Vigente |

Se muestran 5 de 16 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de tirosina cinasas multiobjetivo) |
| Riesgo de Mielosupresión | Alto: los datos de seguridad del grafo de conocimiento asocian el fármaco con trombocitopenia, neutropenia, agranulocitosis y anemia |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función hepática, electrocardiograma (intervalo QT), electrolitos y vigilancia de derrame pleural/pericárdico |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

<!-- review:begin co-lf-20261225-dasatinib-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Dasatinib los datos contienen 16 registro(s): 16 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 15 |
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | BRISTOL MYERS SQUIBB DE COLOMBIA S.A | 5 |
| Titular del registro | LABORATORIOS STEIN S.A | 4 |
| Titular del registro | LABORATORIO LKM S.A. | 3 |
| Titular del registro | DR. REDDY´SLABORATORIES LIMITED | 3 |
| Titular del registro | ASOFARMA SAI Y C | 1 |
| Descripción ATC | DASATINIB | 16 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 16 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-dasatinib-1 -->

## Consideraciones de Seguridad

No se dispone de texto de prospecto en los datos compilados. A continuación se presentan las señales de seguridad disponibles.

- **Enfermedades asociadas a contraindicación (según el grafo de conocimiento TxGNN/PrimeKG, no texto de etiqueta):**
  - Cardiovasculares: síndrome de QT largo (incluido el familiar), torsades de pointes, insuficiencia cardíaca congestiva, infarto de miocardio, trombosis coronaria, derrame pericárdico y hemopericardio.
  - Hematológicas: trombocitopenia, neutropenia, agranulocitosis, anemia (incluida la macrocítica) y hemoglobinopatía.
  - Digestivas y hepáticas: enfermedad hepática, enfermedad de la vesícula biliar y úlcera péptica activa.
  - Neurológicas: hemorragia intracerebral.
- **Interacciones farmacológicas (100 registradas; se muestran las principales):**
  - Gravedad mayor: famotidina, ranitidina, cimetidina, rabeprazol, omeprazol (los antiácidos y supresores de ácido pueden reducir la absorción de dasatinib), dexametasona, ácido acetilsalicílico y claritromicina.
  - Gravedad moderada: hidrocortisona, budesonida, loperamida, aprepitant, bisacodilo, óxido de magnesio, hidróxido de aluminio, carbonato de calcio, saxagliptina, aceite de ricino y polietilenglicol.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Existe un vínculo mecanístico plausible (inhibición de SRC) y apoyo preclínico en sarcoma de Ewing, pero la evidencia clínica es débil: un ensayo de Fase 2 en sarcomas mixtos que no demostró eficacia como agente único en Ewing, y un ensayo pediátrico terminado con 7 pacientes. Además, no hay datos de prospecto.

<!-- review:begin co-lic-20261105-dasatinib-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, los tres registros sanitarios en Colombia están cancelados y no hay datos de prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dasatinib-1 -->

**Para avanzar se necesita:**
- Datos de eficacia específicos de sarcoma de Ewing, preferiblemente de combinaciones (por ejemplo, el régimen RIST) en estudios prospectivos.
- Datos del mecanismo de acción confirmados desde DrugBank.
- Prospecto de INVIMA con advertencias y contraindicaciones para completar el análisis de seguridad.
- Aclarar la situación regulatoria en Colombia (16 registros vigentes) y la disponibilidad real del producto.
- Plan de monitoreo de seguridad hematológica y cardiovascular.

---

### Nota sobre otras indicaciones predichas

Las demás predicciones (liposarcoma, dermatofibrosarcoma protuberans y otras) tienen evidencia nula o solo preclínica (L4-L5) y se mantienen en Hold.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "los tres registros sanitarios en Colombia están cancelados y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-12 | Número de registros vigentes: 3 → 12 | Ya no aparece tras una corrección del programa (2026-11-24: el número de registros sanitarios de esta frase lo actualiza ahora un programa según los datos del INVIMA (scripts/rewrite_license_counts.py), por lo que esta corrección puntual ya no se muestra; antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Sprycel (dasatinib) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4764f37b-c9e6-4ede-bcc2-8a03b7c521df) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 16 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

