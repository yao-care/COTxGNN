---
layout: default
title: Codeina
parent: Solo Predicción del Modelo (L5)
nav_order: 223
evidence_level: L5
indication_count: 3
drugbank_id: DB00318
monitor_inn: "Codeine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia", "allergic urticaria"]
last_modified_at: 2026-12-22
description: "Codeina: nueva indicación predicha, Enfermedad de la cavidad nasal (nasal cavity disease) (nivel de evidencia L5). Indicación original: CODEINA Y PARACETAMOL"
---

# Codeina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Codeina: Enfermedad de la cavidad nasal (nasal cavity disease)
{: .text-alpha }

## Resumen en Una Frase

La codeína es un analgésico opioide que se comercializa en Colombia casi siempre combinado con paracetamol.
El modelo TxGNN predice que podría ser efectiva para **enfermedad de la cavidad nasal (nasal cavity disease)**, pero la única publicación disponible es un reporte de caso en el que material con codeína actuó como causa de un rinolito, no como tratamiento.
No hay **ningún ensayo clínico** y solo **1 publicación** relacionada, por lo que la predicción carece de respaldo real.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CODEINA Y PARACETAMOL; CODEINA COMBINACIONES EXCL. SICOLEPTICOS; PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS |
| Nueva Indicación Predicha | Enfermedad de la cavidad nasal (nasal cavity disease) |
| Puntaje de Predicción TxGNN | 0.9993 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 14) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Codeina (traducción no oficial): «El sulfato de codeína es un agonista opioide relativamente selectivo del receptor opioide mu, pero con una afinidad mucho más débil que la morfina. Se ha especulado que las propiedades analgésicas de la codeína provienen de su conversión en morfina, aunque el mecanismo exacto de la acción analgésica sigue sin conocerse.» Texto original en inglés: "Codeine sulfate is an opioid agonist relatively selective for the mu-opioid receptor, but with a much weaker affinity than morphine. The analgesic properties of codeine have been speculated to come from its conversion to morphine, although the exact mechanism of analgesic action remains unknown." ([DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293), versión del 2026-01-16; consultado el 2026-12-21). Según la información conocida, la codeína es un agonista del receptor opioide mu con actividad analgésica y antitusiva, y se usa principalmente para el dolor leve a moderado.

Para la enfermedad de la cavidad nasal no se identifica un vínculo mecanístico terapéutico plausible. La única publicación recuperada describe un rinolito formado alrededor de un cuerpo extraño, una mezcla endurecida de codeína y opio envuelta en nailon (un "opioma"). Esto muestra una asociación de naturaleza no terapéutica entre la codeína y la patología nasal.

El puntaje alto (0,9993) no se sustenta en ninguna evidencia de eficacia y probablemente refleja asociaciones no terapéuticas. Por ello, esta predicción debe tomarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [17315836](https://pubmed.ncbi.nlm.nih.gov/17315836/) | 2007 | Reporte de caso | Ear, Nose & Throat Journal | Hombre de 21 años con obstrucción nasal y rinorrea fétida; el rinolito se formó alrededor de un cuerpo extraño compuesto por codeína y opio endurecidos ("opioma"). Describe una causa, no un tratamiento. |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19931776 | APRIX-F® TABLETAS | TABLETA | CODEINA Y PARACETAMOL | Vigente |
| 20028484 | ACETAMINOFEN/CODEINA 325 MG/30 MG | TABLETA | CODEINA COMBINACIONES EXCL. SICOLEPTICOS | Vigente |
| 20031822 | ACETAMINOFEN + CODEINA 325 MG/8MG | TABLETA | PARACETAMOL COMBINACIONES EXCLUYENDO SICOLEPTICOS | Vigente |
| 20038519 | ACETAMINOFEN 325 MG + CODEINA FOSFATO 30 MG TABLETAS | TABLETA | CODEINA Y PARACETAMOL | Vigente |
| 20046741 | NODOL® FORTE TABLETAS | TABLETA | CODEINA COMBINACIONES EXCL. SICOLEPTICOS | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

Los productos son combinaciones de codeína con paracetamol en tabletas, tabletas recubiertas y cápsulas blandas.

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La única publicación disponible es un reporte de caso en el que la codeína fue causa de patología nasal y no tratamiento, y no existen ensayos clínicos. Un puntaje alto del modelo no equivale a evidencia terapéutica.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y de advertencias y contraindicaciones del prospecto.
- Evidencia clínica o preclínica que estudie directamente un efecto terapéutico de la codeína en enfermedades de la cavidad nasal.
- Revisión de si la asociación predicha es un artefacto de relaciones no terapéuticas.

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

