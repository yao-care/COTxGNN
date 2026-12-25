---
layout: default
title: Nandrolone
parent: Solo Predicción del Modelo (L5)
nav_order: 459
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Nandrolone: nueva indicación predicha, Enfermedad fibroquística de la mama (nivel de evidencia L5). Indicación original: NANDROLONA"
monitor_inn: "nandrolone"
drugbank_id: DB13169
predicted_indications: ["breast fibrocystic disease", "benign mammary dysplasia", "blunt duct adenosis of breast", "apocrine adenosis of breast", "fetal erythroblastosis", "breast abscess", "fat necrosis of breast", "lactation disease", "breast adenosis", "renal osteodystrophy"]
---

# Nandrolone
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

## Nandrolona: De Nandrolona (indicación no detallada en el registro) a Enfermedad Fibroquística de la Mama
{: .text-alpha }

## Resumen en Una Frase

Nandrolona es un esteroide anabólico androgénico.
El modelo TxGNN predice que podría ser efectivo para **enfermedad fibroquística de la mama**, pero la evidencia es muy limitada: **0 ensayos clínicos** y **1 publicación** de 1964 que no se puede verificar con estándares actuales.

<!-- review:begin co-lic-20261105-nandrolone-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Nandrolona es un esteroide anabólico androgénico que contaba con un registro sanitario en Colombia, actualmente cancelado, cuyo texto de indicación solo dice "NANDROLONA"." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-nandrolone-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | NANDROLONA (el registro no detalla la indicación; en la literatura farmacológica se usa en anemias refractarias, cáncer de mama, angioedema hereditario, retraso del crecimiento y síndrome de Turner) |
| Nueva Indicación Predicha | Enfermedad fibroquística de la mama |
| Puntaje de Predicción TxGNN | 0.9990 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción en la base de datos consultada. Según la información farmacológica compilada, la nandrolona actúa como ligando del receptor de andrógenos (AR) y es un andrógeno anabólico con actividad antiestrogénica y antigonadotrópica.

Históricamente, los andrógenos se usaron en enfermedad benigna de la mama porque podrían reducir el estímulo hormonal ovárico e hipofisario sobre el tejido mamario. Esto da un vínculo plausible, pero no verificado. La única referencia clínica es un artículo de 1964 sobre tratamiento médico de displasias mamarias.

Además, los efectos androgénicos (virilización, hepatotoxicidad, cambios lipídicos) limitarían su uso en una condición benigna. Las demás predicciones del modelo (displasia mamaria benigna, adenosis, absceso mamario, necrosis grasa, eritroblastosis fetal, enfermedad de la lactancia) tienen evidencia nula o un fundamento mecanístico débil, y varias parecen artefactos del modelo TxGNN (aprendizaje profundo). Entre las candidatas, la **osteodistrofia renal** es biológicamente la más plausible (efecto anabólico sobre hueso y músculo, eritropoyesis), aunque sin evidencia en los datos compilados y con alertas de seguridad en enfermedad renal crónica.

<!-- review:begin co-lic-20261105-nandrolone-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el producto está cancelado en el mercado y los efectos androgénicos (virilización, hepatotoxicidad, cambios lipídicos) limitarían su uso en una condición benigna." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-nandrolone-2 -->

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [14150264](https://pubmed.ncbi.nlm.nih.gov/14150264/) | 1964 | Revisión / reporte clínico histórico (probablemente no controlado) | Revista de la Asociación Médica Argentina | "Displasias mamarias: tratamiento médico". Sin resumen disponible; el diseño y los resultados no pueden verificarse |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19912744 | DECA - DURABOLIN® 50 MG | SOLUCION INYECTABLE | NANDROLONA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-nandrolone-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Nandrolone los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 1 |
| Titular del registro | ASPEN LABS S.A. DE C.V.. MEXICO | 1 |
| Descripción ATC | NANDROLONA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-nandrolone-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** enfermedad hepática, colestasis, enfermedad de la vesícula biliar, síndrome nefrótico, insuficiencia renal/uremia, diabetes mellitus y cetoacidosis diabética, hiperplasia prostática benigna, cáncer de próstata, enfermedad cardiovascular y coronaria, infarto de miocardio, hipercalcemia (incluida la hipercalcemia humoral de malignidad), nefrocalcinosis, trastornos del metabolismo del fósforo y hemoglobinopatías.
- **Interacciones farmacológicas:** la única interacción registrada es farmacológica, con el receptor de andrógenos (AR), su blanco principal. No se identificaron interacciones con otros fármacos.
- **Riesgos esperados por la clase:** virilización, hepatotoxicidad y alteraciones lipídicas. En embarazo, la exposición a andrógenos implica riesgo de virilización fetal, y en lactancia hay exposición del lactante.

No se dispone de advertencias ni contraindicaciones del prospecto de INVIMA; consultar el prospecto para información de seguridad completa.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto en TxGNN, pero la evidencia se limita a un artículo histórico de 1964 sin verificación posible (L4). El perfil de seguridad androgénico es desfavorable para una enfermedad benigna. La osteodistrofia renal podría plantearse como pregunta de investigación separada.

<!-- review:begin co-lic-20261105-nandrolone-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El producto está cancelado en Colombia y el perfil de seguridad androgénico es desfavorable para una enfermedad benigna." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-nandrolone-3 -->

**Para avanzar se necesita:**
- Descargar y analizar el prospecto de INVIMA para obtener advertencias y contraindicaciones oficiales (brecha bloqueante para el tamizaje de seguridad).
- Completar los datos del mecanismo de acción desde DrugBank.
- Búsqueda sistemática de literatura moderna (ensayos controlados, revisiones) sobre andrógenos en enfermedad benigna de la mama.
- Evaluar la relación beneficio-riesgo frente a las alternativas actuales y la viabilidad regulatoria.
- Si se explora osteodistrofia renal, revisar la evidencia en enfermedad renal crónica y la seguridad (retención de líquidos, lípidos, hepatotoxicidad).

<!-- review:begin co-lic-20261105-nandrolone-4 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar la relación beneficio-riesgo frente a las alternativas actuales y la viabilidad regulatoria, dado que el registro está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-nandrolone-4 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "que contaba con un registro sanitario en Colombia, actualmente cancelado, cuyo texto de indicación solo dice "NANDROLONA"" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "el producto está cancelado en el mercado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "El producto está cancelado en Colombia y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el registro está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

