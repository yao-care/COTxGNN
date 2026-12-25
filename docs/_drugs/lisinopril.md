---
layout: default
title: Lisinopril
parent: Solo Predicción del Modelo (L5)
nav_order: 405
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "lisinopril"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome", "chronic pulmonary heart disease", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome"]
description: "Lisinopril: nueva indicación predicha, Pulmonary hypertension owing to lung disease and/or hypoxia (nivel de evidencia L5). Indicación original: LISINOPRIL"
---

# Lisinopril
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

## Lisinopril: Pulmonary hypertension owing to lung disease and/or hypoxia
{: .text-alpha }

## Resumen en Una Frase

Lisinopril es un inhibidor de la enzima convertidora de angiotensina (IECA) registrado en Colombia, aunque el texto de indicación del registro solo repite el nombre del principio activo y no detalla el uso aprobado.
El modelo TxGNN predice que podría ser efectivo para **infarto de miocardio posterolateral**, pero actualmente **no hay ensayos clínicos ni publicaciones** específicas que respalden esta predicción.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | LISINOPRIL |
| Nueva Indicación Predicha | Pulmonary hypertension owing to lung disease and/or hypoxia |
| Puntaje de Predicción TxGNN | 0.9989 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Lisinopril (traducción no oficial): «El lisinopril inhibe la enzima convertidora de angiotensina (ECA) en seres humanos y en animales. La ECA es una peptidil dipeptidasa que cataliza la conversión de la angiotensina I en la sustancia vasoconstrictora angiotensina II. La angiotensina II también estimula la secreción de aldosterona por la corteza suprarrenal.» Texto original en inglés: "Lisinopril inhibits angiotensin-converting enzyme (ACE) in human subjects and animals. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II. Angiotensin II also stimulates aldosterone secretion by the adrenal cortex." ([DailyMed: Qbrelis (lisinopril) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6e4e57-a489-4b36-b093-b93865d3717c), versión del 2025-12-16; consultado el 2026-11-19). Según la información conocida, lisinopril es un inhibidor de la ECA, una clase que bloquea el sistema renina-angiotensina-aldosterona (RAAS). Esta clase tiene un papel establecido en la atención posterior a un infarto de miocardio, al reducir el remodelado ventricular adverso.

La relación con la indicación original es solo de clase: el registro colombiano no especifica una indicación clínica, por lo que la similitud con la nueva indicación no pudo evaluarse formalmente. Existe un racional general para el infarto de miocardio, pero no hay ensayos ni literatura específicos del subtipo posterolateral. La evidencia general de la clase (por ejemplo, estudios como GISSI-3) no forma parte de los datos suministrados y no se acredita aquí.

**Otras predicciones del modelo (para contexto):**

| Indicación Predicha | Puntaje TxGNN | Nivel | Recomendación |
|------|------|------|------|
| Hipertensión pulmonar por enfermedad pulmonar y/o hipoxia | 0.9989 | L4 | Pregunta de investigación |
| Hipertensión pulmonar de mecanismo multifactorial poco claro | 0.9989 | L5 | Hold |
| Enfermedad renal hipertensiva maligna | 0.9989 | L5 | Hold |
| Hipertensión renovascular maligna | 0.9989 | L5 | Hold |
| Síndrome de Braddock | 0.9986 | L5 | Hold |
| Enfermedad cardíaca pulmonar crónica (cor pulmonale) | 0.9968 | L3 | Pregunta de investigación |
| Síndrome autosómico dominante de hematuria familiar con tortuosidad arteriolar retiniana y contracturas | 0.9933 | L5 | Hold |

La candidata con mayor respaldo es el **cor pulmonale crónico**, con dos reportes clínicos específicos de lisinopril (PMID 17047621 y 14524095), aunque probablemente pequeños y sin control.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para infarto de miocardio posterolateral.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para infarto de miocardio posterolateral.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19951978 | LISIPRIL® 5 | TABLETA | LISINOPRIL | Vigente |
| 37168 | LISIPRIL® TABLETAS | TABLETA | LISINOPRIL | Vigente |
| 20267305 | ALISINORM PLUS®10MG/5MG | TABLETA | LISINOPRIL Y AMLODIPINO | Vigente |
| 20267306 | ALISINORM PLUS® 20MG/5MG | TABLETA | LISINOPRIL Y AMLODIPINO | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Todos los registros corresponden a monofármacos del Laboratorio Franco Colombiano - Lafrancol S.A.S.

