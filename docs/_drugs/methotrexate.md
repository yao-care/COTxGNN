---
layout: default
title: Methotrexate
parent: Solo Predicción del Modelo (L5)
nav_order: 435
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Methotrexate"
predicted_indications: ["pulmonary blastoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "Hodgkins lymphoma", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
description: "Methotrexate: nueva indicación predicha, Pulmonary blastoma (nivel de evidencia L5). Indicación original: METROTEXATE"
---

# Methotrexate
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Methotrexate: Pulmonary blastoma
{: .text-alpha }

## Resumen en Una Frase

El metotrexato es un antifolato.
El modelo TxGNN predice que podría ser efectivo para **blastoma pulmonar**, pero para esta predicción principal **no hay ensayos clínicos ni publicaciones** que la respalden.
Entre las demás predicciones, las que cuentan con más soporte son el **rabdomiosarcoma** y el **linfoma de Hodgkin**, descritas más abajo.

<!-- review:begin co-lic-20261105-methotrexate-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El metotrexato es un antifolato que en Colombia tuvo registros sanitarios (hoy cancelados), sin que el texto de indicación aprobada detalle un uso específico más allá del nombre del producto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-methotrexate-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | METROTEXATE |
| Nueva Indicación Predicha | Pulmonary blastoma |
| Puntaje de Predicción TxGNN | 0.9945 |
| Nivel de Evidencia | L5 (solo predicción del modelo) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 10 de 13) |
| Número de Registros Sanitarios | 13 (vigentes: 10) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Methotrexate (traducción no oficial): «El metotrexato inhibe la dihidrofolato reductasa. Los dihidrofolatos deben ser reducidos a tetrahidrofolatos por esta enzima antes de que puedan utilizarse como transportadores de grupos de un carbono en la síntesis de nucleótidos de purina y de timidilato.» Texto original en inglés: "Methotrexate inhibits dihydrofolic acid reductase. Dihydrofolates must be reduced to tetrahydrofolates by this enzyme before they can be utilized as carriers of one-carbon groups in the synthesis of purine nucleotides and thymidylate." ([DailyMed: Jylamvo (methotrexate) prescribing information, SHORLA ONCOLOGY INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=96e931f5-51ae-4bdf-a441-bb0dd26d4c0e), versión del 2026-11-05; consultado el 2026-11-19). Según la información conocida, el metotrexato es un antifolato que inhibe la enzima dihidrofolato reductasa (DHFR) y, a través del transportador de folato reducido 1 (SLC19A1), afecta la síntesis de ADN en células de proliferación rápida. Se usa en leucemia linfoblástica aguda, linfomas, cáncer de mama, pulmón y de cabeza y cuello, así como en psoriasis y artritis reumatoide.

La relación con el blastoma pulmonar es solo especulativa: es un tumor proliferativo de tipo blastomatoso en el que un antifolato podría actuar, pero no existen ensayos ni literatura que lo respalden. La puntuación alta del modelo (0.9945) es únicamente una predicción computacional.

Como contexto, otras predicciones del modelo tienen respaldo indirecto más sólido. Para linfoma pulmonar primario, el metotrexato a dosis altas es parte de esquemas de linfoma (en especial linfoma primario del SNC). Para rabdomiosarcoma existe un ensayo de Fase 2 de metotrexato a dosis altas en niños y adolescentes. Para linfoma de Hodgkin existe el esquema histórico VBM (vinblastina, bleomicina, metotrexato).

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para blastoma pulmonar.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para blastoma pulmonar.

<!-- review:begin co-lic-20261105-methotrexate-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "No hay registros vigentes actualmente." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-methotrexate-2 -->

---

