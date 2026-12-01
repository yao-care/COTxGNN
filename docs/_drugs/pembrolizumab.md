---
layout: default
title: Pembrolizumab
parent: Solo Predicción del Modelo (L5)
nav_order: 505
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Pembrolizumab: nueva indicación predicha, Fibromatosis gingival (nivel de evidencia L5). Indicación original: No especificada en el registro"
monitor_inn: "PEMBROLIZUMAB"
predicted_indications: ["fibromatosis, gingival", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "fibroma of lung", "lung benign neoplasm", "ovarioleukodystrophy", "lung germ cell tumor", "pulmonary sulcus neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Pembrolizumab
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Pembrolizumab: De Indicación No Especificada en el Registro a Fibromatosis Gingival
{: .text-alpha }

## Resumen en Una Frase

Pembrolizumab (KEYTRUDA® en los datos del INVIMA) es un anticuerpo monoclonal que bloquea el receptor PD-1. En el registro sanitario colombiano la indicación aparece solo como el nombre del propio fármaco, sin detalle. En el ámbito internacional se usa en cáncer, como melanoma, cáncer de pulmón y otros tumores sólidos.
El modelo TxGNN predice que podría ser efectivo para **fibromatosis gingival**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción: se trata de una predicción puramente computacional.

<!-- review:begin co-lic-20261201s-pembrolizumab-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Pembrolizumab (comercializado como KEYTRUDA®) es un anticuerpo monoclonal que bloquea el receptor PD-1." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-pembrolizumab-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en el registro (el texto del registro solo indica "PEMBROLIZUMAB") |
| Nueva Indicación Predicha | Fibromatosis gingival |
| Puntaje de Prediccion TxGNN | 0.9940 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decision Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen una descripción formal del mecanismo de acción. Según la información farmacológica disponible, pembrolizumab es un anticuerpo que se une a PD-1 (CD279, gen *PDCD1*). Al bloquear esta vía, restablece la actividad de los linfocitos T contra las células tumorales. Su eficacia está demostrada en múltiples cánceres, como melanoma, cáncer de pulmón de células no pequeñas, cáncer de cabeza y cuello, y tumores con inestabilidad de microsatélites.

La fibromatosis gingival es un sobrecrecimiento del tejido de las encías, de origen hereditario o inducido por fármacos. **No se ha establecido un vínculo mecanístico** con el bloqueo de PD-1, y no se conoce un papel de este bloqueo en esa enfermedad. El puntaje alto (0.9940) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni clínica.

Por lo tanto, esta predicción debe considerarse una hipótesis sin respaldo. Además, el bloqueo de PD-1 conlleva riesgo de eventos adversos inmunomediados, lo que haría difícil justificar su uso en una condición benigna.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para fibromatosis gingival.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para fibromatosis gingival.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20085509 | KEYTRUDA® 100 MG | SOLUCION INYECTABLE | PEMBROLIZUMAB | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Inmunoterapia (anticuerpo monoclonal anti-PD-1); no es un citotóxico convencional |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Consultar el prospecto; en la práctica clínica se vigilan función tiroidea, hepática, renal y suprarrenal, dados los eventos adversos inmunomediados |
| Protección en Manejo | Consultar el prospecto y las normas institucionales de manejo de medicamentos oncológicos |

---

## Consideraciones de Seguridad

**Interacciones farmacológicas** (13 registradas):

- **Mayores:** lenalidomida, pomalidomida y talidomida.
- **Moderadas:** corticosteroides (hidrocortisona, triamcinolona, dexametasona, betametasona, budesonida, prednisolona, prednisona, metilprednisolona y deflazacort).
- **Farmacología:** el blanco molecular es PD-1 (CD279).

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para fibromatosis gingival es solo computacional (nivel L5), sin ensayos clínicos ni literatura, y sin un vínculo mecanístico plausible con el bloqueo de PD-1.

<!-- review:begin co-lic-20261105-pembrolizumab-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción para fibromatosis gingival es solo computacional (nivel L5), sin ensayos clínicos ni literatura, y sin un vínculo mecanístico plausible con el bloqueo de PD-1. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-pembrolizumab-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción y una justificación biológica de por qué el bloqueo de PD-1 sería relevante en la fibromatosis gingival.
- Estudios preclínicos o de mecanismo que respalden la hipótesis.
- Obtener el prospecto y revisar advertencias y contraindicaciones.
- Evaluar el balance riesgo-beneficio frente a los eventos adversos inmunomediados en una enfermedad benigna.

**Nota sobre otras predicciones:** el modelo generó otras ocho predicciones con puntajes similares (0.9928–0.9937), todas con decisión Hold. La más cercana al uso establecido de pembrolizumab es el tumor del surco pulmonar, para el cual no hay evidencia. Para el tumor benigno de pulmón y el tumor de células germinales de pulmón, las evidencias recuperadas se refieren a cánceres de pulmón malignos o a tumores sólidos en general, y no se pueden trasladar directamente. Ninguna de estas predicciones alcanza una evidencia específica suficiente.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | „comercializado como KEYTRUDA®“ → KEYTRUDA® en los datos del INVIMA | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

