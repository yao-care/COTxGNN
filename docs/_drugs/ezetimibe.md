---
layout: default
title: Ezetimibe
parent: Solo Predicción del Modelo (L5)
nav_order: 276
evidence_level: L5
indication_count: 1
monitor_inn: "EZETIMIBE"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-23
description: "Ezetimibe: nueva indicación predicha, Deficiencia de la proteína de transferencia de ésteres de colesterol (nivel de evidencia L5). Indicación original: Simvastatina combinaciones paquetes"
---

# Ezetimibe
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

## Ezetimiba: De Simvastatina en combinaciones a Deficiencia de la proteína de transferencia de ésteres de colesterol
{: .text-alpha }

## Resumen en Una Frase

Ezetimiba es un fármaco que, según el registro sanitario local, se comercializa en combinación con simvastatina (indicación registrada: "Simvastatina combinaciones paquetes"). El modelo TxGNN predice que podría ser efectivo para la **deficiencia de la proteína de transferencia de ésteres de colesterol (CETP)**, pero actualmente no hay ensayos clínicos y solo hay **2 publicaciones** de contexto general (una revisión y un estudio en animales), que no estudian directamente esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Simvastatina combinaciones paquetes |
| Nueva Indicación Predicha | Deficiencia de la proteína de transferencia de ésteres de colesterol |
| Puntaje de Predicción TxGNN | 0.9909 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 18) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ezetimibe (traducción no oficial): «La ezetimiba reduce el colesterol en sangre al inhibir la absorción del colesterol en el intestino delgado. Se ha demostrado que la diana molecular de la ezetimiba es el transportador de esteroles Niemann-Pick C1-Like 1 (NPC1L1), que participa en la captación intestinal del colesterol y de los fitoesteroles.» Texto original en inglés: "Ezetimibe reduces blood cholesterol by inhibiting the absorption of cholesterol by the small intestine. The molecular target of ezetimibe has been shown to be the sterol transporter, Niemann-Pick C1-Like 1 (NPC1L1), which is involved in the intestinal uptake of cholesterol and phytosterols." ([DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9), versión del 2026-10-08; consultado el 2026-11-19). Según el conocimiento general, ezetimiba inhibe la absorción intestinal de colesterol al bloquear la proteína NPC1L1, lo que reduce el colesterol LDL (LDL-C).

La deficiencia de CETP es una condición genética caracterizada por HDL-C marcadamente elevado y un metabolismo lipoproteico alterado. Existe un vínculo conceptual por las vías compartidas del metabolismo de lípidos, y el puntaje alto de TxGNN (0.9909) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

