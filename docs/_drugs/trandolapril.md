---
layout: default
title: Trandolapril
parent: Solo Predicción del Modelo (L5)
nav_order: 635
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "TRANDOLAPRIL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease"]
description: "Trandolapril: nueva indicación predicha, Malignant hypertensive renal disease (nivel de evidencia L5). Indicación original: TRANDOLAPRIL Y BLOQUEADORES DE CANALES DEL CALCIO"
---

# Trandolapril
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Trandolapril: Malignant hypertensive renal disease
{: .text-alpha }

## Resumen en Una Frase

Trandolapril es un inhibidor de la enzima convertidora de angiotensina (ECA), registrado en Colombia en combinación con bloqueadores de los canales del calcio (producto TARKA® SR).
El modelo TxGNN predice que podría ser efectivo para **hipertensión renovascular maligna**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden directamente esta indicación (solo predicción del modelo).

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | TRANDOLAPRIL Y BLOQUEADORES DE CANALES DEL CALCIO |
| Nueva Indicación Predicha | Malignant hypertensive renal disease |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Trandolapril (traducción no oficial): «El trandolapril se desesterifica al metabolito diácido, trandolaprilato, que es aproximadamente ocho veces más activo como inhibidor de la actividad de la ECA. La ECA es una peptidil dipeptidasa que cataliza la conversión de la angiotensina I en el vasoconstrictor angiotensina II.» Texto original en inglés: "Trandolapril is deesterified to the diacid metabolite, trandolaprilat, which is approximately eight times more active as an inhibitor of ACE activity. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor, angiotensin II." ([DailyMed: trandolapril prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8143a6cf-dadc-4ef7-a8db-d16d7150ad34), versión del 2025-10-31; consultado el 2026-11-19). Según la información conocida, trandolapril es un inhibidor de la ECA: bloquea la conversión de angiotensina I en angiotensina II, con lo que reduce la vasoconstricción y la presión arterial. Su uso en hipertensión está ampliamente establecido.

<!-- review:begin co-lic-20261105-trandolapril-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Su uso en hipertensión está ampliamente establecido, y fue comercializado en Colombia en combinación con un bloqueador de canales de calcio." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-trandolapril-3 -->

En la hipertensión renovascular, la activación del sistema renina-angiotensina es una vía central, por lo que bloquear este sistema es biológicamente plausible. Sin embargo, los inhibidores de la ECA conllevan un riesgo conocido de deterioro agudo de la función renal en la estenosis bilateral de la arteria renal, lo que exige cautela.

El puntaje alto de TxGNN (0.9992) es solo una predicción computacional. No se aportaron ensayos ni literatura que la sustenten, por lo que la plausibilidad mecanística es un argumento de clase farmacológica y no una evidencia específica de trandolapril.

### Otras indicaciones predichas (para contexto)

| Indicación predicha | Puntaje TxGNN | Nivel de evidencia | Comentario |
|------|------|------|------|
| Enfermedad renal hipertensiva maligna | 0.9992 | L5 | Racional de clase (menor presión intraglomerular); sin evidencia específica |
| Hipertensión pulmonar de mecanismo multifactorial poco claro | 0.9992 | L5 | Racional débil (remodelado vascular pulmonar); sin evidencia |
| Hipertensión pulmonar por enfermedad pulmonar y/o hipoxia | 0.9992 | L5 | Solo estudios preclínicos indirectos |
| Síndrome de Braddock | 0.9988 | L5 | Sin vínculo mecanístico claro |
| Cardiopatía pulmonar crónica | 0.9919 | L4 | Un estudio preclínico en ratas |

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para hipertensión renovascular maligna ni para ninguna de las otras indicaciones predichas.

---

## Evidencia de Literatura

