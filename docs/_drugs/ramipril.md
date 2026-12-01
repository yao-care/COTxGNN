---
layout: default
title: Ramipril
parent: Solo Predicción del Modelo (L5)
nav_order: 546
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "RAMIPRIL"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "Braddock syndrome", "brain stem infarction", "Prinzmetal angina", "intracerebral hemorrhage", "ABri amyloidosis", "cerebral artery occlusion"]
description: "Ramipril: nueva indicación predicha, Pulmonary hypertension with unclear multifactorial mechanism (nivel de evidencia L5). Indicación original: RAMIPRIL"
---

# Ramipril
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

## Ramipril: Pulmonary hypertension with unclear multifactorial mechanism
{: .text-alpha }

## Resumen en Una Frase

Ramipril es un inhibidor de la enzima convertidora de angiotensina (IECA) que cuenta con un registro sanitario en Colombia; en ese registro la indicación aprobada figura solo como "RAMIPRIL", sin una enfermedad específica.
El modelo TxGNN predice que podría ser efectivo para **hipertensión pulmonar de mecanismo multifactorial no aclarado**.
Para esta predicción no hay ensayos clínicos ni publicaciones; la evidencia disponible se limita a **1 estudio preclínico en ratas** que se refiere a una forma cercana (hipertensión pulmonar por hipoxia).

<!-- review:begin co-lic-20261105-ramipril-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ramipril es un inhibidor de la enzima convertidora de angiotensina (IECA) que cuenta con un registro sanitario en Colombia, actualmente cancelado; en ese registro la indicación aprobada figura solo como "RAMIPRIL", sin una enfermedad específica." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ramipril-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | RAMIPRIL |
| Nueva Indicación Predicha | Pulmonary hypertension with unclear multifactorial mechanism |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Ramipril (traducción no oficial): «El ramipril y el ramiprilato inhiben la ECA en seres humanos y en animales. La enzima convertidora de angiotensina es una peptidil dipeptidasa que cataliza la conversión de la angiotensina I en la sustancia vasoconstrictora angiotensina II. La angiotensina II también estimula la secreción de aldosterona por la corteza suprarrenal.» Texto original en inglés: "Ramipril and ramiprilat inhibit ACE in human subjects and animals. Angiotensin converting enzyme is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II. Angiotensin II also stimulates aldosterone secretion by the adrenal cortex." ([DailyMed: ramipril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=245d3580-77c6-4c0f-b324-c8514b792c59), versión del 2026-11-11; consultado el 2026-11-19). Según la información conocida, ramipril pertenece a la clase de los IECA, que reducen la formación de angiotensina II, un potente vasoconstrictor. Su uso en hipertensión y protección cardiovascular está ampliamente establecido, aunque el registro colombiano no detalla la indicación aprobada.

El vínculo mecanístico planteado es que el bloqueo del sistema renina-angiotensina-aldosterona (SRAA) podría disminuir la vasoconstricción y el remodelado vascular impulsados por angiotensina II, también a nivel pulmonar. Esto es una hipótesis plausible, pero **los IECA no son una terapia establecida para la hipertensión arterial pulmonar**.

La predicción de TxGNN tiene un puntaje alto, pero no está respaldada por ensayos clínicos ni por literatura directa en esta indicación. Por ello debe considerarse una hipótesis para investigar, no una recomendación terapéutica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para esta indicación.

---

## Evidencia de Literatura

Para la indicación principal (rango 1) no se recuperó literatura. La única evidencia indirecta proviene de una indicación cercana (rango 2, hipertensión pulmonar por enfermedad pulmonar o hipoxia):

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [9200213](https://pubmed.ncbi.nlm.nih.gov/9200213/) | 1996 | Preclínico (animal) | Physiological Research | En ratas expuestas 3 semanas a hipoxia crónica, ramipril (10 mg/kg/día) redujo la presión de perfusión basal y atenuó los efectos de la hipoxia sobre los vasos pulmonares. |

Los demás artículos recuperados para la indicación cercana tratan sobre contextos miocárdicos, renales u otros no relacionados, y no constituyen evidencia directa.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20160917 | IPCA RAMCOR 5 | CAPSULA DURA | RAMIPRIL | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

Fabricante: IPCA Laboratories Limited.

<!-- review:begin co-lic-20261105-ramipril-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Fabricante: IPCA Laboratories Limited. No hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ramipril-2 -->

---

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** el grafo de conocimiento TxGNN (PrimeKG) asocia ramipril con las siguientes condiciones:
  - Enfermedad renal y obstrucción de la arteria renal
  - Enfermedad hepática y de la vesícula biliar
  - Lupus eritematoso sistémico (incluido el pediátrico)
  - Neutropenia y agranulocitosis
  - Angioedema hereditario (incluido el asociado a deficiencia de C1 inhibidor)
  - Trastornos hipotensivos
  - Enfermedades del tejido conectivo, esclerodermia (localizada y sistémica) y esclerosis sistémica
  - Enfermedades óseas y del cartílago
- **Interacciones Farmacológicas:** se identificaron 100 interacciones. Las de nivel **mayor** que aparecen entre las principales son:
  - Citrato de potasio
  - Bicarbonato de potasio

  Ambas implican riesgo de hiperpotasemia. Entre las de nivel **moderado** figuran corticoides (hidrocortisona, dexametasona, betametasona, triamcinolona, budesonida), antidiabéticos (metformina, glimepirida, clorpropamida, alogliptina, canagliflozina, dapagliflozina, empagliflozina), ácido acetilsalicílico, morfina, bupropión, dronabinol, ácido picosulfúrico y polietilenglicol con electrolitos.
- **Consideración específica por indicación:** en la hipertensión renovascular, los IECA conllevan riesgo de lesión renal aguda en caso de estenosis bilateral de la arteria renal.

Consultar el prospecto para información de seguridad adicional, ya que no se dispone de advertencias del prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto en TxGNN, pero no cuenta con ensayos clínicos ni literatura directa en humanos, y el único dato de apoyo es un estudio en ratas sobre hipertensión pulmonar hipóxica.

<!-- review:begin co-lic-20261105-ramipril-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción tiene un puntaje alto en TxGNN, pero no cuenta con ensayos clínicos ni literatura directa en humanos, y el único dato de apoyo es un estudio en ratas sobre hipertensión pulmonar hipóxica. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ramipril-3 -->

**Para avanzar se necesita:**
- Obtener el mecanismo de acción detallado desde DrugBank.
- Obtener del INVIMA el prospecto con advertencias y contraindicaciones, y aclarar la indicación aprobada del registro.
- Realizar una revisión sistemática de la literatura sobre IECA en hipertensión pulmonar en humanos.
- Evaluar estudios preclínicos adicionales y, solo si son favorables, considerar un ensayo exploratorio de fase 2.
- Aclarar la situación comercial de ramipril en Colombia.
- Definir un plan de seguridad que contemple función renal, potasio y presión arterial.

<!-- review:begin co-lic-20261105-ramipril-4 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación comercial de ramipril en Colombia, dado que el registro está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-ramipril-4 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "actualmente cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "No hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el registro está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: ramipril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=245d3580-77c6-4c0f-b324-c8514b792c59) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

