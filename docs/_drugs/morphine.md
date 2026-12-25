---
layout: default
title: Morphine
parent: Solo Predicción del Modelo (L5)
nav_order: 456
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "morphine"
predicted_indications: ["myofascial pain syndrome", "manic bipolar affective disorder", "Tourette syndrome", "restless legs syndrome", "attention deficit hyperactivity disorder, inattentive type", "migraine disorder", "trichotillomania", "methemoglobinemia", "migraine with brainstem aura", "specific developmental disorder"]
description: "Morphine: nueva indicación predicha, Síndrome de dolor miofascial (myofascial pain syndrome) (nivel de evidencia L5). Indicación original: MORFINA"
---

# Morphine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Morphine: Síndrome de dolor miofascial (myofascial pain syndrome)
{: .text-alpha }

## Resumen en Una Frase

La morfina es un analgésico opioide agonista del receptor mu, con registros sanitarios locales en Colombia en solución oral e inyectable.
El modelo TxGNN predice que podría ser efectiva para el **síndrome de dolor miofascial (myofascial pain syndrome)**, pero ningún estudio recopilado evalúa directamente la morfina en esta enfermedad, por lo que el nivel de evidencia es **L5**.
Los datos compilados para este informe incluyen **0 ensayos clínicos** y **10 publicaciones**, todas indirectas.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | MORFINA |
| Nueva Indicación Predicha | Síndrome de dolor miofascial (myofascial pain syndrome) |
| Puntaje de Predicción TxGNN | 0.9975 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Morphine (traducción no oficial): «La morfina es un agonista opioide completo y es relativamente selectiva para el receptor opioide mu, aunque puede unirse a otros receptores opioides a dosis más altas. La principal acción terapéutica de la morfina es la analgesia. Como ocurre con todos los agonistas opioides completos, la morfina no presenta efecto techo para la analgesia.» Texto original en inglés: "Morphine is a full opioid agonist and is relatively selective for the mu-opioid receptor, although it can bind to other opioid receptors at higher doses. The principal therapeutic action of morphine is analgesia. Like all full opioid agonists, there is no ceiling effect for analgesia with morphine." ([DailyMed: Ms Contin (morphine sulfate) prescribing information, Rhodes Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c354b3bf-86c0-4bb8-8b1f-be2164942698), versión del 2026-08-14; consultado el 2026-11-19). Por conocimiento farmacológico general, la morfina es un agonista del receptor opioide mu con actividad analgésica central, por lo que un vínculo con el dolor musculoesquelético es plausible en teoría.

Sin embargo, los opioides no se recomiendan como tratamiento estándar del dolor miofascial. La literatura recuperada es mayormente indirecta: programas de estiramiento y uso de opioides, dolor de la articulación temporomandibular, síndrome de dolor posterior a cirugía de columna e infiltraciones perioperatorias. El estudio más cercano (2026) compara dexmedetomidina y morfina frente a ropivacaína en infiltración miofascial durante fusión espinal toracolumbar, pero es un ensayo en dolor postoperatorio, con uso local y adyuvante, distinto de la enfermedad predicha.

