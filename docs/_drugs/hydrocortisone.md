---
layout: default
title: Hydrocortisone
parent: Evidencia Alta (L1-L2)
nav_order: 328
evidence_level: L2
indication_count: 9
last_modified_at: 2026-11-24
description: "Hydrocortisone: nueva indicación predicha, Alopecia areata (nivel de evidencia L2). Indicación original: HIDROCORTISONA"
monitor_inn: "Hydrocortisone"
predicted_indications: ["alopecia areata", "alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "alopecia universalis onychodystrophy vitiligo"]
---

# Hydrocortisone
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

## Hidrocortisona: De Hidrocortisona (indicación no detallada en el registro) a Alopecia Areata
{: .text-alpha }

## Resumen en Una Frase

La hidrocortisona es un glucocorticoide con registros sanitarios en Colombia en varias formas, entre ellas cremas, lociones y ungüentos tópicos, tabletas, polvo para solución inyectable, gotas óticas y supositorios, aunque el texto de indicación del registro solo indica el nombre del principio activo.
El modelo TxGNN predice que podría ser efectivo para **alopecia areata**, con **1 ensayo clínico** (Fase 3, en el que la hidrocortisona fue el comparador) y **20 publicaciones** recuperadas, de las cuales solo una es un ensayo aleatorizado y gran parte son series de casos antiguas.

<!-- review:begin co-lic-20261201f-hydrocortisone-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "con registros sanitarios en Colombia en forma de cremas y lociones tópicas," Se corrigió la descripción de las formas farmacéuticas (revisión 2026-12-01): la frase se basaba solo en parte de los registros; se contrastó con todos los registros sanitarios de este principio activo en los datos del INVIMA (Código Único de Medicamentos, datos de 2026-03 y estado vigente). Las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201f-hydrocortisone-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | HIDROCORTISONA (el registro sanitario no detalla la indicación) |
| Nueva Indicación Predicha | Alopecia areata |
| Puntaje de Predicción TxGNN | 0.9997 |
| Nivel de Evidencia | L2 (ver nota) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 20) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

*Nota sobre el nivel de evidencia:* los datos compilados asignan L1, pero según las reglas del informe L1 exige al menos 2 ECAs de Fase 3 completados. Aquí hay un solo ensayo de Fase 3 completado (n=41), por lo que el nivel que corresponde es L2. Además, la hidrocortisona fue el brazo comparador y no el brazo en investigación, lo que debilita aún más el respaldo.

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Hydrocortisone (traducción no oficial): «La hidrocortisona es un glucocorticoide. Los glucocorticoides, esteroides corticosuprarrenales, causan efectos metabólicos variados. Además, modifican las respuestas inmunitarias del organismo a diversos estímulos..» Texto original en inglés: "Hydrocortisone is a glucocorticoid. Glucocorticoids, adrenocortical steroids, cause varied metabolic effects. In addition, they modify the body's immune responses to diverse stimuli.." ([DailyMed: Alkindi Sprinkle (hydrocortisone) prescribing information, Eton Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=26c13a5f-7119-4c6a-bf10-fda4e07d7682), versión del 2026-04-21; consultado el 2026-11-19). Según la información conocida, la hidrocortisona es un glucocorticoide con efectos antiinflamatorios e inmunosupresores.

La alopecia areata es una enfermedad autoinmune mediada por linfocitos T que atacan los folículos pilosos. Por ello, la acción glucocorticoide local (reducir el infiltrado inmune alrededor del folículo) es mecanísticamente plausible, y los corticoides tópicos o intralesionales se usan en la práctica para esta enfermedad.

