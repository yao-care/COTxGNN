---
layout: default
title: Olmesartan
parent: Solo Predicción del Modelo (L5)
nav_order: 481
evidence_level: L5
indication_count: 10
drugbank_id: DB00275
last_modified_at: 2026-12-23
monitor_inn: "OLMESARTAN"
predicted_indications: ["Prinzmetal angina", "hypotrichosis simplex of the scalp", "migraine disorder", "alopecia", "pulmonary hypertension", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "kyphoscoliotic heart disease", "open-angle glaucoma"]
description: "Olmesartan: nueva indicación predicha, Prinzmetal angina (nivel de evidencia L5). Indicación original: OLMERSARTAN MEDOXOMIL Y DIURETICOS"
---

# Olmesartan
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

## Olmesartan: Prinzmetal angina
{: .text-alpha }

## Resumen en Una Frase

Olmesartán (como olmesartán medoxomilo) es un bloqueador del receptor AT1 de angiotensina II, registrado en Colombia en una combinación con diuréticos.
El modelo TxGNN predice que podría ser efectivo para **angina de Prinzmetal**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta indicación específica; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | OLMERSARTAN MEDOXOMIL Y DIURETICOS |
| Nueva Indicación Predicha | Prinzmetal angina |
| Puntaje de Predicción TxGNN | 0.9984 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 19) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Olmesartan (traducción no oficial): «La angiotensina II se forma a partir de la angiotensina I en una reacción catalizada por la enzima convertidora de angiotensina (ECA, cininasa II). La angiotensina II es el principal agente presor del sistema renina-angiotensina, con efectos que incluyen vasoconstricción, estimulación de la síntesis y liberación de aldosterona, estimulación cardíaca y reabsorción renal de sodio. […] El olmesartán bloquea los efectos vasoconstrictores de la angiotensina II al bloquear selectivamente la unión de la angiotensina II al receptor AT 1 en el músculo liso vascular.» Texto original en inglés: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation and renal reabsorption of sodium. […] Olmesartan blocks the vasoconstrictor effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in vascular smooth muscle." ([DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df), versión del 2025-09-23; consultado el 2026-12-01). Según la información conocida, olmesartán es un antagonista del receptor AT1 de angiotensina II con efectos vasodilatadores y antihipertensivos. Su eficacia en hipertensión está establecida, y mecanísticamente podría relacionarse con el vasoespasmo coronario.

La relación entre la indicación original (hipertensión, tratada con la combinación con diuréticos) y la angina de Prinzmetal es indirecta: ambas implican regulación del tono vascular. Sin embargo, esta conexión es especulativa. Los bloqueadores de los canales de calcio y los nitratos son el tratamiento establecido para la angina vasoespástica, y no se recuperó evidencia clínica ni bibliográfica de olmesartán en esta enfermedad.

El puntaje alto del modelo (0.9984) debe interpretarse con cautela: proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni prueba de eficacia.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para esta indicación.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta indicación.

<!-- review:begin co-lic-20261105-olmesartan-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El único registro sanitario está cancelado, por lo que no hay producto vigente con olmesartán en Colombia según los datos compilados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-olmesartan-1 -->