Sin embargo, ningún dato muestra que ezetimiba trate la deficiencia de CETP o modifique los desenlaces de los pacientes afectados. Además, esta condición no suele considerarse una que requiera terapia reductora de LDL, por lo que la justificación clínica del tratamiento no es clara. Este vínculo se basa en conocimiento general y no en los datos aportados.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [40911366](https://pubmed.ncbi.nlm.nih.gov/40911366/) | 2025 | Revisión | European Heart Journal | Panorama de dianas para reducir lípidos: además del LDL-C, destaca triglicéridos, apoB y Lp(a) como fuentes de riesgo cardiovascular residual. No estudia directamente la deficiencia de CETP. |
| [31779098](https://pubmed.ncbi.nlm.nih.gov/31779098/) | 2019 | Estudio en animales | International Journal of Molecular Sciences | Modelo de hámster heterocigoto Ldlr para evaluar un anticuerpo anti-PCSK9 en hiperlipidemia y aterosclerosis. No evalúa ezetimiba ni la deficiencia de CETP. |

<!-- review:begin co-lt-20261225-ezetimibe-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Ezetimibe como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00525824](https://clinicaltrials.gov/study/NCT00525824) | 12-week Open-label, Phase IIIb Comparing Efficacy and Safety of Rosuvastatin (CRESTOR™) in Combination With Ezetimibe | Phase 3 | Completed | 1743 | Research Site | 2007-08 – 2008-09 |
| [NCT05763875](https://clinicaltrials.gov/study/NCT05763875) | Efficacy and Safety of Inclisiran as Monotherapy in Patients With Primary Hypercholesterolemia Not Receiving Lipid-lowering Therapy. | Phase 3 | Completed | 350 | Novartis Investigative Site | 2023-03-15 – 2024-06-20 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 2 registros; la tabla muestra 2, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-ezetimibe-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19936459 | ZETIA® TABLETAS. | TABLETA | EZETIMIBE | Vigente |
| 19951296 | VYTORIN ® 10/10MG | TABLETA | SIMVASTATIN Y EZETIMIBE | Vigente |
| 19951298 | VYTORIN ® 10/20 MG | TABLETA | SIMVASTATIN Y EZETIMIBE | Vigente |
| 19951299 | VYTORIN ® 10/40 MG | TABLETA | SIMVASTATIN Y EZETIMIBE | Vigente |
| 19974991 | TIAZOMET S® | TABLETA RECUBIERTA | SIMVASTATINA COMBINACIONES PAQUETES | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-ezetimibe-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La lista puede ser parcial." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra y que los datos de este informe solo incluyen parte de los registros. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-ezetimibe-1 -->

<!-- review:begin co-lf-20261225-ezetimibe-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Ezetimibe los datos contienen 20 registro(s): 18 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 8 |
| Forma farmacéutica | TABLETA | 6 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 2 |
| Forma farmacéutica | CAPSULA BLANDA | 2 |
| Titular del registro | MEGALABS COLOMBIA S.A.S | 5 |
| Titular del registro | ORGANON LLC | 3 |
| Titular del registro | LABORATORIOS MK S.A.S. | 2 |
| Titular del registro | FARMACEUTICA PARAGUAYA S.A | 2 |
| Titular del registro | COLOMBIANA DE SUMINISTROS MEDICOS HOSPITALARIOS LTDA - COLMED LTDA | 2 |
| Titular del registro | LABORATORIOS LEGRAND S.A. | 2 |
| Titular del registro | otros 2 valor(es) | 2 |
| Descripción ATC | SIMVASTATIN Y EZETIMIBE | 5 |
| Descripción ATC | SIMVASTATINA COMBINACIONES PAQUETES | 4 |
| Descripción ATC | ATORVASTATINA Y EZETIMIBE | 4 |
| Descripción ATC | ROSUVASTATINA Y EZETIMIBA | 4 |
| Descripción ATC | otros 1 valor(es) | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 18 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-ezetimibe-1 -->

## Consideraciones de Seguridad

- **Relaciones de contraindicación registradas en el grafo de conocimiento** (no provienen del texto del prospecto): pancreatitis, enfermedad hepática, enfermedad de la vesícula biliar, miopatía, enfermedad muscular, enfermedad del músculo esquelético, parálisis periódica familiar, abuso/dependencia de sustancias, rabdomiólisis y fascitis nodular.
- **Interacciones farmacológicas**: se identificaron 100 interacciones en total. Las de nivel moderado incluyen ácido quenodesoxicólico, eluxadolina, rosuvastatina y simvastatina. Otras (calcitriol, pantoprazol, glimepirida, mesalazina, doxiciclina, metformina, omeprazol, morfina, entre otras) tienen nivel de gravedad no determinado.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo (L5): no hay ensayos clínicos ni estudios que evalúen ezetimiba en la deficiencia de CETP, y la necesidad clínica de reducir el LDL en esta condición es dudosa.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de ezetimiba en los datos compilados.
- Evidencia directa (preclínica o clínica) sobre ezetimiba en la deficiencia de CETP.
- Justificación clínica de que esta población se beneficiaría de una terapia reductora de LDL.
- Advertencias y contraindicaciones del prospecto del INVIMA para la evaluación de seguridad.
- Revisión de las relaciones de contraindicación del grafo de conocimiento (hígado, músculo, páncreas) frente a la población objetivo.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9) |
| 2026-11-24 | Eliminado: "La lista puede ser parcial." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 18 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 2 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

