---
layout: default
title: Acetazolamide
parent: Solo Predicción del Modelo (L5)
nav_order: 23
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Acetazolamide: nueva indicación predicha, Hipertermia maligna inducida por ejercicio (nivel de evidencia L5). Indicación original: Acetazolamida"
monitor_inn: "Acetazolamide"
predicted_indications: ["exercise-induced malignant hyperthermia", "hypertrophic cardiomyopathy", "congenital myopathy with excess of thin filaments", "hypertrophic cardiomyopathy due to intensive athletic training", "distal myopathy, Tateyama type", "cirrhotic cardiomyopathy", "cardiomyopathy", "intestinal obstruction", "glycogen storage disease due to acid maltase deficiency, late-onset", "myopathic intestinal pseudoobstruction"]
---

# Acetazolamide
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

## Acetazolamida: De Acetazolamida (indicación registrada sin detalle) a Hipertermia Maligna Inducida por Ejercicio
{: .text-alpha }

## Resumen en Una Frase

Acetazolamida es un inhibidor de la anhidrasa carbónica, utilizado clásicamente en glaucoma, epilepsia y edema; en Colombia su registro sanitario solo indica "ACETAZOLAMIDA" como indicación.
El modelo TxGNN predice que podría ser efectivo para **hipertermia maligna inducida por ejercicio**, pero **no existen ensayos clínicos ni publicaciones** que respalden esta dirección.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Acetazolamida (el registro no detalla la indicación) |
| Nueva Indicación Predicha | Hipertermia maligna inducida por ejercicio |
| Puntaje de Predicción TxGNN | 0.9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Acetazolamide (traducción no oficial): «La acetazolamida es un potente inhibidor de la anhidrasa carbónica, eficaz en el control de la secreción de líquidos (p. ej., algunos tipos de glaucoma), en el tratamiento de ciertos trastornos convulsivos (p. ej., epilepsia) y en la promoción de la diuresis en casos de retención anormal de líquidos (p. ej., edema cardíaco). La acetazolamida no es un diurético mercurial.» Texto original en inglés: "Acetazolamide is a potent carbonic anhydrase inhibitor, effective in the control of fluid secretion (e.g., some types of glaucoma), in the treatment of certain convulsive disorders (e.g., epilepsy), and in the promotion of diuresis in instances of abnormal fluid retention (e.g., cardiac edema). Acetazolamide is not a mercurial diuretic." ([DailyMed: acetazolamide prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8e48a25-5f6c-4b5a-a5f2-ee87aabea33b), versión del 2026-11-10; consultado el 2026-11-19). Según la información conocida, acetazolamida inhibe varias isoenzimas de la anhidrasa carbónica (CA1, CA4, CA7, CA12, CA14 en humanos), lo que explica su uso como diurético y para reducir la presión intraocular, y su efecto antiepiléptico se atribuye a la inhibición de esta enzima en el cerebro.

La relación con la nueva indicación es solo teórica: al modificar el equilibrio ácido-base y el manejo de iones, el fármaco podría influir en la fisiología muscular. Sin embargo, no hay un vínculo mecanístico directo establecido en los datos; el puntaje alto proviene únicamente de la predicción computacional del modelo.

Otras predicciones del modelo (por ejemplo, miocardiopatía hipertrófica, miocardiopatía y obstrucción intestinal) tampoco cuentan con evidencia clínica favorable. Para obstrucción intestinal, la literatura describe más bien un riesgo (íleo adinámico inducido por acetazolamida).

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para hipertermia maligna inducida por ejercicio.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19961676 | GLAUCOMED® TABLETAS | TABLETA | ACETAZOLAMIDA | Vigente |
| 19973358 | VICLEAR® | TABLETA | ACETAZOLAMIDA | Temp. no comerc - Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-acetazolamide-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Acetazolamide los datos contienen 2 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 1 |
| Titular del registro | MEGALABS COLOMBIA S.A.S | 1 |
| Descripción ATC | ACETAZOLAMIDA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-acetazolamide-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones sugeridas por el grafo de conocimiento (no provienen del prospecto):** insuficiencia o enfermedad hepática, enfermedad renal, acidosis tubular renal, enfermedades hematológicas, enfermedad de la vesícula biliar, gota, diabetes mellitus tipo 1 y tipo 2, cetoacidosis diabética, insuficiencia respiratoria, enfermedad de Addison e insuficiencia suprarrenal (incluidas hiperplasia suprarrenal congénita y otras formas de insuficiencia adrenocortical) y piouréter.
- **Señales de seguridad en la literatura (indicaciones alternativas):** un reporte de caso de edema pulmonar no cardiogénico tras acetazolamida intravenosa y un reporte de íleo adinámico inducido por acetazolamida.
- **Interacciones:** la consulta no identificó interacciones fármaco-fármaco clínicas; solo se registraron dianas farmacológicas (anhidrasas carbónicas 1, 4, 7, 12, 13 y 14).

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura específica. Además, existen señales de seguridad y múltiples contraindicaciones potenciales.

<!-- review:begin co-lic-20261105-acetazolamide-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura específica, y el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-acetazolamide-1 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones), ya que su ausencia impide el tamizaje de seguridad.
- Completar los datos del mecanismo de acción (por ejemplo, desde DrugBank) y analizar el vínculo mecanístico con la hipertermia maligna inducida por ejercicio.
- Realizar una revisión de literatura preclínica dirigida a esta indicación.
- Aclarar la situación regulatoria: confirmar si existen otras presentaciones vigentes de acetazolamida en Colombia.
- Evaluar candidatas alternativas con mayor soporte, dado el perfil de seguridad y la falta de evidencia.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: acetazolamide prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8e48a25-5f6c-4b5a-a5f2-ee87aabea33b) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