<!-- review:begin co-lt-20261225-olmesartan-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Olmesartan como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT00139698](https://clinicaltrials.gov/study/NCT00139698) | Olmesartan Alone or in Combination With Hydrochlorothiazide in Subjects With Mild to Moderate Essential Hypertension | Phase 3 | Completed | 410 | Pfizer Investigational Site | 2005-09 – 2006-07 |
| [NCT00151775](https://clinicaltrials.gov/study/NCT00151775) | Assessment of Efficacy and Safety of Olmesartan Medoxomil in Children and Adolescent Patients With High Blood Pressure | Phase 2/3 | Completed | 362 | Bogotá · Cali-Valle | 2005-05 – 2008-09 |
| [NCT01692301](https://clinicaltrials.gov/study/NCT01692301) | Study of the Safety and Efficacy of LCZ696 on Arterial Stiffness in Elderly Patients With Hypertension | Phase 2 | Completed | 454 | Novartis Investigative Site | 2012-12 – 2015-04 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 3 registros; la tabla muestra 3, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-olmesartan-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19954948 | OLMETEC 20 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | OLMESARTAN MEDOXIMIL | Vigente |
| 19954949 | OLMETEC HCT 20/12.5 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | OLMERSARTAN MEDOXOMIL Y DIURETICOS | Vigente |
| 19954951 | OLMETEC HCT 40/12.5 MG TABLETASRECUBIERTAS | TABLETA RECUBIERTA | OLMERSARTAN MEDOXOMIL Y DIURETICOS | Vigente |
| 20022567 | OLMETECANLO 40 MG / 10 MG | TABLETA RECUBIERTA | TELMISARTAN Y AMLODIPINO | Vigente |
| 20022571 | OLMETECANLO 40 MG/ 5MG | TABLETA RECUBIERTA | OLMESARTAN MEDOXIMIL | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-olmesartan-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Olmesartan los datos contienen 20 registro(s): 19 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 17 |
| Forma farmacéutica | TABLETA | 2 |
| Titular del registro | A. MENARINI LATIN AMERICA. S.L.U. - SUCURSAL COLOMBIA | 4 |
| Titular del registro | FARMACEUTICA PARAGUAYA S.A. | 3 |
| Titular del registro | FARMACÉUTICA PARAGUAYA S.A. | 2 |
| Titular del registro | TECNOQUIMICAS S.A. | 2 |
| Titular del registro | HETERO LABS LIMITED | 2 |
| Titular del registro | HETERO LABS LIMITED UNIT V - BLOCK VB | 2 |
| Titular del registro | otros 4 valor(es) | 4 |
| Descripción ATC | OLMESARTAN MEDOXIMIL | 11 |
| Descripción ATC | OLMERSARTAN MEDOXOMIL Y DIURETICOS | 7 |
| Descripción ATC | TELMISARTAN Y AMLODIPINO | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 19 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-olmesartan-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 94 interacciones en total. Entre las principales:
  - **Mayores**: cloruro de potasio y bicarbonato de potasio (riesgo de hiperpotasemia).
  - **Moderadas**: insulinas (varias presentaciones), exenatida, hidrocortisona, eluxadolina y polietilenglicol con electrolitos.
- Para advertencias y contraindicaciones, consultar el prospecto, ya que no se dispone de esta información en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos ni publicaciones para angina de Prinzmetal. Además, existen terapias establecidas para esta condición.

<!-- review:begin co-lic-20261105-olmesartan-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, existen terapias establecidas para esta condición y el único registro local está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-olmesartan-2 -->

**Para avanzar se necesita:**
- Revisión de la literatura sobre bloqueadores del receptor AT1 y vasoespasmo coronario
- Datos del mecanismo de acción y análisis de la relación mecanística
- Prospecto de INVIMA para advertencias y contraindicaciones
- Estudios preclínicos o clínicos pilotos que evalúen olmesartán en angina vasoespástica

<!-- review:begin co-lic-20261105-olmesartan-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Estudios preclínicos o clínicos pilotos que evalúen olmesartán en angina vasoespástica / Análisis de la viabilidad comercial dado el estado cancelado del registro" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-olmesartan-3 -->

---

### Nota sobre otras indicaciones predichas

Entre las demás predicciones, con base en la evidencia disponible:
- **Migraña** (puntaje 0.9964, nivel L3): existe una revisión sistemática de 2019 sobre IECA y ARA-II, y un estudio de 2006 sobre olmesartán en pacientes hipertensos. El diseño no está confirmado y el candesartán tiene mejor evidencia. Es la candidata con mayor respaldo y podría plantearse como pregunta de investigación.
- **Hipertensión pulmonar** (0.9961, nivel L4): solo evidencia preclínica en ratas y ratones, sin datos en humanos.
- **Glaucoma de ángulo abierto** (0.9940, nivel L4): solo una revisión general, sin datos específicos de olmesartán.
- El resto (alopecia, hipotricosis, entre otras) son solo predicciones del modelo, sin base mecanística clara.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "El único registro sanitario está cancelado, por lo que no hay producto vigente con olmesartán en Colombia según los datos compilados" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y el único registro local está cancelado" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Análisis de la viabilidad comercial dado el estado cancelado del registro" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 19 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 3 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

