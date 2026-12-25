---
layout: default
title: Rosuvastatin
parent: Solo Predicción del Modelo (L5)
nav_order: 571
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Rosuvastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "brain stem infarction", "HIV infectious disease", "hypoalphalipoproteinemia", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "ABri amyloidosis"]
description: "Rosuvastatin: nueva indicación predicha, Cholesterol-ester transfer protein deficiency (nivel de evidencia L5). Indicación original: ROSUVASTATINA"
---

# Rosuvastatin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Rosuvastatin: Cholesterol-ester transfer protein deficiency
{: .text-alpha }

## Resumen en Una Frase

Rosuvastatina es una estatina (inhibidor de la HMG-CoA reductasa) utilizada originalmente para tratar alteraciones de los lípidos en sangre, como la hiperlipidemia y la dislipidemia.
El modelo TxGNN predice que podría ser efectiva para **Hipercolesterolemia familiar**, con **12 ensayos clínicos** y **12 publicaciones** que actualmente respaldan esta dirección.
Cabe aclarar que esta es en gran medida una indicación ya establecida de las estatinas, por lo que confirma un uso conocido más que un hallazgo de reposicionamiento novedoso.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | ROSUVASTATINA; ACIDO FENOFIBRICO. ROSUVASTATINA |
| Nueva Indicación Predicha | Cholesterol-ester transfer protein deficiency |
| Puntaje de Predicción TxGNN | 0.9954 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 17) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Rosuvastatin (traducción no oficial): «CRESTOR es un inhibidor de la HMG‑CoA reductasa, la enzima limitante de la velocidad que convierte la 3‑hidroxi‑3‑metilglutaril coenzima A en mevalonato, un precursor del colesterol.» Texto original en inglés: "CRESTOR is an inhibitor of HMG‑CoA reductase, the rate-limiting enzyme that converts 3‑hydroxy‑3‑methylglutaryl coenzyme A to mevalonate, a precursor of cholesterol." ([DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee), versión del 2026-09-23; consultado el 2026-11-19). Según el conocimiento farmacológico general, rosuvastatina inhibe de forma competitiva la HMG-CoA reductasa, enzima clave en la síntesis hepática de colesterol. Esto reduce el colesterol intracelular en el hígado y aumenta la expresión de receptores de LDL, con la consiguiente disminución del colesterol LDL (LDL-C) y del colesterol total.

La indicación original (alteraciones lipídicas) y la hipercolesterolemia familiar comparten el mismo problema de fondo: niveles elevados de LDL-C. En la forma familiar, el defecto genético (típicamente en el receptor de LDL) agrava ese cuadro. Los datos de farmacología también señalan que la rosuvastatina se usa en hiperlipidemia primaria, dislipidemia mixta e hipertrigliceridemia.

Por ello, el mecanismo es directamente aplicable. Sin embargo, el uso en hipercolesterolemia familiar es un uso ya aceptado de las estatinas, por lo que la predicción del modelo es una confirmación de una indicación conocida y no un reposicionamiento novedoso.

---

## Evidencia de Ensayos Clínicos

