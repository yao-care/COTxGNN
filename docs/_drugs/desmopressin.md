---
layout: default
title: Desmopressin
parent: Solo Predicción del Modelo (L5)
nav_order: 204
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Desmopressin: nueva indicación predicha, Deficiencia congénita de protrombina (nivel de evidencia L5). Indicación original: Desmopresina"
monitor_inn: "desmopressin"
predicted_indications: ["congenital prothrombin deficiency", "inherited thrombophilia", "Glanzmann thrombasthenia", "primary release disorder of platelets", "Scott syndrome", "flood factor deficiency"]
---

# Desmopressin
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

## Desmopresina: De Desmopresina (registro sin indicación detallada) a Deficiencia Congénita de Protrombina
{: .text-alpha }

## Resumen en Una Frase

La desmopresina es un análogo sintético de la vasopresina. En Colombia sus registros sanitarios solo indican el nombre del principio activo, sin detallar la indicación aprobada.
El modelo TxGNN predice que podría ser efectiva para **deficiencia congénita de protrombina**, pero esta predicción cuenta con **0 ensayos clínicos** y solo **1 publicación** (una revisión general de 1993) que no demuestra un efecto de la desmopresina sobre esta enfermedad.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Desmopresina (el registro no detalla la indicación) |
| Nueva Indicación Predicha | Deficiencia congénita de protrombina |
| Puntaje de Predicción TxGNN | 0.9970 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Desmopressin (traducción no oficial): «El acetato de desmopresina aumenta los niveles plasmáticos de actividad del factor VIII en pacientes con hemofilia y enfermedad de von Willebrand tipo I. Los efectos antidiuréticos del acetato de desmopresina están mediados por la estimulación de los receptores de vasopresina 2 (V2), lo que aumenta la reabsorción de agua en el riñón y, por lo tanto, reduce la producción de orina. El acetato de desmopresina es una hormona de reemplazo de la hormona antidiurética en el tratamiento de la diabetes insípida central.» Texto original en inglés: "Desmopressin acetate increases plasma levels of factor VIII activity in patients with hemophilia and von Willebrand's disease Type I. The antidiuretic effects of desmopressin acetate are mediated by stimulation of vasopressin 2 (V2) receptors, thereby increasing water re-absorption in the kidney, and hence reducing urine production. Desmopressin acetate is a replacement hormone for antidiuretic hormone in the treatment of central diabetes insipidus." ([DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244), versión del 2022-09-28; consultado el 2026-11-19). Según el conocimiento farmacológico general, la desmopresina actúa sobre el receptor V2 y libera el factor VIII y el factor de von Willebrand (VWF) desde los depósitos del endotelio. Por eso se usa como agente hemostático en trastornos hemorrágicos.

La protrombina (factor II) no se libera por esta vía, de modo que **no existe un fundamento mecanístico claro** para usar desmopresina en su deficiencia congénita. El puntaje del modelo es muy alto (0.9970), pero proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

La única publicación vinculada es una revisión general sobre trastornos hemorrágicos congénitos, que no muestra efecto de la desmopresina en la deficiencia de protrombina. La predicción debe tratarse como una hipótesis sin respaldo.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [7684674](https://pubmed.ncbi.nlm.nih.gov/7684674/) | 1993 | Revisión | Drugs | Revisión general de opciones terapéuticas racionales en trastornos hemorrágicos congénitos (hemofilia A, enfermedad de von Willebrand, entre otros). No demuestra efecto de la desmopresina en la deficiencia de protrombina. |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20057862 | HEMOSPEP | SOLUCION INYECTABLE | DESMOPRESINA | Vigente |
| 20080728 | DICPRESINA® SPRAY NASAL | SOLUCIONNASAL | DESMOPRESINA | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-desmopressin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Desmopressin los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Forma farmacéutica | SOLUCIONNASAL | 1 |
| Titular del registro | ZONEPHARMA S.A.S. | 1 |
| Titular del registro | SOLMEDICAL S.A.S | 1 |
| Descripción ATC | DESMOPRESINA | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-desmopressin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (relaciones fármaco-enfermedad de TxGNN/PrimeKG, no texto de prospecto): trastorno hipertensivo, hipertensión, rinitis alérgica, rinitis vasomotora, enfermedad arterial coronaria, deterioro de la función renal, faringitis, resfriado común, fibrosis quística, infecciones del tracto respiratorio, enfermedad de von Willebrand, diabetes insípida dipsogénica, polidipsia e intoxicación hídrica.
- **Interacciones farmacológicas**: se identificaron 172 interacciones en total. Entre las listadas:
  - **Mayores**: hidrocortisona, triamcinolona, dexametasona, beclometasona dipropionato, betametasona, budesonida, prednisolona y prednisona.
  - **Moderadas**: epinefrina, loperamida, morfina (incluida la liposomal), opio y clorpropamida.
  - **Menores**: ácido acetilsalicílico.
  - **Nivel desconocido**: lactulosa, simvastatina, pantoprazol, metformina y omeprazol.
- Para advertencias y contraindicaciones de etiqueta, consultar el prospecto.
- La hiponatremia es un riesgo conocido de la desmopresina. Además, su efecto de aumento de VWF/FVIII podría incrementar el riesgo trombótico.

<!-- review:begin co-lic-20261105-desmopressin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros están cancelados y no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-desmopressin-1 -->

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción solo cuenta con el puntaje del modelo, sin ensayos clínicos ni estudios que muestren un efecto de la desmopresina en la deficiencia de protrombina, y sin un mecanismo plausible.

<!-- review:begin co-lic-20261105-desmopressin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción solo cuenta con el puntaje del modelo, sin ensayos clínicos ni estudios que muestren un efecto de la desmopresina en la deficiencia de protrombina, y sin un mecanismo plausible. Además, los dos registros sanitarios en Colombia están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-desmopressin-2 -->

**Para avanzar se necesita:**
- Evidencia mecanística o clínica específica que vincule la desmopresina con la deficiencia de protrombina. Sin ella, no se recomienda continuar con esta indicación.
- Datos de mecanismo de acción y de seguridad del prospecto (advertencias y contraindicaciones).
- Aclarar la situación regulatoria.
- Considerar otras indicaciones predichas con mejor respaldo. La más prometedora es el **trastorno primario de liberación plaquetaria** (nivel L3, "Proceed with Guardrails"): tiene un mecanismo plausible y revisiones y estudios pediátricos que respaldan el uso de la desmopresina. Requeriría una infusión de prueba para confirmar la respuesta, monitoreo de sodio por riesgo de hiponatremia y restricción de líquidos.
- Otras indicaciones predichas, como trombofilia hereditaria, enfermedad de von Willebrand pseudo-tipo plaquetario y síndrome de Scott, son mecanísticamente débiles o potencialmente perjudiciales.

<!-- review:begin co-lic-20261105-desmopressin-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria, ya que no hay registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-desmopressin-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Ambos registros están cancelados y no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, los dos registros sanitarios en Colombia están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "ya que no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

