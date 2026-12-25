---
layout: default
title: Brigatinib
parent: Solo Predicción del Modelo (L5)
nav_order: 114
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Brigatinib: nueva indicación predicha, Fibromatosis gingival (nivel de evidencia L5). Indicación original: Brigatinib"
monitor_inn: "BRIGATINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "pulmonary sulcus neoplasm", "lung germ cell tumor", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Brigatinib
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Brigatinib: De la indicación registrada (sin texto descriptivo) a Fibromatosis gingival
{: .text-alpha }

## Resumen en Una Frase

Brigatinib es un inhibidor de la quinasa del linfoma anaplásico (ALK), conocido por su uso en cáncer de pulmón no microcítico (CPNM) ALK positivo; en Colombia, sus registros sanitarios solo consignan el nombre del principio activo como indicación.
El modelo TxGNN predice que podría ser efectivo para **fibromatosis gingival**, pero esta predicción no cuenta con **ningún ensayo clínico ni publicación** que la respalde.
Se trata de una predicción del modelo TxGNN (aprendizaje profundo), sin evidencia real; la puntuación puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Brigatinib (el registro sanitario solo consigna el nombre del principio activo, sin texto de indicación) |
| Nueva Indicación Predicha | Fibromatosis gingival |
| Puntaje de Predicción TxGNN | 0.9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Brigatinib (traducción no oficial): «El brigatinib es un inhibidor de la tirosina cinasa (ITC) con actividad in vitro, a concentraciones clínicamente alcanzables, contra múltiples cinasas, incluidas ALK, ROS1, el receptor del factor de crecimiento insulínico tipo 1 (IGF-1R) y FLT-3, así como contra deleciones y mutaciones puntuales de EGFR. El brigatinib inhibió la autofosforilación de ALK y la fosforilación mediada por ALK de las proteínas de señalización posteriores STAT3, AKT, ERK1/2 y S6 en ensayos in vitro e in vivo.» Texto original en inglés: "Brigatinib is a tyrosine kinase inhibitor (TKI) with in vitro activity at clinically achievable concentrations against multiple kinases including ALK, ROS1, insulin-like growth factor-1 receptor (IGF-1R), and FLT-3 as well as EGFR deletion and point mutations. Brigatinib inhibited autophosphorylation of ALK and ALK-mediated phosphorylation of the downstream signaling proteins STAT3, AKT, ERK1/2, and S6 in in vitro and in vivo assays." ([DailyMed: Alunbrig (brigatinib) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0fe9ff20-d402-41f3-bc1e-7002ea7007db), versión del 2026-01-12; consultado el 2026-11-19). Según la literatura conocida, brigatinib es un inhibidor de tirosina quinasas de nueva generación, con actividad principal frente a ALK y, según el análisis del modelo, también frente a EGFR y FAK. Su eficacia en CPNM ALK positivo está respaldada por el ensayo de fase 3 ALTA-1L.

Sin embargo, el análisis de los datos compilados **no identificó un vínculo mecanístico plausible** entre la inhibición de estas quinasas y la fibromatosis gingival, una condición de crecimiento excesivo del tejido gingival, generalmente benigno. La alta puntuación proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no una relación biológica demostrada.

Además, el perfil de toxicidad de un inhibidor de quinasas difícilmente se justificaría para una lesión benigna como esta, salvo que existiera evidencia clínica sólida, que hoy no existe.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20193910 | ALUNBRIG® 30MG | TABLETA RECUBIERTA | BRIGATINIB | Vigente |
| 20193913 | ALUNBRIG® 90MG | TABLETA RECUBIERTA | BRIGATINIB | Vigente |
| 20193918 | ALUNBRIG® 180MG | TABLETA RECUBIERTA | BRIGATINIB | Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Todos los registros pertenecen a Takeda Colombia S.A.S.

<!-- review:begin co-lic-20261105-brigatinib-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Ambos registros pertenecen a Takeda Colombia S.A.S. y se encuentran cancelados; actualmente no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Además, «Ambos registros» se cambió por «Todos los registros»: los registros actuales de ALUNBRIG® pertenecen a Takeda Colombia S.A.S. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-brigatinib-1 -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (inhibidor de tirosina quinasas, ALK) |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto; como práctica general, hemograma, función hepática y renal |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

<!-- review:begin co-lf-20261225-brigatinib-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Brigatinib los datos contienen 3 registro(s): 3 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 3 |
| Titular del registro | TAKEDA COLOMBIA S.A.S | 3 |
| Descripción ATC | BRIGATINIB | 3 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 3 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-brigatinib-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 posibles interacciones. Entre las principales:
  - **Mayores**: aprepitant, dexametasona, claritromicina.
  - **Moderadas**: antiácidos y supresores de ácido (famotidina, ranitidina, rabeprazol, cimetidina), antidiabéticos (metformina, pioglitazona, alogliptina, acarbosa, canagliflozina, dapagliflozina, clorpropamida, acetohexamida, albiglutida), loperamida, morfina, cisaprida y clotrimazol.

Para advertencias y contraindicaciones, consultar el prospecto. Un reporte de caso en la literatura compilada describe un síndrome de lisis tumoral fatal asociado a brigatinib en un paciente con adenocarcinoma de pulmón.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para fibromatosis gingival es solo una puntuación del modelo (nivel L5), sin ensayos, sin publicaciones y sin un vínculo mecanístico identificable.

<!-- review:begin co-lic-20261105-brigatinib-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción para fibromatosis gingival es solo una puntuación del modelo (nivel L5), sin ensayos, sin publicaciones y sin un vínculo mecanístico identificable. Además, los registros sanitarios en Colombia están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-brigatinib-2 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) desde DrugBank.
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones), pendiente y bloqueante para el cribado de seguridad.
- Revisión de literatura biológica que conecte las vías ALK/EGFR/FAK con la fibromatosis gingival.
- Confirmar la situación regulatoria y la disponibilidad real del producto en Colombia.

**Observación sobre otras predicciones del modelo:** de las predicciones adicionales, la asociada al síndrome de leucomelanodermia-infantilismo-discapacidad intelectual-hipodoncia-hipotricosis presenta literatura que en realidad corresponde a la **schwannomatosis relacionada con NF2**. Allí hay un reporte clínico (NEJM 2024) y un estudio preclínico que muestran reducción tumoral con brigatinib, probablemente mediante inhibición de FAK. Es una señal de reposicionamiento creíble, pero debe reasignarse a la schwannomatosis relacionada con NF2 para una evaluación formal, y no atribuirse al síndrome listado.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "y se encuentran cancelados; actualmente no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, los registros sanitarios en Colombia están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Alunbrig (brigatinib) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0fe9ff20-d402-41f3-bc1e-7002ea7007db) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 3 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

