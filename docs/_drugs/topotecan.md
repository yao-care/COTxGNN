---
layout: default
title: Topotecan
parent: Solo Predicción del Modelo (L5)
nav_order: 632
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-25
monitor_inn: "topotecan"
predicted_indications: ["female breast carcinoma", "adult germ cell tumor"]
description: "Topotecan: nueva indicación predicha, Carcinoma de mama femenino (female breast carcinoma) (nivel de evidencia L5). Indicación original: TOPOTECAN"
---

# Topotecan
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

## Topotecan: Carcinoma de mama femenino (female breast carcinoma)
{: .text-alpha }

## Resumen en Una Frase

Topotecan es un inhibidor de la topoisomerasa I utilizado como quimioterapia antineoplásica; su registro sanitario en Colombia solo lista el nombre del principio activo, sin detallar la indicación aprobada.
El modelo TxGNN predice que podría ser efectivo para **carcinoma de mama femenino**, con **3 ensayos clínicos** (todos de fase temprana o con combinaciones) y **20 publicaciones** que actualmente respaldan esta dirección de forma limitada.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | TOPOTECAN |
| Nueva Indicación Predicha | Carcinoma de mama femenino (female breast carcinoma) |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Topotecan (traducción no oficial): «La topoisomerasa I alivia la tensión torsional del ADN induciendo roturas reversibles de cadena sencilla. El topotecán se une al complejo topoisomerasa I-ADN e impide la religación de estas roturas de cadena sencilla. Se cree que la citotoxicidad del topotecán se debe al daño del ADN de doble cadena producido durante la síntesis de ADN, cuando las enzimas de replicación interactúan con el complejo ternario formado por el topotecán, la topoisomerasa I y el ADN.» Texto original en inglés: "Topoisomerase I relieves torsional strain in DNA by inducing reversible single-strand breaks. Topotecan binds to the topoisomerase I-DNA complex and prevents re-ligation of these single-strand breaks. The cytotoxicity of topotecan is thought to be due to double-strand DNA damage produced during DNA synthesis, when replication enzymes interact with the ternary complex formed by topotecan, topoisomerase I, and DNA." ([DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579), versión del 2023-09-18; consultado el 2026-11-19). Según la información conocida, topotecan es un inhibidor de la topoisomerasa I que causa daño al ADN y muerte celular asociada a la replicación en células tumorales en proliferación. Su eficacia como quimioterapia en otros tumores sólidos está documentada, y mecanísticamente podría ser aplicable al cáncer de mama.

Hay algunos indicios preclínicos que apoyan la hipótesis. Un estudio de 2023 (PMID 37987734) sugiere que inhibir la topoisomerasa 1 es letal sintético en cánceres impulsados por MYC, por acumulación aberrante de R-loops. Esto sería relevante para subgrupos de cáncer de mama con amplificación de MYC, como el triple negativo. Además, la proteína de resistencia BCRP/ABCG2 expulsa topotecan de las células y su expresión está regulada por estradiol en células de mama ER-positivas (PMID 17878748, 25236865), lo que influye en la resistencia y la farmacocinética.

