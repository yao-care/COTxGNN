---
layout: default
title: Propranolol
parent: Solo Predicción del Modelo (L5)
nav_order: 540
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Propranolol: nueva indicación predicha, Miopatía distal, tipo Tateyama (nivel de evidencia L5). Indicación original: Propranolol"
monitor_inn: "propranolol"
predicted_indications: ["distal myopathy, Tateyama type", "congenital myopathy with excess of thin filaments", "chondroma", "cirrhotic cardiomyopathy"]
---

# Propranolol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Propranolol: De Propranolol (indicación no detallada en el registro) a Miopatía distal, tipo Tateyama
{: .text-alpha }

## Resumen en Una Frase

Propranolol es un betabloqueante no selectivo cuyos registros sanitarios en Colombia (tabletas orales) no detallan la indicación aprobada; en ellos solo figura el nombre del principio activo.
El modelo TxGNN predice que podría ser efectivo para **miopatía distal tipo Tateyama**, con un puntaje alto (0.9940), pero **sin ensayos clínicos ni publicaciones** que respalden esta predicción específica.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Propranolol (el registro no especifica la indicación; el texto aprobado solo repite el nombre del fármaco) |
| Nueva Indicación Predicha | Miopatía distal, tipo Tateyama |
| Puntaje de Predicción TxGNN | 0.9940 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Propranolol (traducción no oficial): «No se ha establecido el mecanismo del efecto antihipertensivo del propranolol. Entre los factores que contribuyen a la acción antihipertensiva se encuentran: la disminución del gasto cardíaco, la inhibición de la liberación de renina por los riñones y la disminución del flujo simpático tónico desde los centros vasomotores del cerebro.» Texto original en inglés: "The mechanism of the antihypertensive effect of propranolol has not been established. Among factors that contribute to the antihypertensive action are: decreased cardiac output, inhibition of renin release by the kidneys, and diminution of tonic sympathetic nerve outflow from vasomotor centers in the brain." ([DailyMed: Inderal Xl (propranolol hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac196ff5-9215-402b-bc57-69aa87f8bade), versión del 2026-08-27; consultado el 2026-11-19). Según la información conocida, propranolol es un betabloqueante no selectivo, usado ampliamente en hipertensión, arritmias, angina, temblor y prevención de hemorragia por várices, entre otros usos. Sin embargo, no hay respaldo en los datos para vincular este mecanismo con la miopatía distal tipo Tateyama.

El análisis de la relación mecanística concluye que no existe un vínculo respaldado: el puntaje del modelo es alto, pero no hay ensayos ni literatura, y plantear un bloqueo betaadrenérgico como racional para esta miopatía distal rara es especulativo.

Por ello, esta predicción debe leerse como una señal computacional que requiere validación, no como una hipótesis terapéutica sustentada.

### Otras predicciones del modelo

| Posición | Enfermedad predicha | Puntaje TxGNN | Nivel de evidencia | Recomendación |
|---|---|---|---|---|
| 2 | Miopatía congénita con exceso de filamentos delgados | 0.9930 | L5 | Hold |
| 4 | Condroma | 0.9914 | L5 | Hold |
| 5 | Miocardiopatía cirrótica | 0.9912 | L5 | Pregunta de investigación |
| 6 | Miocardiopatía | 0.9912 | L5 | Pregunta de investigación |

Las predicciones 5 y 6 son las únicas con literatura asociada. La miocardiopatía (en particular la hipertrófica) es un uso ya establecido de los betabloqueantes, por lo que confirma un uso existente más que un reposicionamiento nuevo. En la miocardiopatía cirrótica la señal es mixta: un reporte de 2024 sugiere que propranolol corrige el intervalo QT prolongado, mientras que otros estudios indican efectos cardiovasculares atenuados y posible daño circulatorio y renal en enfermedad avanzada.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para miopatía distal tipo Tateyama.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para miopatía distal tipo Tateyama.

---

<!-- review:begin co-lt-20261225-propranolol-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Propranolol como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01784250](https://clinicaltrials.gov/study/NCT01784250) | Efficacy of Clonidine and Propranolol in Dentistry (AAA) | Phase 2 | Unknown | 60 | Cooperative University | 2012-08 – 2013-04 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-propranolol-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19978181 | PROPRANOLOL 40 MG TABLETAS | TABLETA | PROPRANOLOL | Vigente |
| 35618 | PROPRANOLOL CLORHIDRATO 40 MG TABLETAS | TABLETA | PROPRANOLOL | Vigente |
| 35619 | PROPRANOLOL80 MG TABLETAS | TABLETA | PROPRANOLOL | Vigente |
| 57771 | PROPRANOLOL CLORHIDRATO 40 MG. TABLETAS | TABLETA | PROPRANOLOL | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-propranolol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Propranolol los datos contienen 4 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 4 |
| Titular del registro | TECNOQUIMICAS S.A. | 2 |
| Titular del registro | NOVAMED S.A.S. | 1 |
| Titular del registro | PENTACOOP S.A. | 1 |
| Descripción ATC | PROPRANOLOL | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-propranolol-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones sugeridas por el grafo de conocimiento** (relaciones fármaco-enfermedad del modelo, no texto de prospecto): bronquitis, trastornos de ansiedad, trastorno neurótico, trastorno distímico, enfermedad renal, piouréter, pancreatitis, enfermedad hepática, enfermedad de la vesícula biliar, lupus eritematoso sistémico (incluido el pediátrico), miopatía, enfermedad muscular y del músculo esquelético, parálisis periódica familiar, deficiencia de potasio, diabetes mellitus, cetoacidosis diabética, hiperuricemia, hiperparatiroidismo, osteítis fibrosa, coma hepático, encefalopatía hepática, ictericia neonatal, anuria, gota, hipercalcemia, nefrocalcinosis, trastornos del metabolismo del fósforo y miastenia gravis.
  - **Dato relevante:** el grafo incluye *miopatía*, *enfermedad muscular* y *enfermedad del músculo esquelético* como contraindicaciones, lo que va en sentido contrario a la nueva indicación predicha y exige especial cautela.
- **Interacciones farmacológicas:** se identificaron 307 interacciones. Entre las principales:
  - **Mayor:** epinefrina.
  - **Moderadas:** hidrocortisona, metscopolamina, hiosciamina, bupropión, triamcinolona, morfina, atropina, dexametasona, lorcaserina, betametasona, fosfato de calcio, budesonida, acetato de calcio, canagliflozina, clorpropamida, cimetidina.
  - **Menores:** ácido ascórbico, ácido acetilsalicílico, óxido de magnesio.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para miopatía distal tipo Tateyama se basa únicamente en el puntaje del modelo, sin ensayos, literatura ni vínculo mecanístico sustentado. Además, el grafo de conocimiento lista la miopatía y las enfermedades musculares como contraindicaciones.

<!-- review:begin co-lic-20261105-propranolol-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el grafo de conocimiento lista la miopatía y las enfermedades musculares como contraindicaciones, y en Colombia no hay registros vigentes del producto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-propranolol-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto oficial de INVIMA (advertencias y contraindicaciones), pues su ausencia bloquea el tamizaje de seguridad.
- Obtener datos del mecanismo de acción desde DrugBank para evaluar el vínculo mecanístico.
- Revisión de literatura dirigida sobre betabloqueo en miopatías distales y la plausibilidad biológica.
- Considerar priorizar las predicciones con algo de literatura (miocardiopatía cirrótica) como preguntas de investigación, verificando primero los diseños de los estudios, de los cuales solo se dispuso de títulos.

<!-- review:begin co-lic-20261105-propranolol-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Verificar la situación regulatoria: no hay registros vigentes en Colombia, por lo que habría que definir la vía para un producto comercializable. / Considerar priorizar las predicciones con algo de literatura (miocardiopatía cirrótica) como preguntas de investigación, verificando primero los diseños de los estudios, de los cuales solo se dispuso de títulos." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-propranolol-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y en Colombia no hay registros vigentes del producto" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Verificar la situación regulatoria: no hay registros vigentes en Colombia, por lo que habría que definir la vía para un producto comercializ" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Inderal Xl (propranolol hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac196ff5-9215-402b-bc57-69aa87f8bade) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