<!-- review:begin co-lt-20261225-methotrexate-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Methotrexate como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00565409](https://clinicaltrials.gov/study/NCT00565409) | Study Comparing Etanercept in Combination With Methotrexate in Subjects With Rheumatoid Arthritis | Phase 4 | Completed | 834 | Pfizer Investigational Site | 2008-03 – 2011-05 |
| [NCT00848354](https://clinicaltrials.gov/study/NCT00848354) | Open-Label Study Comparing Etanercept to Conventional Disease Modifying Antirheumatic Drug (DMARD) Therapy | Phase 4 | Completed | 429 | Reumalab · Centro de Reumatologia y Ortopedia · IPS Centro Integral de Rematología del Caribe S.A.S CIRCARIBE S.A.S Sede 1 y 8 centro(s) más | 2009-06 – 2013-04 |
| [NCT02814175](https://clinicaltrials.gov/study/NCT02814175) | A Study of Subjects With Psoriatic Arthritis to Investigate the Effectiveness of Adalimumab Introduction Compared With Methotrexate Dose Escalation (C… | Phase 4 | Completed | 246 | Centro de Investigacion en Reumatologia y Especialidades Medicas- CIREEM SAS /ID# 151954 · Riesgo de Fractura S.A - CAYRE /ID# 153817 · San Vicente Fundacion /Id# 171324 | 2016-08-05 – 2020-03-19 |
| [NCT01061736](https://clinicaltrials.gov/study/NCT01061736) | Evaluation of Sarilumab (SAR153191/REGN88) on Top of Methotrexate in Rheumatoid Arthritis Patients | Phase 2/3 | Completed | 1675 | Investigational Site Number 170004 · Investigational Site Number 170001 · Investigational Site Number 170003 y 5 centro(s) más | 2010-03 – 2013-10 |
| [NCT01007435](https://clinicaltrials.gov/study/NCT01007435) | A Study of Tocilizumab as Monotherapy and in Combination With Methotrexate Versus Methotrexate in Patients With Early Moderate to Severe Rheumatoid Ar… | Phase 3 | Completed | 1162 | Riesgo De Fractura; Rheumatology · Hospital Pablo Tobon Uribe · Reumalab Sas; Rheumatology | 2009-10-31 – 2014-01-28 |
| [NCT01198002](https://clinicaltrials.gov/study/NCT01198002) | A Rheumatoid Arthritis Study in Participants on a Background Treatment of Methotrexate | Phase 3 | Terminated | 1041 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-12 – 2014-01 |
| [NCT02706873](https://clinicaltrials.gov/study/NCT02706873) | A Study to Compare Upadacitinib (ABT-494) Monotherapy to Methotrexate (MTX) Monotherapy in Adults With Rheumatoid Arthritis (RA) Who Have Not Previous… | Phase 3 | Completed | 1002 | Centro de Investigacion en Reumatologia y Especialidades Medicas- CIREEM SAS /ID# 143214 · Ctr Int de Reum del Caribe SAS /ID# 143211 · Riesgo de Fractura S.A - CAYRE /ID# 143212 y 3 centro(s) más | 2016-02-23 – 2022-11-10 |
| [NCT02504268](https://clinicaltrials.gov/study/NCT02504268) | Effects of Abatacept in Patients With Early Rheumatoid Arthritis | Phase 3 | Completed | 994 | Centro de Investigacion en Reumatologia y Especialidades Medicas S.A.S · Fundacion Instituto de Reumatologia Fernando Chalem · Clinica de Artritis Temprana y 1 centro(s) más | 2015-09-03 – 2020-03-19 |
| [NCT01519791](https://clinicaltrials.gov/study/NCT01519791) | A Multi-center, Randomized, Double-blind, Placebo-controlled Study to Evaluate the Efficacy and Safety of Certolizumab Pegol in Combination With Metho… | Phase 3 | Completed | 880 | 303 · 272 · 293 y 5 centro(s) más | 2012-01 – 2015-09 |
| [NCT01764997](https://clinicaltrials.gov/study/NCT01764997) | An Evaluation of Sarilumab Plus Methotrexate Compared to Etanercept Plus Methotrexate in RA Patients Not Responding to Adalimumab Plus Methotrexate | Phase 3 | Terminated | 776 | Investigational Site Number 170016 · Investigational Site Number 170040 · Investigational Site Number 170001 y 3 centro(s) más | 2013-04 – 2015-01 |
| [NCT00361335](https://clinicaltrials.gov/study/NCT00361335) | A Study of Safety and Effectiveness of Golimumab in Participants With Active Rheumatoid Arthritis Despite Methotrexate Therapy | Phase 3 | Completed | 643 | Barranquilla · Bogotá · Bucaramanga y 1 centro(s) más | 2006-09 – 2009-09 |
| [NCT00973479](https://clinicaltrials.gov/study/NCT00973479) | An Effectiveness and Safety Study of Intravenous Golimumab in Patients With Active Rheumatoid Arthritis Despite Treatment With Methotrexate Therapy | Phase 3 | Completed | 592 | Antioquia · Barranquilla · Bogotá y 2 centro(s) más | 2009-09 – 2013-02 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 25 registros; la tabla muestra 12, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-methotrexate-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19927154 | METOTREXATO 2.5 MG | TABLETA | METROTEXATE | Vigente |
| 20006244 | METOTREXATO PARA INYECCION POR 50 MG /2ML (SOLUCION INYECTABLE) | SOLUCION INYECTABLE | METROTEXATE | Vigente |
| 20055206 | METOTREXATO INYECTABLE 50 MG / 2 ML | SOLUCION INYECTABLE | METROTEXATE | Vigente |
| 20062852 | METOTREXATO TABLETAS X 2.5 MG | TABLETA | METROTEXATE | Vigente |
| 20116869 | METREXATO | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | METROTEXATE | Vigente |

Se muestran 5 de 13 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (antimetabolito, antagonista del folato) |
| Riesgo de Mielosupresión | Alto (las condiciones de leucopenia, trombocitopenia y anemia figuran entre las contraindicaciones del grafo de conocimiento) |
| Clasificación de Emetogenicidad | Baja a moderada a dosis bajas; moderada a alta a dosis altas |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal, niveles séricos de metotrexato en esquemas de dosis altas, función pulmonar si hay síntomas respiratorios |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

---

<!-- review:begin co-lf-20261225-methotrexate-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Methotrexate los datos contienen 13 registro(s): 10 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 6 |
| Forma farmacéutica | TABLETA | 3 |
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | VENUS REMEDIES LIMITED | 2 |
| Titular del registro | ROPSOHN THERAPEUTICS S.A.S. | 2 |
| Titular del registro | ASOFARMA S.A.I. Y C. | 1 |
| Titular del registro | BLAU FARMACÉUTICA COLOMBIA S.A.S. | 1 |
| Titular del registro | AL PHARMA S.A.S. | 1 |
| Titular del registro | SP ACCURE LABS PVT. LTD. | 1 |
| Titular del registro | otros 2 valor(es) | 2 |
| Descripción ATC | METROTEXATE | 10 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 10 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-methotrexate-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento (no provienen del prospecto):** insuficiencia hepática, enfermedad hepática, enfermedad renal, enfermedad de la vesícula biliar, úlcera gástrica y enfermedad ulcerosa péptica, trombocitopenia, leucopenia, anemia (incluida la macrocítica), enfermedad pulmonar intersticial, fibrosis pulmonar (incluida la posinflamatoria), colitis ulcerosa y enfermedad inflamatoria intestinal, estomatitis, abuso o dependencia de sustancias, piuria y enfermedades del sistema inmunitario.
- **Interacciones farmacológicas (blancos farmacológicos):** transportador de folato reducido 1 (SLC19A1), dihidrofolato reductasa (DHFR) y proteína HMGB1. No se dispone de interacciones con otros medicamentos.
- **Linfoproliferación asociada a metotrexato:** la literatura recopilada describe trastornos linfoproliferativos asociados a su uso, relevante sobre todo en el contexto de linfoma.

No se dispone de las advertencias y contraindicaciones del prospecto de INVIMA; consultar el prospecto para esa información.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Para blastoma pulmonar solo existe la predicción del modelo (L5), sin ensayos ni literatura.

<!-- review:begin co-lic-20261105-methotrexate-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Para blastoma pulmonar solo existe la predicción del modelo (L5), sin ensayos ni literatura, y además el producto no tiene registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-methotrexate-3 -->

**Para avanzar se necesita:**
- Revisar otras predicciones con mejor respaldo, en particular rabdomiosarcoma (L2, con un ensayo de Fase 2 publicado, 1997), linfoma de Hodgkin (L3) y linfoma pulmonar primario (L4), todas con evidencia indirecta o histórica.
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones), brecha de datos bloqueante para el tamizaje de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Aclarar la situación regulatoria: el texto de indicación aprobada es poco informativo.
- Definir la compatibilidad de vías de administración, hoy pendiente.
- Realizar estudios preclínicos o series de casos específicos antes de considerar cualquier uso en blastoma pulmonar.

<!-- review:begin co-lic-20261105-methotrexate-4 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Aclarar la situación regulatoria: los dos registros están cancelados y el texto de indicación aprobada es poco informativo." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-methotrexate-4 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "que en Colombia tuvo registros sanitarios (hoy cancelados), sin que el texto de indicación aprobada detalle un uso específico más allá del n" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "No hay registros vigentes actualmente" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y además el producto no tiene registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Eliminado: "registros están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Jylamvo (methotrexate) prescribing information, SHORLA ONCOLOGY INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=96e931f5-51ae-4bdf-a441-bb0dd26d4c0e) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 10 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 12 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

