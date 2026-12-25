---
layout: default
title: Mecasermin
parent: Solo Predicción del Modelo (L5)
nav_order: 420
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Mecasermin: nueva indicación predicha, Monosomía X (nivel de evidencia L5). Indicación original: MECASERMINA"
monitor_inn: "mecasermin"
predicted_indications: ["monosomy X", "Wolman disease with hypolipoproteinemia and acanthocytosis", "esophageal varices with bleeding", "esophageal varices without bleeding"]
---

# Mecasermin
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **4** 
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

## Mecasermina: De Deficiencia de IGF-1 a Monosomía X
{: .text-alpha }

## Resumen en Una Frase

El modelo TxGNN predice que podría ser efectivo para **monosomía X (síndrome de Turner)**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección: es solo una predicción computacional con plausibilidad mecanística indirecta.

<!-- review:begin co-lic-20261105-mecasermin-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Mecasermina (IGF-1 recombinante) se comercializó en Colombia bajo la marca Increlex®, con un registro sanitario cuyo texto de indicación solo dice "MECASERMINA". / El modelo TxGNN predice que podría ser efectivo para **monosomía X (síndrome de Turner)**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección: es solo una predicción computacional con plausibilidad mecanística indirecta." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-mecasermin-3 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | MECASERMINA (el registro no detalla la indicación; el texto solo repite el nombre del principio activo) |
| Nueva Indicación Predicha | Monosomía X |
| Puntaje de Predicción TxGNN | 0.9959 |
| Nivel de Evidencia | L5 (solo plausibilidad mecanística indirecta; no hay estudios recuperados) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Mecasermin (traducción no oficial): «El factor de crecimiento insulinoide tipo 1 (IGF-1) es un mediador hormonal clave del crecimiento estatural. En circunstancias normales, la hormona del crecimiento (GH) se une a su receptor en el hígado y en otros tejidos, y estimula la síntesis/secreción de IGF-1.» Texto original en inglés: "Insulin-like growth factor-1 (IGF-1) is a key hormonal mediator on statural growth. Under normal circumstances, growth hormone (GH) binds to its receptor in the liver, and other tissues, and stimulates the synthesis/secretion of IGF-1." ([DailyMed: Increlex (mecasermin) prescribing information, Eton Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d5b2b0e1-c523-468d-9a0b-4ae4e4a8dbce), versión del 2026-05-18; consultado el 2026-11-19). Según la información conocida, mecasermina es IGF-1 recombinante: actúa sobre el eje hormona de crecimiento (GH)–IGF-1 y corrige la deficiencia de IGF-1. Se utiliza en la deficiencia primaria grave de IGF-1, incluida la insensibilidad a la GH.

La monosomía X (síndrome de Turner) se caracteriza por talla baja y falla de crecimiento. Por eso existe una relación biológica plausible con una terapia que actúa sobre el eje del crecimiento. Sin embargo, el vínculo es **indirecto**: los pacientes con síndrome de Turner normalmente se tratan con hormona de crecimiento y, en general, no son insensibles a la GH de forma clásica.

El puntaje TxGNN muy alto es solo una predicción computacional. No se recuperaron ensayos ni literatura, por lo que la calificación L4 refleja plausibilidad mecanística y no estudios reales.

### Otras predicciones del modelo (para contexto)

| Enfermedad Predicha | Puntaje TxGNN | Nivel | Valoración |
|------|------|------|------|
| Enfermedad de Wolman con hipolipoproteinemia y acantocitosis | 0.9909 | L5 | Sin vínculo mecanístico claro; especulativo |
| Várices esofágicas con sangrado | 0.9903 | L5 | Sin vínculo mecanístico directo; la deficiencia de IGF-1 en hepatopatía es un marcador, no una justificación terapéutica |
| Várices esofágicas sin sangrado | 0.9903 | L5 | Puntaje idéntico al anterior; proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20154631 | INCRELEX® 10 MG/ML SOLUCIÓN INYECTABLE | SOLUCION INYECTABLE | MECASERMINA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-mecasermin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Mecasermin los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | IPSEN PHARMA S.A.S. | 1 |
| Descripción ATC | MECASERMINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-mecasermin-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 24 interacciones de nivel moderado (fuente: DDInter). Las principales corresponden a fármacos hipoglucemiantes, con riesgo de hipoglucemia aditiva:
  - **Sulfonilureas y secretagogos**: clorpropamida, acetohexamida, glimepirida, glipizida, glibenclamida (gliburida) y nateglinida.
  - **Insulinas**: insulina humana (regular, isófana, zinc, zinc extendida, inhalada de acción rápida), aspart (incluida aspart protamina), degludec, detemir, glargina, glulisina y lispro (incluida lispro protamina).

  La lista incluye varias de estas entradas; el total reportado es de 24, aunque el detalle disponible muestra 20.
- Como consideración general del grupo, la hipoglucemia y el efecto del IGF-1 sobre el crecimiento tisular requerirían evaluación específica en cada población candidata (por ejemplo, pacientes cirróticos).

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para monosomía X tiene un puntaje TxGNN alto, pero no cuenta con ensayos clínicos ni literatura recuperada, y el vínculo mecanístico es indirecto, ya que el síndrome de Turner se maneja habitualmente con hormona de crecimiento. Además, faltan los datos de seguridad del prospecto.

<!-- review:begin co-lic-20261105-mecasermin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario colombiano está cancelado, y faltan los datos de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-mecasermin-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto del INVIMA (advertencias y contraindicaciones), actualmente un vacío de información bloqueante para el tamizaje de seguridad.
- Completar los datos del mecanismo de acción desde DrugBank.
- Realizar una búsqueda sistemática de literatura y ensayos sobre IGF-1 en síndrome de Turner.
- Evaluar con prioridad el candidato de insensibilidad a la GH (STAT5B), que es el más coherente mecanísticamente.
- Confirmar la situación regulatoria y la disponibilidad actual del producto en Colombia.

<!-- review:begin co-lic-20261105-mecasermin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Confirmar la situación regulatoria y la disponibilidad actual del producto en Colombia, dado que el registro está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-mecasermin-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "el único registro sanitario colombiano está cancelado, y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el registro está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Mecasermina (IGF-1 recombinante) se comercializó en Colombia bajo la marca Increlex®, con un registro sanitario cuyo texto de indicación sol" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Increlex (mecasermin) prescribing information, Eton Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d5b2b0e1-c523-468d-9a0b-4ae4e4a8dbce) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

