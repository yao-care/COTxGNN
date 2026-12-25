---
layout: default
title: Omeprazol
parent: Solo Predicción del Modelo (L5)
nav_order: 628
evidence_level: L5
indication_count: 1
drugbank_id: DB00338
monitor_inn: "Omeprazole"
predicted_indications: ["duodenal obstruction"]
last_modified_at: 2026-12-23
description: "Omeprazol: nueva indicación predicha, Obstrucción duodenal (duodenal obstruction) (nivel de evidencia L5). Indicación original: OMEPRAZOL"
---

# Omeprazol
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

## Omeprazol: Obstrucción duodenal (duodenal obstruction)
{: .text-alpha }

## Resumen en Una Frase

Omeprazol es un inhibidor de la bomba de protones que suprime la secreción de ácido gástrico.
El modelo TxGNN predice que podría ser efectivo para **obstrucción duodenal (duodenal obstruction)**,
pero la evidencia es muy limitada: **1 ensayo clínico** (sin relación directa con la enfermedad) y **5 publicaciones** (casos clínicos y revisiones en los que la obstrucción duodenal aparece de forma secundaria).

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | OMEPRAZOL |
| Nueva Indicación Predicha | Obstrucción duodenal (duodenal obstruction) |
| Puntaje de Predicción TxGNN | 0.9964 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 15) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Omeprazol (traducción no oficial): «El omeprazol pertenece a una clase de compuestos antisecretores, los bencimidazoles sustituidos, que suprimen la secreción de ácido gástrico mediante la inhibición específica del sistema enzimático H + /K + ATPasa en la superficie secretora de la célula parietal gástrica. Dado que este sistema enzimático se considera la bomba de ácido (protones) de la mucosa gástrica, el omeprazol se ha caracterizado como un inhibidor de la bomba de ácido gástrico, en el sentido de que bloquea el paso final de la producción de ácido.» Texto original en inglés: "Omeprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the H + /K + ATPase enzyme system at the secretory surface of the gastric parietal cell. Because this enzyme system is regarded as the acid (proton) pump within the gastric mucosa, omeprazole has been characterized as a gastric acid-pump inhibitor, in that it blocks the final step of acid production." ([DailyMed: omeprazole prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=205652e1-7fbc-4b6a-bbd6-2fd346d812df), versión del 2026-11-17; consultado el 2026-12-21). Según el conocimiento farmacológico general, el omeprazol inhibe de forma irreversible la H+/K+-ATPasa gástrica y reduce la secreción de ácido.

Cuando la obstrucción duodenal se debe a una úlcera duodenal activa, la supresión ácida podría favorecer la cicatrización de la úlcera y reducir la inflamación y el edema, lo que aliviaría el estrechamiento. Sería poco probable que revirtiera estenosis fibróticas, compresiones malignas o extrínsecas ni obstrucciones congénitas.