Para la indicación principal (hipertensión renovascular maligna) no hay literatura disponible. La única literatura asociada corresponde a indicaciones de menor rango, y es indirecta:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [8166049](https://pubmed.ncbi.nlm.nih.gov/8166049/) | 1994 | Revisión | Am J Cardiol | Bases moleculares de la regresión de la hipertrofia cardíaca; el proceso es reversible si el tratamiento reduce la sobrecarga |
| [7511729](https://pubmed.ncbi.nlm.nih.gov/7511729/) | 1994 | Preclínico (animal) | J Cardiovasc Pharmacol | Trandolapril en ratas hipertensas espontáneas: regresión de hipertrofia ventricular y efectos sobre resistencia coronaria y rigidez diastólica |
| [9218195](https://pubmed.ncbi.nlm.nih.gov/9218195/) | 1997 | Preclínico (animal) | J Hypertens Suppl | Consideraciones preclínicas de la combinación verapamilo + trandolapril en hipertensión y enfermedades cardiovasculares/metabólicas asociadas |
| [8909991](https://pubmed.ncbi.nlm.nih.gov/8909991/) | 1996 | Preclínico (animal) | Gen Pharmacol | Trandolapril + verapamilo inhibe el vasoespasmo coronario inducido por hipoxia tras isquemia-reperfusión en perros |
| [8989645](https://pubmed.ncbi.nlm.nih.gov/8989645/) | 1996 | Preclínico (animal) | J Card Fail | Tratamiento prolongado con trandolapril sobre la vasoconstricción aumentada en ratas con insuficiencia cardíaca crónica |
| [17393952](https://pubmed.ncbi.nlm.nih.gov/17393952/) | 2007 | Reporte de caso | J Natl Med Assoc | Resolución del dolor crónico en una paciente con anemia falciforme tratada con trandolapril (relevancia indirecta) |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 230359 | TARKA® SR TABLETAS | TABLETA DE LIBERACION PROLONGADA | TRANDOLAPRIL Y BLOQUEADORES DE CANALES DEL CALCIO | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-trandolapril-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Trandolapril los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA DE LIBERACION PROLONGADA | 1 |
| Titular del registro | LABORATORIO FRANCO COLOMBIANO LAFRANCOL S.A.S. | 1 |
| Descripción ATC | TRANDOLAPRIL Y BLOQUEADORES DE CANALES DEL CALCIO | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-trandolapril-1 -->

## Consideraciones de Seguridad

- **Posibles contraindicaciones o condiciones de riesgo (según grafo de conocimiento, no según prospecto):** angioedema (incluido el hereditario y el inducido por bloqueadores del sistema renina-angiotensina), enfermedad renal, enfermedad hepática, neutropenia y agranulocitosis, estenosis aórtica, hipotensión, obstrucción de la arteria renal, miocardiopatía hipertrófica, miastenia gravis, taquicardia ventricular, bloqueo auriculoventricular e insuficiencia cardíaca.
- **Interacciones farmacológicas:** se identificaron 100 interacciones en total; entre las principales destacan las de nivel **mayor** con **citrato de potasio** y **bicarbonato de potasio** (riesgo de hiperpotasemia). Hay interacciones de nivel **moderado** con corticoides (hidrocortisona, dexametasona, betametasona, budesonida, triamcinolona), antidiabéticos (metformina, alogliptina, canagliflozina, dapagliflozina, empagliflozina, glimepirida, clorpropamida), ácido acetilsalicílico, morfina, bupropión, dronabinol, ácido picosulfúrico y polietilenglicol con electrolitos.

Nota: para las advertencias y contraindicaciones del prospecto, consultar el prospecto del producto, ya que no se dispone de ese texto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo (nivel L5) y en un racional de clase farmacológica, sin ensayos clínicos ni literatura directa. Además, existe un riesgo conocido de deterioro renal con inhibidores de la ECA en estenosis de arteria renal bilateral.

<!-- review:begin co-lic-20261105-trandolapril-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado y existe un riesgo conocido de deterioro renal con inhibidores de la ECA en estenosis de arteria renal bilateral." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-trandolapril-2 -->

**Para avanzar se necesita:**
- Revisión de literatura clínica sobre inhibidores de la ECA (y específicamente trandolapril) en hipertensión renovascular maligna
- Obtener las advertencias y contraindicaciones del prospecto de INVIMA
- Completar los datos del mecanismo de acción desde DrugBank
- Análisis de seguridad renal para pacientes con estenosis de arteria renal, y de riesgo de hiperpotasemia
- Definir la compatibilidad de vía de administración y la similitud con la indicación original

<!-- review:begin co-lic-20261031-trandolapril-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Evaluar la situación regulatoria (registro cancelado) y la disponibilidad de otros productos con trandolapril en Colombia / Análisis de seguridad renal para pacientes con estenosis de arteria renal, y de riesgo de hiperpotasemia" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-trandolapril-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Evaluar la situación regulatoria (registro cancelado) y la disponibilidad de otros productos con trandolapril en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "el único registro sanitario en Colombia está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y fue comercializado en Colombia en combinación con un bloqueador de canales de calcio" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: trandolapril prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8143a6cf-dadc-4ef7-a8db-d16d7150ad34) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

