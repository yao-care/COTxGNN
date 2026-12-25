---
layout: default
title: Folic Acid
parent: Solo Predicción del Modelo (L5)
nav_order: 302
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-23
description: "Folic Acid: nueva indicación predicha, Enfermedad metabólica de la biotina (nivel de evidencia L5). Indicación original: Multivitaminas más hierro"
monitor_inn: "Folic acid"
predicted_indications: ["biotin metabolic disease"]
---

# Folic Acid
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

## Ácido fólico: De Multivitamínicos con Hierro a Enfermedad Metabólica de la Biotina
{: .text-alpha }

## Resumen en Una Frase

El ácido fólico (vitamina B9) se registró en Colombia como parte de un producto multivitamínico con hierro (P-NATAL®).
El modelo TxGNN predice que podría ser efectivo para la **enfermedad metabólica de la biotina**, pero no hay ensayos clínicos y solo se identificaron **20 publicaciones** de apoyo indirecto (en su mayoría revisiones generales sobre vitaminas).

<!-- review:begin co-lic-20261105-folic_acid-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El ácido fólico (vitamina B9) se registró en Colombia como parte de un producto multivitamínico con hierro (P-NATAL®), cuyo registro sanitario hoy está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-folic_acid-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Multivitaminas más hierro |
| Nueva Indicación Predicha | Enfermedad metabólica de la biotina |
| Puntaje de Predicción TxGNN | 0.9949 |
| Nivel de Evidencia | L5 (solo predicción del modelo; la literatura es indirecta y no evalúa esta indicación) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 15) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Folic Acid (traducción no oficial): «El ácido fólico actúa sobre la médula ósea megaloblástica para producir una médula normoblástica. En el ser humano, se requiere una fuente exógena de folato para la síntesis de nucleoproteínas y el mantenimiento de la eritropoyesis normal. El ácido fólico es el precursor del ácido tetrahidrofólico, que participa como cofactor en las reacciones de transformilación en la biosíntesis de las purinas y los timidilatos de los ácidos nucleicos.» Texto original en inglés: "Folic acid acts on megaloblastic bone marrow to produce a normoblastic marrow. In man, an exogenous source of folate is required for nucleoprotein synthesis and the maintenance of normal erythropoiesis. Folic acid is the precursor of tetrahydrofolic acid, which is involved as a cofactor for transformylation reactions in the biosynthesis of purines and thymidylates of nucleic acids." ([DailyMed: Quiofic (folic acid) prescribing information, Solubiomix, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b868b314-591d-458b-be82-2bcd0b73cce1), versión del 2026-10-05; consultado el 2026-11-19). Según la información conocida, el ácido fólico es una vitamina hidrosoluble del complejo B que actúa como cofactor en el metabolismo de un carbono (síntesis de nucleótidos y metionina). Su uso en Colombia se limitó a un producto multivitamínico con hierro.

La biotina (vitamina B7) también es una vitamina hidrosoluble que actúa como cofactor en reacciones de carboxilación. Existe, por tanto, una conexión biológica general entre ambas: comparten la naturaleza de vitaminas del grupo B y rutas metabólicas cercanas.