<!-- review:begin co-lic-20261105-lisinopril-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Ambos registros corresponden a monofármacos del Laboratorio Franco Colombiano - Lafrancol S.A.S. No hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Además, «Ambos registros» se cambió por «Todos los registros» para no fijar una cifra. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-lisinopril-1 -->

---

<!-- review:begin co-lf-20261225-lisinopril-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Lisinopril los datos contienen 4 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 4 |
| Titular del registro | LABORATORIO FRANCO COLOMBIANO - LAFRANCOL S.A.S. | 2 |
| Titular del registro | ALTADIS FARMACEUTICA S.A.S. | 2 |
| Descripción ATC | LISINOPRIL | 2 |
| Descripción ATC | LISINOPRIL Y AMLODIPINO | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-lisinopril-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones y enfermedades de riesgo (grafo de conocimiento TxGNN, no texto del prospecto)**: el grafo señala relaciones de contraindicación con, entre otras, angioedema (incluido el hereditario, el adquirido y el inducido por bloqueadores del RAAS), enfermedad renal, enfermedad hepática y encefalopatía hepática, pancreatitis, enfermedad de la vesícula biliar, diabetes mellitus y cetoacidosis diabética, lupus eritematoso sistémico, neutropenia y agranulocitosis, estenosis aórtica, trastornos hipotensivos, deficiencia de potasio, hiperparatiroidismo y enfermedades del tejido conectivo y óseas.
- **Interacciones farmacológicas**: se identificaron 308 interacciones; las más relevantes de las listadas:
  - **Mayores**: citrato de potasio y bicarbonato de potasio (riesgo de hiperpotasemia).
  - **Moderadas**: corticosteroides (hidrocortisona, dexametasona, betametasona, triamcinolona, budesonida), antidiabéticos (metformina, inhibidores de SGLT2 como dapagliflozina, empagliflozina y canagliflozina, inhibidores de DPP-4 como alogliptina y saxagliptina, clorpropamida), ácido acetilsalicílico, morfina, bupropión, dronabinol, ácido picosulfúrico y polietilenglicol con electrolitos.
- **Señal adicional de la literatura**: un reporte de caso describe hipotensión y bradicardia graves con el uso concomitante de tizanidina y lisinopril. Además, en hipertensión renovascular, los IECA pueden precipitar insuficiencia renal aguda en estenosis bilateral de la arteria renal.

No se dispone de advertencias ni contraindicaciones del prospecto de INVIMA; consultar el prospecto para esa información.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para infarto de miocardio posterolateral es solo del modelo (nivel L5), sin ensayos ni literatura específica. Además, faltan datos del prospecto y del mecanismo de acción.

<!-- review:begin co-lic-20261105-lisinopril-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el producto no tiene registros vigentes en Colombia y faltan datos del prospecto y del mecanismo de acción." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-lisinopril-2 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones), lo cual es un vacío bloqueante para el tamizaje de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Aclarar la indicación aprobada real del producto, ya que el registro solo indica el nombre del principio activo.
- Revisar la evidencia clínica general de los IECA en infarto de miocardio y evaluar si la subclasificación (posterolateral) aporta algo distinto.
- Considerar priorizar el cor pulmonale crónico, que tiene la mayor evidencia entre las candidatas (L3), verificando el diseño de los estudios disponibles.
- Verificar la situación de comercialización: el medicamento está comercializado y cuenta con 4 licencias vigentes de 4; un reposicionamiento debería evaluarse en el marco de los registros existentes.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "No hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "el producto no tiene registros vigentes en Colombia y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Qbrelis (lisinopril) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6e4e57-a489-4b36-b093-b93865d3717c) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

