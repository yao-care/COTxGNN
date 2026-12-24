---
layout: default
title: Acetazolamida
parent: Solo Predicción del Modelo (L5)
nav_order: 23
evidence_level: L5
indication_count: 10
drugbank_id: DB00819
monitor_inn: "Acetazolamide"
predicted_indications: ["exercise-induced malignant hyperthermia", "hypertrophic cardiomyopathy", "congenital myopathy with excess of thin filaments", "hypertrophic cardiomyopathy due to intensive athletic training", "distal myopathy, Tateyama type", "cirrhotic cardiomyopathy", "cardiomyopathy", "intestinal obstruction", "glycogen storage disease due to acid maltase deficiency, late-onset", "myopathic intestinal pseudoobstruction"]
last_modified_at: 2026-12-22
description: "Acetazolamida: nueva indicación predicha, Hipertermia maligna inducida por el ejercicio (exercise-induced malignant hyperthermia) (nivel de evidencia L5)."
---

# Acetazolamida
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

## Acetazolamida: Hipertermia maligna inducida por el ejercicio (exercise-induced malignant hyperthermia)
{: .text-alpha }

## Resumen en Una Frase

Acetazolamida es un inhibidor de la anhidrasa carbónica con un registro sanitario local en Colombia.
El modelo TxGNN predice que podría ser efectivo para **hipertermia maligna inducida por el ejercicio (exercise-induced malignant hyperthermia)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Hipertermia maligna inducida por el ejercicio (exercise-induced malignant hyperthermia) |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Acetazolamida (traducción no oficial): «La acetazolamida es un potente inhibidor de la anhidrasa carbónica, eficaz en el control de la secreción de líquidos (p. ej., algunos tipos de glaucoma), en el tratamiento de ciertos trastornos convulsivos (p. ej., epilepsia) y en la promoción de la diuresis en casos de retención anormal de líquidos (p. ej., edema cardíaco). La acetazolamida no es un diurético mercurial.» Texto original en inglés: "Acetazolamide is a potent carbonic anhydrase inhibitor, effective in the control of fluid secretion (e.g., some types of glaucoma), in the treatment of certain convulsive disorders (e.g., epilepsy), and in the promotion of diuresis in instances of abnormal fluid retention (e.g., cardiac edema). Acetazolamide is not a mercurial diuretic." ([DailyMed: acetazolamide prescribing information, Aarkish Pharmaceuticals NJ Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ddfd44dc-3136-4dda-8ed0-eb2991c2a0b6), versión del 2026-12-11; consultado el 2026-12-21). Por conocimiento general, acetazolamida inhibe la anhidrasa carbónica, lo que modifica el equilibrio ácido-base y el manejo de iones en el músculo esquelético.

Una vía plausible, pero no validada, sería que esa modulación afecte el acoplamiento excitación-contracción. Sin embargo, el tratamiento estándar de la hipertermia maligna es el dantroleno, un antagonista del receptor de rianodina, y ningún dato respalda que la inhibición de la anhidrasa carbónica sea útil en este contexto.

El puntaje alto probablemente es un artefacto del modelo, influido por el uso de acetazolamida en la parálisis periódica y otras canalopatías musculares. Por ello la predicción debe tratarse como una hipótesis sin validar.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19961676 | GLAUCOMED® TABLETAS | TABLETA | ACETAZOLAMIDA | Vigente |
| 19973358 | VICLEAR® | TABLETA | ACETAZOLAMIDA | Temp. no comerc - Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

No se dispone de advertencias ni contraindicaciones del prospecto en los datos compilados, y no se encontraron interacciones farmacológicas registradas. Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo, sin ensayos ni literatura, y el mecanismo propuesto no tiene respaldo clínico frente al tratamiento estándar (dantroleno).

**Para avanzar se necesita:**
- Datos del mecanismo de acción (por ejemplo, desde DrugBank)
- Advertencias y contraindicaciones del prospecto de INVIMA
- Estudios preclínicos o de mecanismo que evalúen directamente esta enfermedad
- Revisión de la señal de seguridad antes de cualquier consideración clínica

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: acetazolamide prescribing information, Aarkish Pharmaceuticals NJ Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ddfd44dc-3136-4dda-8ed0-eb2991c2a0b6) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: acetazolamide prescribing information, Aarkish Pharmaceuticals NJ Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ddfd44dc-3136-4dda-8ed0-eb2991c2a0b6) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