Sin embargo, hay una limitación importante: en el único ensayo directo, la hidrocortisona al 1% fue el comparador de baja potencia frente a clobetasol al 0.05%, y la publicación asociada (JAMA Dermatology, 2014, en niños) favorece al clobetasol. La eficacia propia de la hidrocortisona parece modesta. Los informes históricos de inyecciones intralesionales (décadas de 1950 a 1970) sugieren cierta actividad, pero son de baja calidad.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT01453686](https://clinicaltrials.gov/study/NCT01453686) | Fase 3 | Completado | 41 | Ensayo aleatorizado en niños con alopecia areata que compara crema de clobetasol 0.05% con crema de hidrocortisona 1%; la hidrocortisona actúa como comparador de baja potencia |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [24226568](https://pubmed.ncbi.nlm.nih.gov/24226568/) | 2014 | ECA | JAMA Dermatology | Clobetasol 0.05% frente a hidrocortisona 1% en niños con alopecia areata; favorece al clobetasol |
| [15692503](https://pubmed.ncbi.nlm.nih.gov/15692503/) | 2005 | Reporte de casos | J Am Acad Dermatol | 4 casos de alopecia areata congénita tratados con minoxidil y corticoides tópicos, con periodos prolongados de quiescencia |
| [13368875](https://pubmed.ncbi.nlm.nih.gov/13368875/) | 1956 | Serie de casos | Medical Times | Tratamiento de alopecia areata con cortisona, hidrocortisona y sus análogos |
| [13610145](https://pubmed.ncbi.nlm.nih.gov/13610145/) | 1958 | Serie de casos | Der Hautarzt | Crecimiento de pelo tras inyección intracutánea de hidrocortisona |
| [13743659](https://pubmed.ncbi.nlm.nih.gov/13743659/) | 1960 | Serie de casos | Dermatologische Wochenschrift | Inyecciones subcutáneas de hidrocortisona en alopecia areata |
| [4755919](https://pubmed.ncbi.nlm.nih.gov/4755919/) | 1973 | Serie de casos | Przegl Dermatol | Inyecciones intralesionales de suspensión de acetato de hidrocortisona en formas graves |
| [24326563](https://pubmed.ncbi.nlm.nih.gov/24326563/) | 2013 | Preclínico | J Invest Dermatol Symp Proc | Análogos de hormona paratiroidea en modelo murino; no evalúa hidrocortisona |

---

<!-- review:begin co-lt-20261225-hydrocortisone-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Hydrocortisone como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | Universidad de La Sabana | 2016-04-11 – 2029-02 |
| [NCT06136650](https://clinicaltrials.gov/study/NCT06136650) | A Study of Opevesostat (MK-5684) Versus Alternative Next-generation Hormonal Agent (NHA) in Metastatic Castration-resistant Prostate Cancer (mCRPC) Po… | Phase 3 | Recruiting | 1314 | Los Cobos Medical Center ( Site 0336) · Clinica Colsanitas S.A, Sede Clínica Universitaria Colombia-Center Investigator ( Site 0326) · Sociedad De Oncología y Hematología Del Cesar SAS-Oncology ( Site 0327) y 4 centro(s) más | 2023-12-18 – 2030-12-02 |
| [NCT06136624](https://clinicaltrials.gov/study/NCT06136624) | Study of Opevesostat (MK-5684) Versus Alternative NHA in mCRPC (MK-5684-003) | Phase 3 | Recruiting | 1310 | Clinica Colsanitas S.A, Sede Clínica Universitaria Colombia-Center Investigator ( Site 0501) · Sociedad De Oncología y Hematología Del Cesar SAS-Oncology ( Site 0502) · IMAT S.A.S ( Site 0504) y 3 centro(s) más | 2023-12-31 – 2030-03-29 |
| [NCT02303821](https://clinicaltrials.gov/study/NCT02303821) | Study of Carfilzomib in Combination With Induction Chemotherapy in Children With Relapsed or Refractory Acute Lymphoblastic Leukemia | Phase 1 | Completed | 141 | Sociedad de Oncologia y Hematologia del Cesar · Clinica Imbanaco S.A.S | 2015-02-16 – 2024-06-28 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-hydrocortisone-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19919130 | OTOSEC HC® | SOLUCION OTICA | HIDROCORTISONA Y ANTIINFECCIOSOS | Vigente |
| 19926707 | SUMICORT (R) 100 MG | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | HIDROCORTISONA | Vigente |
| 19940721 | HIDROCORTISONA 100 MG | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | HIDROCORTISONA | Vigente |
| 19943525 | FIXAMICIN HC GOTAS OTICAS | SOLUCION OTICA | HIDROCORTISONA Y ANTIINFECCIOSOS | Vigente |
| 19976372 | HIDROCORTISONA 1% CREMA | CREMA TOPICA | HIDROCORTISONA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-hydrocortisone-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Hydrocortisone los datos contienen 20 registro(s): 20 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CREMA TOPICA | 7 |
| Forma farmacéutica | TABLETA | 5 |
| Forma farmacéutica | SOLUCION OTICA | 2 |
| Forma farmacéutica | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | 2 |
| Forma farmacéutica | LOCION | 2 |
| Forma farmacéutica | SUSPENSION OTICA | 2 |
| Titular del registro | LIMINAL THERAPEUTICS S.A.S. | 3 |
| Titular del registro | TECNOQUIMICAS S.A. | 2 |
| Titular del registro | LABQUIFAR LTDA. | 2 |
| Titular del registro | SUIPHAR INTERNATIONAL S.A | 2 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 1 |
| Titular del registro | BLAU FARMACEUTICA COLOMBIA S.A.S | 1 |
| Titular del registro | otros 9 valor(es) | 9 |
| Descripción ATC | HIDROCORTISONA | 16 |
| Descripción ATC | HIDROCORTISONA Y ANTIINFECCIOSOS | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 20 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-hydrocortisone-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según relaciones del grafo de conocimiento, no según prospecto):** hipertensión, epilepsia, úlcera gástrica, enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, hiperglucemia, infecciones virales (verrugas comunes, infección anogenital por virus del papiloma humano, sarampión, queratitis por herpes simple) y diversas deficiencias hipofisarias o hipogonadismos hipogonadotrópicos.
- **Interacciones farmacológicas:** se identificaron 100 interacciones, de las cuales se muestran 20. La de mayor gravedad es **adalimumab (Mayor)**. Entre las moderadas figuran zidovudina, isotretinoína, acarbosa, acebutolol, acetazolamida, ketorolaco, nifedipino, ibuprofeno, etinilestradiol, aldesleukina, alemtuzumab y algunas vacunas. Salbutamol y formoterol son de nivel menor.

<!-- review:begin co-lic-20261105-hydrocortisone-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los cinco registros figuran como cancelados; actualmente no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-hydrocortisone-1 -->

No se dispone de advertencias del prospecto; consultar el prospecto para información de seguridad adicional.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Aunque el puntaje del modelo es alto y el mecanismo es plausible, la única evidencia directa es un ensayo pequeño en el que la hidrocortisona fue el comparador y resultó menos eficaz que un corticoide más potente. Además, faltan datos de seguridad del prospecto. Los otros candidatos predichos (alopecia mucinosa, efluvio telógeno, entre otros) carecen de evidencia real y quedan en Hold.

<!-- review:begin co-lic-20261105-hydrocortisone-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, no hay registros vigentes en Colombia y faltan datos de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-hydrocortisone-2 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del INVIMA (advertencias y contraindicaciones).
- Completar los datos del mecanismo de acción desde DrugBank.
- Evidencia de ensayos en los que la hidrocortisona sea el brazo en investigación, o una comparación con corticoides de mayor potencia que justifique su uso.
- Evaluar si un corticoide de mayor potencia ya disponible es una opción más racional que la hidrocortisona para esta indicación.
- Aclarar la situación regulatoria.

<!-- review:begin co-lic-20261105-hydrocortisone-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria, ya que los cinco registros están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-hydrocortisone-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los cinco registros figuran como cancelados; actualmente no hay registros vigentes" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "no hay registros vigentes en Colombia y" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "ya que los cinco registros están cancelados" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Alkindi Sprinkle (hydrocortisone) prescribing information, Eton Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=26c13a5f-7119-4c6a-bf10-fda4e07d7682) |
| 2026-12-01 | formas de hidrocortisona: no solo cremas y lociones | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 20 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

