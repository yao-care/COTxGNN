---
layout: default
title: Plerixafor
parent: Solo Predicción del Modelo (L5)
nav_order: 520
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Plerixafor: nueva indicación predicha, CMM7 (nivel de evidencia L5). Indicación original: El registro sanitario solo indica el nombre del principio activo (\"PL…"
monitor_inn: "PLERIXAFOR"
predicted_indications: ["CMM7", "pediatric leptomeningeal melanoma", "epithelioid cell uveal melanoma", "bronchitis", "vulvar melanoma (disease)", "myeloid leukemia"]
---

# Plerixafor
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

## Plerixafor: De Movilizador de Células Madre Hematopoyéticas a CMM7
{: .text-alpha }

## Resumen en Una Frase

Plerixafor es un antagonista del receptor CXCR4, utilizado como movilizador de células madre hematopoyéticas en pacientes con linfoma no Hodgkin y mieloma múltiple que requieren trasplante autólogo.
El modelo TxGNN predice que podría ser efectivo para **mieloma de células plasmáticas indolente**,
pero **no hay ensayos clínicos ni publicaciones** que respalden esta indicación específica; por ahora es solo una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | El registro sanitario solo indica el nombre del principio activo ("PLERIXAFOR"); según los datos farmacológicos, movilización de células madre hematopoyéticas |
| Nueva Indicación Predicha | Mieloma de células plasmáticas indolente |
| Puntaje de Predicción TxGNN | 0.9934 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Plerixafor bloquea el receptor CXCR4 (y también interactúa con ACKR3). Al interrumpir el eje CXCL12-CXCR4, que mantiene las células ancladas en la médula ósea, libera células madre hacia la sangre periférica. Por eso se usa para recolectarlas antes de un trasplante. Los datos compilados no incluyen una descripción detallada del mecanismo de acción, pero este efecto farmacológico está bien documentado.

La relación con la nueva indicación es plausible. Las células de mieloma dependen del nicho de la médula ósea, y bloquear CXCR4 podría alterar ese anclaje. Sin embargo, el uso actual de plerixafor en mieloma múltiple es de **apoyo** (recolectar células para el trasplante), no una acción sobre la enfermedad. No hay datos que demuestren actividad contra la enfermedad en su forma indolente.

La predicción debe tomarse como una hipótesis. El puntaje del modelo es muy alto, pero no se aportó ningún estudio que lo confirme.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para esta indicación.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta indicación.

<!-- review:begin co-lic-20261105-plerixafor-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los tres registros están **cancelados**; actualmente no hay registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-plerixafor-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20056150 | MOZOBIL® | SOLUCION INYECTABLE | PLERIXAFOR | Vigente |
| 20187826 | AUROPLERISTEM 20 MG/ML | SOLUCION INYECTABLE | PLERIXAFOR | Vigente |
| 20255171 | PLERIXAFOR 24 MG SOLUCION INYECTABLE | SOLUCION INYECTABLE | PLERIXAFOR | Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-plerixafor-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Plerixafor los datos contienen 3 registro(s): 3 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 3 |
| Titular del registro | GENZYME CORPORATION | 1 |
| Titular del registro | EUGIA PHARMA SPECIALITIES LIMITED | 1 |
| Titular del registro | AVALON PHARMACEUTICAL S.A | 1 |
| Descripción ATC | PLERIXAFOR | 3 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 3 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-plerixafor-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas por el grafo de conocimiento** (no provienen del texto del prospecto): trombocitopenia, enfermedad con función renal alterada y leucemia.
- **Interacciones farmacológicas**: la consulta no identificó interacciones con otros fármacos. Solo se registraron los blancos farmacológicos de plerixafor, CXCR4 y ACKR3.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La indicación solo cuenta con una predicción del modelo (nivel L5), sin ensayos ni literatura, y el uso actual de plerixafor en mieloma es de apoyo y no sobre la enfermedad.

<!-- review:begin co-lic-20261105-plerixafor-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La indicación solo cuenta con una predicción del modelo (nivel L5), sin ensayos ni literatura, y el uso actual de plerixafor en mieloma es de apoyo y no sobre la enfermedad. Además, no hay registros sanitarios vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-plerixafor-2 -->

**Nota sobre otras predicciones:** Entre las indicaciones predichas, la **leucemia mieloide** es la que tiene más respaldo (27 ensayos de fase 1 y 1/2, y revisiones sobre CXCR4 en leucemia mieloide aguda; nivel L2). Aun así, los ensayos son pequeños, de brazo único y varios terminaron antes de tiempo, por lo que no se ha demostrado superioridad frente al tratamiento estándar. Si se busca una línea de reposicionamiento, conviene evaluarla como pregunta de investigación.

**Para avanzar se necesita:**
- Estudios preclínicos o clínicos de plerixafor específicos en mieloma de células plasmáticas indolente
- Datos detallados del mecanismo de acción
- Prospecto con advertencias y contraindicaciones oficiales
- Aclarar la situación regulatoria en Colombia
- Evaluación de seguridad dadas las contraindicaciones señaladas (trombocitopenia, alteración renal)

<!-- review:begin co-lic-20261105-plerixafor-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria en Colombia, ya que los tres registros están cancelados" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-plerixafor-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los tres registros están **cancelados**; actualmente no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, no hay registros sanitarios vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "ya que los tres registros están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 3 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