Se listan los ensayos más relevantes para hipercolesterolemia familiar (se priorizan los que evalúan directamente la rosuvastatina).

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00654602](https://clinicaltrials.gov/study/NCT00654602) | Fase 3 | Completado | 1500 | Estudio abierto de 48 semanas sobre eficacia y seguridad de rosuvastatina para reducir LDL-C en dislipidemia IIa/IIb, incluida hipercolesterolemia familiar heterocigota |
| [NCT00654446](https://clinicaltrials.gov/study/NCT00654446) | Fase 3 | Completado | 442 | Estudio aleatorizado de 6 semanas que describe los efectos renales de rosuvastatina frente a simvastatina en dislipidemia, incluida hipercolesterolemia familiar heterocigota |
| [NCT01078675](https://clinicaltrials.gov/study/NCT01078675) | Fase 3 | Completado | 315 | Estudio abierto de eficacia y seguridad a 2 años en niños y adolescentes (6 a <18 años) con hipercolesterolemia familiar |
| [NCT00355615](https://clinicaltrials.gov/study/NCT00355615) | Fase 3 | Completado | 173 | Estudio doble ciego controlado con placebo de 12 semanas, con seguimiento abierto de 40 semanas, en niños de 10 a 17 años con hipercolesterolemia familiar heterocigota |
| [NCT02226198](https://clinicaltrials.gov/study/NCT02226198) | Fase 3 | Completado | 20 | Estudio cruzado, doble ciego y controlado con placebo en niños y adolescentes con hipercolesterolemia familiar homocigota |
| [NCT02434497](https://clinicaltrials.gov/study/NCT02434497) | Fase 3 | Completado | 9 | Extensión abierta a largo plazo para evaluar la seguridad en niños y adolescentes con hipercolesterolemia familiar homocigota |
| [NCT06910098](https://clinicaltrials.gov/study/NCT06910098) | No aplica | Completado | 195 | Efecto de distintas dosis de rosuvastatina sobre LDL, creatina fosfoquinasa y AST |
| [NCT02748057](https://clinicaltrials.gov/study/NCT02748057) | Fase 3 | Completado | 135 | Seguridad a largo plazo de ezetimiba más rosuvastatina en pacientes japoneses con hipercolesterolemia no controlada con monoterapia |
| [NCT01709500](https://clinicaltrials.gov/study/NCT01709500) | Fase 3 | Completado | 249 | Alirocumab frente a placebo en hipercolesterolemia familiar heterocigota no controlada con su tratamiento hipolipemiante; el papel de la rosuvastatina (terapia de base o agente evaluado) no puede confirmarse |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | Fase 3 | Completado | 153 | Alirocumab frente a placebo en niños y adolescentes con hipercolesterolemia familiar heterocigota; la rosuvastatina no es el agente evaluado |
| [NCT03510715](https://clinicaltrials.gov/study/NCT03510715) | Fase 3 | Completado | 18 | Alirocumab en niños y adolescentes con hipercolesterolemia familiar homocigota; la rosuvastatina no es el agente evaluado |
| [NCT07474649](https://clinicaltrials.gov/study/NCT07474649) | Fase 3 | Aún no recluta | 103 | Terapia triple con ácido bempedoico, ezetimiba y estatina de alta intensidad (atorvastatina o rosuvastatina) sobre la placa coronaria; sin resultados |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [20223367](https://pubmed.ncbi.nlm.nih.gov/20223367/) | 2010 | ECA | J Am Coll Cardiol | Evaluación de eficacia y seguridad de rosuvastatina en niños con hipercolesterolemia familiar |
| [28838366](https://pubmed.ncbi.nlm.nih.gov/28838366/) | 2017 | Cohorte | J Am Coll Cardiol | Eficacia de rosuvastatina en niños con hipercolesterolemia familiar homocigota y su relación con las mutaciones genéticas |
| [12269853](https://pubmed.ncbi.nlm.nih.gov/12269853/) | 2002 | Revisión | Drugs | Rosuvastatina fue superior a atorvastatina, simvastatina y pravastatina para mejorar el perfil lipídico en hipercolesterolemia |
| [15531000](https://pubmed.ncbi.nlm.nih.gov/15531000/) | 2004 | Revisión | Clin Ther | Rosuvastatina indicada para reducir colesterol total, LDL-C y triglicéridos, y elevar HDL-C, incluida la hipercolesterolemia familiar homocigota |
| [26387811](https://pubmed.ncbi.nlm.nih.gov/26387811/) | 2016 | Estudio farmacocinético | Eur J Clin Pharmacol | Farmacocinética poblacional de rosuvastatina en pacientes pediátricos con hipercolesterolemia familiar heterocigota |
| [36928267](https://pubmed.ncbi.nlm.nih.gov/36928267/) | 2023 | Cohorte | J Atheroscler Thromb | Tasas de logro de metas de LDL-C en pacientes de alto riesgo aterosclerótico en Japón |
| [28437620](https://pubmed.ncbi.nlm.nih.gov/28437620/) | 2017 | Guía clínica | Endocr Pract | Guías de la AACE/ACE para el manejo de la dislipidemia y la prevención cardiovascular |
| [40254247](https://pubmed.ncbi.nlm.nih.gov/40254247/) | 2025 | Preclínico | Toxicology | Miotoxicidad de estatinas lipofílicas e hidrofílicas en células musculares derivadas de iPSC de pacientes con hipercolesterolemia familiar |
| [34029164](https://pubmed.ncbi.nlm.nih.gov/34029164/) | 2021 | Preclínico | Stem Cells Dev | Generación de células madre pluripotentes inducidas de pacientes con hipercolesterolemia familiar |
| [20531065](https://pubmed.ncbi.nlm.nih.gov/20531065/) | 2010 | Reporte de caso | South Med J | Trombocitopenia grave inducida por rosuvastatina en un paciente de 65 años |
| [24849689](https://pubmed.ncbi.nlm.nih.gov/24849689/) | 2014 | Revisión | Consult Pharm | Diabetes incidente asociada a estatinas |
| [25760954](https://pubmed.ncbi.nlm.nih.gov/25760954/) | 2015 | Revisión | Cochrane Database Syst Rev | Eficacia de atorvastatina para reducir lípidos (no es específica de rosuvastatina) |

---

<!-- review:begin co-lt-20261225-rosuvastatin-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Rosuvastatin como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00239681](https://clinicaltrials.gov/study/NCT00239681) | JUPITER - Crestor 20mg Versus Placebo in Prevention of Cardiovascular (CV) Events | Phase 3 | Terminated | 17802 | Research Site | 2003-02 – 2008-09 |
| [NCT00525824](https://clinicaltrials.gov/study/NCT00525824) | 12-week Open-label, Phase IIIb Comparing Efficacy and Safety of Rosuvastatin (CRESTOR™) in Combination With Ezetimibe | Phase 3 | Completed | 1743 | Research Site | 2007-08 – 2008-09 |
| [NCT04359095](https://clinicaltrials.gov/study/NCT04359095) | Effectiveness and Safety of Medical Treatment for SARS-CoV-2 (COVID-19) in Colombia | Phase 2/3 | Completed | 650 | Clinica santa Maria del lago · Clínica Reina Sofía · Fundacion Cardio Infantil y 3 centro(s) más | 2020-08-18 – 2021-06-30 |
| [NCT03127631](https://clinicaltrials.gov/study/NCT03127631) | A Study for Cardiovascular and Lifestyle Risk Factors in Prostate Cancer Patients | N/A | Active Not Recruiting | 5000 | Hospital Universitario San Ignacio · FOSCAL · Fundacio Valle de Lili | 2015-10-21 – 2026-12-31 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-rosuvastatin-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19942772 | CRESTOR® 10 MG | TABLETA CUBIERTA CON PELICULA | ROSUVASTATINA | Vigente |
| 19985046 | CARDIOMAX® 20MG TABLETAS RECUBIERTAS | TABLETA SUBLINGUAL | ROSUVASTATINA | Vigente |
| 19987776 | CRESTOR® 40 MG | TABLETA RECUBIERTA | ROSUVASTATINA | Vigente |
| 19991863 | ROSUVASTATINA10 MG | TABLETA RECUBIERTA | ROSUVASTATINA | Vigente |
| 19991912 | REX® 10 MG TABLETAS | TABLETA CUBIERTA CON PELICULA | ROSUVASTATINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-rosuvastatin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Rosuvastatin los datos contienen 20 registro(s): 17 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 10 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 3 |
| Forma farmacéutica | CAPSULA BLANDA | 3 |
| Forma farmacéutica | TABLETA SUBLINGUAL | 1 |
| Titular del registro | LABORATORIO FRANCO COLOMBIANO - LAFRANCOL S.A.S. | 3 |
| Titular del registro | TECNOQUIMICAS S.A. | 3 |
| Titular del registro | PROCAPS S.A. | 3 |
| Titular del registro | ASTRAZENECA COLOMBIA S.A.S | 2 |
| Titular del registro | LABORATORIOS BUSSIÉ S.A. | 1 |
| Titular del registro | LAFRANCOL INTERNACIONAL S.A.S. | 1 |
| Titular del registro | otros 4 valor(es) | 4 |
| Descripción ATC | ROSUVASTATINA | 16 |
| Descripción ATC | ROSUVASTATINA Y EZETIMIBA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 17 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-rosuvastatin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones y condiciones de riesgo (según el grafo de conocimiento del modelo, no el texto del prospecto)**: enfermedad hepática, enfermedad de la vesícula biliar, hipotiroidismo, mixedema, hipotiroidismo congénito, miopatía, enfermedades musculares y del músculo esquelético, parálisis periódica familiar, abuso o dependencia de sustancias, rabdomiólisis, fascitis nodular, lesiones y proteinuria.
- **Interacciones farmacológicas**: la consulta se completó, pero solo registró la interacción con su diana farmacológica (HMG-CoA reductasa), lo que corresponde al mecanismo de acción y no a una interacción con otro fármaco. En la literatura se señalan posibles interacciones a revisar con ciertos inhibidores de proteasa antirretrovirales y con ciclosporina.
- **Señales en la literatura**: reportes de trombocitopenia grave (caso aislado), mialgia y miotoxicidad asociadas a estatinas, y mayor riesgo de diabetes incidente con el uso de estatinas.

<!-- review:begin co-lic-20261105-rosuvastatin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros figuran como cancelados, por lo que actualmente no hay registros vigentes en Colombia para estos productos." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-rosuvastatin-1 -->

Se recomienda consultar el prospecto para las advertencias oficiales, ya que no se dispone de ellas en la información compilada.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Hay varios ensayos de Fase 3 completados con rosuvastatina en hipercolesterolemia familiar, tanto en adultos como en niños (por ejemplo, NCT00654602, NCT01078675, NCT02226198), lo que corresponde a un nivel de evidencia L1. Sin embargo, es una indicación ya establecida y no un reposicionamiento novedoso.

<!-- review:begin co-lic-20261105-rosuvastatin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Sin embargo, es una indicación ya establecida y no un reposicionamiento novedoso, y en Colombia no hay registros vigentes de los productos con rosuvastatina." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-rosuvastatin-2 -->

**Para avanzar se necesita:**
- Verificar la disponibilidad local.
- Obtener y revisar el prospecto del INVIMA con advertencias y contraindicaciones oficiales.
- Confirmar los datos del mecanismo de acción en DrugBank.
- Establecer un plan de monitoreo de seguridad: miopatía y rabdomiólisis, función hepática y renal, función tiroidea, y revisión de interacciones farmacológicas.
- Considerar que las demás predicciones (por ejemplo, VIH, infarto de tronco encefálico) tienen evidencia limitada o solo preclínica y deben mantenerse en espera.

<!-- review:begin co-lic-20261105-rosuvastatin-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Verificar la disponibilidad local, ya que ambos registros sanitarios están cancelados (posible nueva solicitud o confirmación de otros registros)." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-rosuvastatin-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Ambos registros figuran como cancelados, por lo que actualmente no hay registros vigentes en Colombia para estos productos" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y en Colombia no hay registros vigentes de los productos con rosuvastatina" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "ya que ambos registros sanitarios están cancelados (posible nueva solicitud o confirmación de otros registros)" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 17 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