Sin embargo, el ácido fólico no corrige los defectos de fondo de la enfermedad metabólica de la biotina (deficiencia de biotinidasa o de holocarboxilasa sintetasa), que se tratan con biotina farmacológica. El puntaje tan alto proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. Esta predicción debe interpretarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Todas las publicaciones identificadas son de apoyo indirecto: revisiones sobre vitaminas, diabetes, nutrición o estudios preclínicos; ninguna evalúa el ácido fólico en la enfermedad metabólica de la biotina. Se listan las más relevantes (prioridad a revisiones y metaanálisis):

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [23622402](https://pubmed.ncbi.nlm.nih.gov/23622402/) | 2013 | Revisión | Handbook of Clinical Neurology | Trastornos que responden a vitaminas (cobalamina, folato, biotina, B1 y E); describe errores congénitos del metabolismo del folato y la cobalamina |
| [7027768](https://pubmed.ncbi.nlm.nih.gov/7027768/) | 1981 | Revisión | Acta Vitaminologica et Enzymologica | Vitaminas en enfermedades metabólicas: malabsorción, errores del metabolismo y síndromes dependientes de vitaminas |
| [39828265](https://pubmed.ncbi.nlm.nih.gov/39828265/) | 2025 | Revisión paraguas / metaanálisis | Asia Pac J Clin Nutr | Efecto de vitaminas hidrosolubles sobre el control glucémico en diabetes tipo 2; no es específico de la enfermedad de la biotina |
| [38203763](https://pubmed.ncbi.nlm.nih.gov/38203763/) | 2024 | Revisión | Int J Mol Sci | Deficiencia de vitamina B12 y sistema nervioso; menciona la relación entre B12, biotina y folato en reacciones bioquímicas |
| [37123774](https://pubmed.ncbi.nlm.nih.gov/37123774/) | 2023 | Revisión | Cureus | Relación entre vitaminas y diabetes; niveles bajos de tiamina, piridoxina y biotina en personas con diabetes |
| [25388747](https://pubmed.ncbi.nlm.nih.gov/25388747/) | 2015 | Revisión | Endocr Metab Immune Disord Drug Targets | Vitaminas y diabetes tipo 2, con hallazgos sobre vitaminas del grupo B |
| [41692080](https://pubmed.ncbi.nlm.nih.gov/41692080/) | 2026 | Revisión | Clinics in Dermatology | Papel de las vitaminas B en el metabolismo celular y la síntesis de eritrocitos |
| [14989256](https://pubmed.ncbi.nlm.nih.gov/14989256/) | 2004 | Revisión | Arch Biochem Biophys | La deficiencia de folato, B12, B6 y otros micronutrientes puede dañar el ADN; propone optimizar la ingesta |
| [38350491](https://pubmed.ncbi.nlm.nih.gov/38350491/) | 2025 | Observacional | Nutrition Reviews | Estado de micronutrientes en niños con desnutrición grave (evidencia indirecta) |
| [16183151](https://pubmed.ncbi.nlm.nih.gov/16183151/) | 2006 | Preclínico (ratas) | Int J Cardiol | El ácido fólico reduce la expresión de VCAM-1 en aorta de ratas con hiperhomocisteinemia |

<!-- review:begin co-lt-20261225-folic_acid-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Folic Acid como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01061736](https://clinicaltrials.gov/study/NCT01061736) | Evaluation of Sarilumab (SAR153191/REGN88) on Top of Methotrexate in Rheumatoid Arthritis Patients | Phase 2/3 | Completed | 1675 | Investigational Site Number 170004 · Investigational Site Number 170001 · Investigational Site Number 170003 y 5 centro(s) más | 2010-03 – 2013-10 |
| [NCT00806819](https://clinicaltrials.gov/study/NCT00806819) | Lume Lung 2 : BIBF 1120 Plus Pemetrexed Compared to Placebo Plus Pemetrexed in 2nd Line Nonsquamous NSCLC | Phase 3 | Completed | 718 | Boehringer Ingelheim Investigational Site | 2008-12 – 2015-12 |
| [NCT01917032](https://clinicaltrials.gov/study/NCT01917032) | Effect of Home-fortification With Sprinkles in Hematologic and Nutritional Status in Preschool Children in Medellín | Phase 3 | Unknown | 100 | Fundación de Atención a la Niñez (FAN) | 2013-09 – 2013-12 |
| [NCT02833350](https://clinicaltrials.gov/study/NCT02833350) | Safety and Efficacy Study of GDC-0853 Compared With Placebo and Adalimumab in Participants With Rheumatoid Arthritis (RA) | Phase 2 | Completed | 578 | Centro de Reumatologia y Ortopedia · Centro de Investigacion en Reumatologia y Especialdades Medicas SAS. CIREEM · Riesgo de Fractura S.A. y 3 centro(s) más | 2016-09-09 – 2018-07-02 |
| [NCT01217814](https://clinicaltrials.gov/study/NCT01217814) | Effect of SAR153191 (REGN88) With Methotrexate in Patients With Active Rheumatoid Arthritis Who Failed TNF-α Blockers | Phase 2 | Terminated | 16 | Investigational Site Number 170004 · Investigational Site Number 170005 · Investigational Site Number 170007 | 2010-11 – 2011-09 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 5 registros; la tabla muestra 5, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-folic_acid-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19908281 | SUPRAVITAL | CAPSULA BLANDA | MULTIVITAMINAS Y OTROS MINERALES INCL COMBINACIONES | Vigente |
| 19908845 | ACIDO FOLICO 1 MG. | TABLETA | FOLICO ACIDO | Vigente |
| 19935634 | GESTAFER® | CAPSULA BLANDA | MULTIVITAMINAS MAS HIERRO | Vigente |
| 19939451 | MULTI-12/K1 PEDIATRICO | SOLUCION INYECTABLE | COMBINACIONES | Vigente |
| 19940561 | IOFI® TABLETAS CUBIERTAS | TABLETA RECUBIERTA | FERROSO FUMARATO | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-folic_acid-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Folic Acid los datos contienen 20 registro(s): 15 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA BLANDA | 6 |
| Forma farmacéutica | TABLETA RECUBIERTA | 4 |
| Forma farmacéutica | TABLETA | 2 |
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Forma farmacéutica | SOLUCION ORAL | 1 |
| Forma farmacéutica | CÁPSULA BLANDA DE GELATINA CON CUBIERTA ENTÉRICA | 1 |
| Titular del registro | PROCAPS S.A. | 5 |
| Titular del registro | LABORATORIO PROFESIONAL FARMACEUTICO S.A.S. - LABORATORIOS LAPROFF S.A.S. | 3 |
| Titular del registro | FARMA DE COLOMBIA S.A.S. | 2 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 1 |
| Titular del registro | SANDOZ CANADA INC. | 1 |
| Titular del registro | COLMED LTDA | 1 |
| Titular del registro | otros 2 valor(es) | 2 |
| Descripción ATC | MULTIVITAMINAS MAS HIERRO | 4 |
| Descripción ATC | FOLICO ACIDO | 3 |
| Descripción ATC | MULTIVITAMINAS Y OTROS MINERALES INCL COMBINACIONES | 2 |
| Descripción ATC | COMBINACIONES | 1 |
| Descripción ATC | otros 5 valor(es) | 5 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 15 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-folic_acid-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** el grafo de conocimiento TxGNN asocia al fármaco con varias condiciones de posible precaución, entre ellas enfermedad renal, diabetes mellitus, cetoacidosis diabética, hipercalcemia, nefrolitiasis, hiperparatiroidismo, hemocromatosis hereditaria, hemosiderosis, enfermedad de Wilson, anemia de células falciformes, anemia hemolítica, trastorno bipolar, enfermedad inflamatoria intestinal, colitis ulcerosa, úlcera péptica y sarcoidosis. Estas relaciones pueden reflejar componentes de productos combinados (por ejemplo, hierro, calcio o vitaminas) y no necesariamente el ácido fólico solo; deben verificarse.
- **Interacciones farmacológicas:** se identificaron 100 interacciones en total. Las únicas con nivel de gravedad definido son pancrelipasa (moderada) y sulfasalazina (menor). Otras con nivel no determinado incluyen calcitriol, pantoprazol, omeprazol, lansoprazol, metformina, glimepirida, acarbosa, mesalazina, sucralfato, prednisona, simvastatina y vancomicina, entre otras.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo TxGNN (aprendizaje profundo; puntaje alto, pero que puede reflejar similitudes aprendidas entre enfermedades relacionadas, no evidencia biológica), sin ensayos clínicos y con literatura indirecta. Además, el tratamiento establecido de la enfermedad es la biotina, y el medicamento está comercializado en este país con licencias válidas.

<!-- review:begin co-lic-20261112-folic_acid-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "1 licencia válida" Corregido: el número de registros sanitarios escrito en el texto no coincidía con los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23); el texto ya no indica una cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261112-folic_acid-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consultar DrugBank) para evaluar un vínculo mecanístico real
- Advertencias y contraindicaciones del prospecto en INVIMA, imprescindibles antes de un tamizaje de seguridad
- Estudios que evalúen específicamente el ácido fólico en deficiencia de biotinidasa o de holocarboxilasa sintetasa
- Comparación frente al tratamiento estándar (biotina) para determinar si existe algún valor adicional
- Evaluación de la ruta de administración y de la vía regulatoria

<!-- review:begin co-lic-20261105-folic_acid-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluación de la ruta de administración y de la vía regulatoria, dado que no hay producto vigente en Colombia" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-folic_acid-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "cuyo registro sanitario hoy está cancelado" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay producto vigente en Colombia" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Número de registros sanitarios corregido (sin cifra fija; ver Resumen rápido) | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Quiofic (folic acid) prescribing information, Solubiomix, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b868b314-591d-458b-be82-2bcd0b73cce1) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 15 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 5 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