Es importante señalar que los ensayos disponibles son de fase temprana y con combinaciones, por lo que no aíslan un efecto propio de topotecan. Un estudio de fase II con infusión continua en cáncer de mama avanzado no mostró evidencia de mayor eficacia (PMID 9413954).

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Fase 2 | Terminado | No reportada | Topotecan en dosis intensiva con ifosfamida/mesna y etopósido (TIME), seguido de rescate con células madre autólogas en cáncer de mama metastásico. Señal limitada por ser un régimen multifármaco |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Fase 1 | Terminado | 221 | Seguridad de selinexor combinado con varias quimioterapias o inmunoterapias en tumores avanzados. Aporta datos de seguridad en combinación, no eficacia específica de topotecan en mama |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Fase 1 | En reclutamiento | 426 | Estudio de escalada de dosis de un agente nuevo (PHST001) en tumores sólidos avanzados. La relación con topotecan no es clara y aún no hay resultados |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [9413954](https://pubmed.ncbi.nlm.nih.gov/9413954/) | 1997 | Ensayo fase 2 | Br J Cancer | Topotecan en infusión continua en cáncer de mama y de pulmón no microcítico avanzados: sin evidencia de mayor eficacia |
| [11455218](https://pubmed.ncbi.nlm.nih.gov/11455218/) | 2001 | Estudio piloto | Onkologie | Topotecan como quimioterapia primaria en metástasis cerebrales de cáncer de mama |
| [9425961](https://pubmed.ncbi.nlm.nih.gov/9425961/) | 1997 | Revisión | Semin Oncol | Papel potencial de topotecan en el cáncer de mama avanzado |
| [25236865](https://pubmed.ncbi.nlm.nih.gov/25236865/) | 2015 | Revisión | AAPS J | Papel de BCRP/ABCG2 en el transporte de fármacos, incluida la resistencia a topotecan |
| [27084985](https://pubmed.ncbi.nlm.nih.gov/27084985/) | 2016 | Revisión | Aging | Quimioterapia metronómica en cáncer de mama triple negativo |
| [37987734](https://pubmed.ncbi.nlm.nih.gov/37987734/) | 2023 | Preclínico | Cancer Res | La inhibición de topoisomerasa 1 es letal sintética en cánceres impulsados por MYC |
| [10472342](https://pubmed.ncbi.nlm.nih.gov/10472342/) | 1999 | Preclínico | Anticancer Res | Eficacia de doxorrubicina, cisplatino, irinotecán y topotecan en xenoinjertos de colon, pulmón y mama |
| [10930538](https://pubmed.ncbi.nlm.nih.gov/10930538/) | 2000 | Preclínico | Biochem Pharmacol | Expresión de BCRP en células de mama resistentes a topotecan |
| [17878748](https://pubmed.ncbi.nlm.nih.gov/17878748/) | 2006 | Preclínico | Oncology | El estradiol aumenta la transcripción de BCRP en células MCF-7 |
| [39657238](https://pubmed.ncbi.nlm.nih.gov/39657238/) | 2024 | Preclínico | ACS Appl Mater Interfaces | Nanopartículas biomiméticas con topotecan y oligonucleótido antisentido para cáncer de mama metastásico |

---

<!-- review:begin co-lt-20261225-topotecan-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Topotecan como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT06459180](https://clinicaltrials.gov/study/NCT06459180) | A Study to Compare Sacituzumab Tirumotecan (MK-2870) Monotherapy Versus Treatment of Physician's Choice as Second-line Treatment for Participants With… | Phase 3 | Active Not Recruiting | 686 | FUNDACION CTIC CENTRO DE TRATAMIENTO E INVESTIGACION SOBRE CANCER LUIS CARLOS SARMIENTO ANGULO ( Site 0403) · Sociedad De Oncología y Hematología Del Cesar SAS-Oncology ( Site 0401) · Instituto Nacional De Cancerologia-Oncología Clínica ( Site 0404) y 3 centro(s) más | 2024-07-24 – 2028-06-15 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-topotecan-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20010613 | TOPOTECAN POLVO LIOFILIZADO PARA INYECCION VIAL POR 4 MG | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | TOPOTECAN | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (inhibidor de topoisomerasa I) |
| Clasificación de Emetogenicidad | Baja a moderada |
| Items de Monitoreo | Hemograma con diferencial y recuento de plaquetas, función hepática y renal, vigilancia de síntomas respiratorios y de diarrea |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

---

<!-- review:begin co-lf-20261225-topotecan-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Topotecan los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | VENUS REMEDIES LIMITED | 1 |
| Descripción ATC | TOPOTECAN | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-topotecan-1 -->

## Consideraciones de Seguridad

- **Condiciones de riesgo según el grafo de conocimiento** (no provienen del texto del prospecto): trombocitopenia, neutropenia, agranulocitosis, anemia (incluida la macrocítica), enfermedad pulmonar intersticial, fibrosis pulmonar (incluida la posinflamatoria), enfermedad diarreica y función renal alterada.
- **Interacciones farmacológicas**: se registraron 296 interacciones. Entre las de mayor gravedad figuran:
  - **Mayor**: deferiprona, samario (153Sm) lexidronam.
  - **Moderada**: eliglustat, rolapitant, iobenguano (I-131), palifermina, cloruro de estroncio Sr-89, ibritumomab tiuxetán.
  - **Menor**: levofloxacino, cafeína.
  - Otras (morfina, omeprazol, ondansetrón, dexametasona, entre otras) figuran con nivel no clasificado.

Para advertencias y contraindicaciones formales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La evidencia para cáncer de mama es de nivel L3: los ensayos son de fase temprana, terminados o en combinación, y la literatura es mayormente preclínica o de revisión. El único estudio de fase II específico no mostró mayor eficacia. Además, no se dispone de información de seguridad del prospecto.

<!-- review:begin co-lic-20261105-topotecan-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado y no se dispone de información de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-topotecan-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del registro (advertencias y contraindicaciones), ya que su ausencia impide el tamizaje de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Ensayos de fase 2/3 con topotecan en cáncer de mama, idealmente en subgrupos con amplificación de MYC o triple negativo.
- Aclarar la situación regulatoria para uso en Colombia.
- Evaluar el impacto de la resistencia mediada por BCRP/ABCG2.
- Plan de monitoreo hematológico dada la alta mielosupresión.

<!-- review:begin co-lic-20261125b-topotecan-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: ": reactivación del registro o nuevo registro sanitario para uso en Colombia" Corregido según los datos del INVIMA: el medicamento cuenta con registros sanitarios vigentes; se quitó la premisa de que no hay registros vigentes o de que habría que reactivar o volver a solicitar el registro. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125b-topotecan-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "el único registro sanitario en Colombia está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579) |
| 2026-11-25 | Eliminado: «reactivación del registro o nuevo registro sanitario para uso en…» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