Los registros disponibles tampoco establecen un beneficio en la obstrucción duodenal asociada a la enfermedad de Crohn. La plausibilidad mecanística es, por tanto, limitada a un subconjunto de causas, y la similitud con la indicación original aún no ha sido analizada.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00557921](https://clinicaltrials.gov/study/NCT00557921) | Fase 3 | Terminado | 5000 | Ensayo COGENT-1: clopidogrel + omeprazol frente a clopidogrel para reducir eventos gastrointestinales altos (sangrado y úlcera) en pacientes con aspirina. No evalúa obstrucción duodenal. Terminado de forma anticipada; la inscripción puede ser la planificada. |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [9306611](https://pubmed.ncbi.nlm.nih.gov/9306611/) | 1997 | Reporte de caso | Surgery Today | Enfermedad de Crohn duodenal con obstrucción persistente de la salida gástrica; requirió cirugía. |
| [9005711](https://pubmed.ncbi.nlm.nih.gov/9005711/) | 1996 | Reporte de caso con revisión | Acta Médica Portuguesa | Crohn gastroduodenal con signos de obstrucción; prednisolona y omeprazol no fueron eficaces y se necesitó cirugía. |
| [7795284](https://pubmed.ncbi.nlm.nih.gov/7795284/) | 1995 | Observacional / caso | Ital J Gastroenterol | Estenosis del bulbo duodenal con úlcera; 4 meses de omeprazol no modificaron el cuadro endoscópico, y la curación se logró al erradicar *H. pylori*. |
| [8165479](https://pubmed.ncbi.nlm.nih.gov/8165479/) | 1994 | Reporte de caso / serie | Surgical Endoscopy | Úlcera marginal gigante tras gastroenterostomía; las complicaciones incluyen obstrucción. |
| [1475769](https://pubmed.ncbi.nlm.nih.gov/1475769/) | 1992 | Revisión | Therapeutische Umschau | Diagnóstico de la enfermedad ulcerosa péptica; menciona la obstrucción de la salida gástrica. |

<!-- review:begin co-lt-20261225-omeprazol-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Omeprazol como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00141102](https://clinicaltrials.gov/study/NCT00141102) | Study Of Celecoxib Or Diclofenac And Omeprazole For Gastrointestinal (GI) Safety In High GI Risk Patients With Arthritis | Phase 4 | Completed | 4484 | Pfizer Investigational Site | 2005-10 – 2009-05 |
| [NCT01661101](https://clinicaltrials.gov/study/NCT01661101) | Management of Myocardial Injury After Noncardiac Surgery Trial | Phase 3 | Completed | 1754 | Clinica Foscal · Fundacion Cardioinfantil - Instituto de Cardiologia | 2013-01 – 2018-03-01 |
| [NCT00719420](https://clinicaltrials.gov/study/NCT00719420) | Clarithromycin, Amoxicillin, and Metronidazole Based Regimens to Treat Helicobacter Pylori Infections in Colombia | Phase 3 | Completed | 151 | Universidad del Valle | 2006-04 – 2007-02 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 3 registros; la tabla muestra 3, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-omeprazol-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19922566 | OMEPRAZOL 40 MG | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | OMEPRAZOL | Vigente |
| 19989805 | SUMICETRON® 40 MG | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | OMEPRAZOL | Vigente |
| 20044344 | K- DELPRAZOL® | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | OMEPRAZOL | Vigente |
| 20056433 | ULCEPAR® 20 MG | CAPSULA DURA | OMEPRAZOL | Vigente |
| 20066112 | OMEPRAZOL 40 MG | CAPSULA DURA | OMEPRAZOL | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

La lista de registros puede ser parcial: existen al menos 20 registros sanitarios en los datos compilados.

<!-- review:begin co-lf-20261225-omeprazol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Omeprazol los datos contienen 20 registro(s): 15 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 9 |
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 5 |
| Forma farmacéutica | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | VITALIS S.A.C.I. | 1 |
| Titular del registro | BLAU FARMACEUTICA COLOMBIA S.A.S | 1 |
| Titular del registro | LABORATORIOS DELTA S.A.S | 1 |
| Titular del registro | PATMAR S.A. | 1 |
| Titular del registro | COLMED LTDA | 1 |
| Titular del registro | GLOBAL INTERNATIONAL MEDICINE S.A.S. GIMED S.A.S. | 1 |
| Titular del registro | otros 9 valor(es) | 9 |
| Descripción ATC | OMEPRAZOL | 15 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 15 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-omeprazol-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Ningún estudio citado evalúa directamente el omeprazol en la obstrucción duodenal; los casos publicados describen más bien falta de respuesta en estenosis establecidas. La predicción del modelo (0,9964) no está respaldada por evidencia clínica directa, por lo que se clasifica como L5.

**Para avanzar se necesita:**
- Definir las causas de obstrucción duodenal en las que la supresión ácida sería plausible (por ejemplo, edema por úlcera activa).
- Datos del mecanismo de acción y de seguridad (advertencias, contraindicaciones) tomados del prospecto de INVIMA.
- Revisión sistemática de la literatura y, si procede, estudios observacionales en obstrucción por úlcera duodenal.
- Verificar el registro del ensayo NCT00557921 y confirmar su relevancia.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: omeprazole prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=205652e1-7fbc-4b6a-bbd6-2fd346d812df) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: omeprazole prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=205652e1-7fbc-4b6a-bbd6-2fd346d812df) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 15 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 3 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