Por ello, la predicción se apoya sobre todo en el puntaje del modelo y no en evidencia clínica directa.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [41664327](https://pubmed.ncbi.nlm.nih.gov/41664327/) | 2026 | ECA | Asian Spine Journal | Dexmedetomidina y morfina frente a ropivacaína 0.2% en infiltración miofascial en fusión espinal; contexto de dolor postoperatorio, no de síndrome miofascial |
| [35066974](https://pubmed.ncbi.nlm.nih.gov/35066974/) | 2022 | Cohorte retrospectiva | Pain Practice | Programa estructurado de estiramientos y su efecto en el dolor miofascial y el uso de opioides en pacientes con "dolor heredado" |
| [21419546](https://pubmed.ncbi.nlm.nih.gov/21419546/) | 2011 | Revisión | J Oral Maxillofac Surg | Uso de opioides a largo plazo en disfunción de la articulación temporomandibular; no puede respaldarse ni refutarse con la evidencia actual |
| [39793344](https://pubmed.ncbi.nlm.nih.gov/39793344/) | 2025 | Estudio clínico | Eur J Obstet Gynecol Reprod Biol | Bloqueo del nervio pudendo tras inyección de toxina botulínica en dolor pélvico miofascial; la morfina no es el foco |
| [21691691](https://pubmed.ncbi.nlm.nih.gov/21691691/) | 2011 | Estudio descriptivo | Rev Assoc Med Bras | Abordaje terapéutico en 56 pacientes con síndrome de dolor posterior a cirugía de espalda |
| [7478690](https://pubmed.ncbi.nlm.nih.gov/7478690/) | 1995 | Preclínico (rata) | Pain | Dolor visceral por cálculo ureteral y su relación con hiperalgesia muscular lumbar referida |

<!-- review:begin co-lt-20261225-morphine-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Morphine como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT04887649](https://clinicaltrials.gov/study/NCT04887649) | Randomized, Controlled, Double Blind, to Evaluate the Postpartum Analgesia With Epidural Morphine: Analgesic Effect of Two Different Doses Compared to… | Phase 3 | Completed | 114 | Universidad Nacional; Maternal and Child Institute | 2009-03 – 2011-04 |
| [NCT02145975](https://clinicaltrials.gov/study/NCT02145975) | Efficacy of Fentanyl to Reduce the Time of Severe Postoperative Pain Relief Compared to Morphine | Phase 3 | Completed | 60 | Antioquia University | 2014-01 – 2014-05 |
| [NCT06875791](https://clinicaltrials.gov/study/NCT06875791) | Safety and Efficacy Trial of TV5M01 for Radiation-Induced Mucositis in Head and Neck Cancer Patients. | Phase 1/2 | Not Yet Recruiting | 40 | Fundación Valle del Lili | 2025-12-28 – 2026-12-31 |
| [NCT01602640](https://clinicaltrials.gov/study/NCT01602640) | Comparison of Morphine and Fentanyl/Midazolam in Intensive Care Unit | N/A | Completed | 90 | Clinica de los Andes IPS | 2009-01 – 2012-03 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 4 registros; la tabla muestra 4, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-morphine-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20013906 | MORFINA CLORHIDRATO 10 MG / ML | SOLUCION INYECTABLE | MORFINA | Vigente |
| 218190 | MORFINA CLORHIDRATO AL 3% SOLUCIÓN ORAL | SOLUCION ORAL | MORFINA | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-morphine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Morphine los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Forma farmacéutica | SOLUCION ORAL | 1 |
| Titular del registro | FONDO NACIONAL DE ESTUPEFACIENTES- MINISTERIO DE SALUD Y PROTECCION SOCIAL | 1 |
| Titular del registro | FONDO NACIONAL DE ESTUPEFACIENTES - HIDROMORFONA CLORHIDRATO 2 MG/ML | 1 |
| Descripción ATC | MORFINA | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-morphine-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas**: se identificaron 721 interacciones en total. Entre las de nivel mayor figuran fentanilo, dihidrocodeína, codeína, tramadol, butalbital, etanol, alprazolam y dicloralfenazona (depresión aditiva del sistema nervioso central y respiratoria). Entre las de nivel moderado figuran clorfeniramina, acebutolol, nifedipino, hidroclorotiazida, cetirizina y metformina.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Ningún estudio recopilado evalúa la morfina en el síndrome de dolor miofascial, y los opioides no son tratamiento recomendado para esta condición. La predicción se basa solo en el puntaje del modelo (L5).

**Para avanzar se necesita:**
- Estudios clínicos que evalúen directamente la morfina en síndrome de dolor miofascial
- Datos del mecanismo de acción y de advertencias y contraindicaciones del prospecto
- Evaluación del riesgo de dependencia, depresión respiratoria e hiperalgesia inducida por opioides frente a alternativas no opioides

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ms Contin (morphine sulfate) prescribing information, Rhodes Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c354b3bf-86c0-4bb8-8b1f-be2164942698) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 4 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

