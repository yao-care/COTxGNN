---
layout: default
title: Pregabalin
parent: Solo Predicción del Modelo (L5)
nav_order: 532
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Pregabalin: nueva indicación predicha, Tendinitis (nivel de evidencia L5). Indicación original: Pregabalina"
monitor_inn: "Pregabalin"
predicted_indications: ["tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa", "inclusion body myositis", "migraine disorder", "migraine with brainstem aura"]
---

# Pregabalin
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

## Pregabalina: De Indicación Registrada (Pregabalina) a Tendinitis
{: .text-alpha }

## Resumen en Una Frase

Pregabalina es un ligando de la subunidad alfa2-delta de los canales de calcio dependientes de voltaje, registrada en Colombia bajo el nombre genérico "Pregabalina" (el registro no detalla una indicación específica).
El modelo TxGNN predice que podría ser efectivo para **tendinitis**, con **0 ensayos clínicos** y **6 publicaciones** de relevancia indirecta.
Cabe destacar que la indicación con mayor respaldo entre las predichas es la **migraña** (1 ensayo de Fase 3 retirado y varios ECA pediátricos), que se comenta en la conclusión.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Pregabalina (el registro sanitario no especifica una indicación clínica) |
| Nueva Indicación Predicha | Tendinitis |
| Puntaje de Predicción TxGNN | 0.9971 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 19) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Pregabalin (traducción no oficial): «La pregabalina se une con alta afinidad al sitio alfa 2 ‑delta (una subunidad auxiliar de los canales de calcio dependientes de voltaje) en los tejidos del sistema nervioso central. Aunque el mecanismo de acción de la pregabalina no se ha dilucidado por completo, los resultados obtenidos con ratones modificados genéticamente y con compuestos estructuralmente relacionados con la pregabalina (como la gabapentina) sugieren que la unión a la subunidad alfa 2 ‑delta podría estar implicada en los efectos antinociceptivos y anticonvulsivos de la pregabalina en animales.» Texto original en inglés: "Pregabalin binds with high affinity to the alpha 2 ‑delta site (an auxiliary subunit of voltage‑gated calcium channels) in central nervous system tissues. Although the mechanism of action of pregabalin has not been fully elucidated, results with genetically modified mice and with compounds structurally related to pregabalin (such as gabapentin) suggest that binding to the alpha 2 ‑delta subunit may be involved in pregabalin’s anti‑nociceptive and antiseizure effects in animals." ([DailyMed: Lyrica Cr (pregabalin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f280bbd8-2af2-444a-bd96-e409337ca6dd), versión del 2026-03-12; consultado el 2026-11-19). Según la información conocida, pregabalina se une a la subunidad alfa2-delta de los canales de calcio dependientes de voltaje, lo que reduce la liberación de neurotransmisores excitadores y atenúa la señalización del dolor neuropático y de la sensibilización central.

Este mecanismo podría aliviar el dolor asociado a la tendinopatía, pero no hay evidencia de que actúe sobre la patología tendinosa de fondo. La literatura disponible es indirecta: analgesia perioperatoria tras reparación artroscópica del manguito rotador, reportes de caso y un reporte de discapacidad asociada a fluoroquinolonas. El puntaje TxGNN, muy alto, no está respaldado por datos clínicos directos.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para tendinitis.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [32839073](https://pubmed.ncbi.nlm.nih.gov/32839073/) | 2021 | Cohorte retrospectiva (clasificada como ECA) | J Orthop Sci | Evalúa el efecto analgésico y ahorrador de opioides de pregabalina tras reparación artroscópica del manguito rotador; resultados previos conflictivos |
| [34052386](https://pubmed.ncbi.nlm.nih.gov/34052386/) | 2022 | ECA | Arthroscopy | Pregabalina perioperatoria vs. bloqueo interescalénico del plexo braquial tras reparación del manguito rotador; compara dolor posoperatorio y consumo de opioides |
| [40818536](https://pubmed.ncbi.nlm.nih.gov/40818536/) | 2025 | Editorial | Arthroscopy | Síndrome piriforme y síndrome glúteo profundo; sin relación directa con pregabalina en tendinitis |
| [37051935](https://pubmed.ncbi.nlm.nih.gov/37051935/) | 2023 | Reporte de caso | Pain Pract | Pinzamiento del nervio cutáneo femoral posterior tras maratón, por tendinitis de isquiotibiales |
| [41017607](https://pubmed.ncbi.nlm.nih.gov/41017607/) | 2025 | Revisión/Reporte de caso | Praxis | Discapacidad asociada a fluoroquinolonas (ciprofloxacino), que incluye tendinopatías |
| [39703364](https://pubmed.ncbi.nlm.nih.gov/39703364/) | 2024 | Preclínico (animal) | Adv Pharmacol Pharm Sci | Extracto de *Cissus quadrangularis* atenúa la neuropatía periférica inducida por vincristina en ratas |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19953202 | LYRICA 75 MG CAPSULAS | CAPSULA DURA | PREGABALINA | Vigente |
| 19953203 | LYRICA 300MG CAPSULAS | CAPSULA DURA | PREGABALINA | Vigente |
| 19953204 | LYRICA® 150 MG CAPSULAS | CAPSULA DURA | PREGABALINA | Vigente |
| 20015000 | MARTESIA® 25 MG | CAPSULA DURA | PREGABALINA | Vigente |
| 20020743 | PREGABALINA150 MG | CAPSULA DURA | PREGABALINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento TxGNN, no según el prospecto):** trastorno de ansiedad, trastorno neurótico, trastorno distímico, trombocitopenia, angioedema (adquirido, hereditario, no histamínico e inducido por bloqueadores del sistema renina-angiotensina-aldosterona), miopatía, enfermedad muscular y del músculo esquelético, parálisis periódica familiar, rabdomiólisis, fascitis nodular, insuficiencia renal y bloqueo auriculoventricular.
- **Interacciones farmacológicas:** se identificaron 100 interacciones. Entre las principales:
  - **Mayor:** morfina y morfina liposomal.
  - **Moderada:** pioglitazona, rosiglitazona, troglitazona, difenoxina, difenoxilato, dronabinol, nabilona, metoclopramida, opio y sibutramina.
  - **Nivel no definido:** calcitriol, vitamina A, fentermina, pantoprazol, glimepirida, sucralfato, palonosetrón y nistatina.
- La combinación con opioides y otros depresores del sistema nervioso central merece especial atención.
- En la literatura de migraña se mencionan, además, sedación, disfunción sexual y riesgos relacionados con el sueño.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Para tendinitis, la evidencia es solo indirecta (analgesia perioperatoria, reportes de caso y un estudio preclínico) y no hay ensayos clínicos. Además, no se dispone de advertencias ni contraindicaciones del prospecto.

<!-- review:begin co-lic-20261105-pregabalin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado, y no se dispone de advertencias ni contraindicaciones del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-pregabalin-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones), un vacío de datos bloqueante.
- Completar los datos del mecanismo de acción desde DrugBank.
- Diseñar estudios clínicos específicos de pregabalina en tendinopatía, con desenlaces sobre la patología y no solo sobre el dolor.
- Verificar la situación regulatoria actual de pregabalina en Colombia.
- **Línea alternativa:** la **migraña** (puntaje TxGNN 0.9947, nivel L2) cuenta con ECA pediátricos frente a propranolol y valproato, una red de metaanálisis y evidencia preclínica de inhibición de la depresión cortical propagada. Su único ensayo de Fase 3 (NCT00447369) fue retirado, por lo que se recomienda tratarla como pregunta de investigación que requiere estudios controlados en adultos antes de cualquier recomendación.
- Las demás predicciones (miositis granulomatosa idiopática, miositis fibrosa, miositis por cuerpos de inclusión y migraña con aura de tronco encefálico) carecen de respaldo clínico y deben mantenerse en Hold.

<!-- review:begin co-lic-20261105-pregabalin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Verificar la situación regulatoria actual de pregabalina en Colombia, dado que el único registro está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-pregabalin-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "el único registro sanitario en Colombia está cancelado, y" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el único registro está cancelado" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Lyrica Cr (pregabalin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f280bbd8-2af2-444a-bd96-e409337ca6dd) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

