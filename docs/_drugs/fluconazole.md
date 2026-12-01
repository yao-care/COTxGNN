---
layout: default
title: Fluconazole
parent: Solo Predicción del Modelo (L5)
nav_order: 289
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Fluconazole: nueva indicación predicha, Queratoconjuntivitis epitelial punteada (nivel de evidencia L5). Indicación original: FLUCONAZOL"
monitor_inn: "Fluconazole"
predicted_indications: ["punctate epithelial keratoconjunctivitis"]
---

# Fluconazole
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **1** 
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

## Fluconazol: De Indicación Antifúngica (FLUCONAZOL) a Queratoconjuntivitis Epitelial Punteada
{: .text-alpha }

## Resumen en Una Frase

Fluconazol es un antifúngico triazólico, registrado en Colombia bajo el texto de indicación "FLUCONAZOL" (sin detalle de la enfermedad específica).
El modelo TxGNN predice que podría ser efectivo para **queratoconjuntivitis epitelial punteada**,
pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; la predicción se apoya solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | FLUCONAZOL (el registro no detalla la enfermedad) |
| Nueva Indicación Predicha | Queratoconjuntivitis epitelial punteada |
| Puntaje de Predicción TxGNN | 0.9924 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 18) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción original del fármaco. Según la información conocida, fluconazol es un antifúngico triazólico que inhibe la enzima fúngica CYP51 (lanosterol 14-alfa-demetilasa) y, con ello, bloquea la síntesis de ergosterol, un componente esencial de la membrana del hongo.

La relación con la nueva indicación es débil. La queratoconjuntivitis epitelial punteada suele ser de origen viral (por ejemplo, adenovirus) o estar asociada a ojo seco, toxicidad u otras inflamaciones no fúngicas. Un antifúngico no se esperaría que trate esas causas. Solo tendría sentido mecanístico si el cuadro tuviera un origen fúngico.

Por ello, el vínculo es **especulativo**: el único sustento es el puntaje alto del modelo (0.9924), sin un mecanismo explícito ni estudios reales que lo confirmen.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 1980782 | FLUCONAZOL CAPSULAS X 150 MG. | CAPSULA DURA | FLUCONAZOL | Vigente |
| 19901231 | FLUCONAZOL 150 MG CÁPSULAS | CAPSULA DURA | FLUCONAZOL | Vigente |
| 19928895 | FARZUL 150 MG CÁPSULAS DURAS | CAPSULA DURA | FLUCONAZOL | Vigente |
| 19930849 | FLUCONAZOL CAPSULAS 200 MG | CAPSULA DURA | FLUCONAZOL | Vigente |
| 19956005 | FLUCONAZOL 200 MG/100ML | SOLUCION INYECTABLE | FLUCONAZOL | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: síndrome de QT largo, síndrome de QT largo familiar, enfermedad renal, piouréter, enfermedad hepática y enfermedad de la vesícula biliar.
- **Interacciones farmacológicas**: se identificaron 100 interacciones en total; se muestran las de la muestra analizada.
  - **Mayor**: clorpropamida.
  - **Moderadas**: famotidina, rabeprazol, omeprazol, dexlansoprazol, hidrocortisona, triamcinolona, dexametasona, betametasona, budesonida (incluida la nasal), loperamida, aprepitant, bisacodilo, ácido picosulfúrico, polietilenglicol 3350 con electrolitos y saxagliptina.
  - **Menores**: anfotericina B (incluido el complejo lipídico) y claritromicina.

Para advertencias y contraindicaciones del prospecto, consultar el prospecto, ya que no se dispone de esos datos.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura, y el mecanismo antifúngico no explica un beneficio en una enfermedad ocular mayormente viral o no infecciosa.

<!-- review:begin co-lic-20261105-fluconazole-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos ni literatura, y el mecanismo antifúngico no explica un beneficio en una enfermedad ocular mayormente viral o no infecciosa. Además, los dos registros sanitarios en Colombia están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-fluconazole-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (MOA) desde DrugBank para analizar el vínculo mecanístico.
- Advertencias y contraindicaciones del prospecto de INVIMA, necesarias para el tamizaje de seguridad.
- Evidencia real (estudios preclínicos, series de casos o ensayos), por ejemplo en queratitis o queratoconjuntivitis de origen fúngico confirmado.
- Evaluación de la compatibilidad de la vía de administración (las formas registradas son orales e inyectables; una indicación ocular requeriría valorar formulaciones oftálmicas).
- Evaluación del riesgo de prolongación del QT y de las interacciones farmacológicas antes de cualquier uso en esta indicación.
- Aclarar la situación regulatoria.

<!-- review:begin co-lic-20261105-fluconazole-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria, dado que no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-fluconazole-2 -->

<!-- review:begin co-lic-20261201f-fluconazole-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "(la forma registrada es oral; una indicación ocular" Se corrigió la descripción de las formas farmacéuticas (revisión 2026-12-01): la frase se basaba solo en parte de los registros; se contrastó con todos los registros sanitarios de este principio activo en los datos del INVIMA (Código Único de Medicamentos, datos de 2026-03 y estado vigente). Las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201f-fluconazole-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, los dos registros sanitarios en Colombia están cancelados" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Registro 20053245: estado vigente → vencido | Reemplazado por la tabla de registros generada por programa (antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | forma registrada: también inyectable | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

