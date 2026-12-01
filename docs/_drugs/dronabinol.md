---
layout: default
title: Dronabinol
parent: Solo Predicción del Modelo (L5)
nav_order: 237
evidence_level: L5
indication_count: 9
monitor_inn: "dronabinol"
drugbank_id: DB00470
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "headache disorder", "trigeminal autonomic cephalalgia", "pulmonary hypertension", "hypertrichosis (disease)", "kyphoscoliotic heart disease", "Ambras type hypertrichosis universalis congenita", "atrophoderma vermiculata"]
last_modified_at: 2026-11-24
description: "Dronabinol: nueva indicación predicha, Trastorno de migraña (migraine disorder) (nivel de evidencia L5). En Colombia, registros sanitarios del INVIMA: 4 (vigentes: 0; además, temporalmente no comercializados: 4)"
---

# Dronabinol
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

## Dronabinol: Trastorno de migraña (migraine disorder)
{: .text-alpha }

## Resumen en Una Frase

Dronabinol (delta-9-tetrahidrocannabinol) es un agonista de los receptores cannabinoides que figura en los datos del INVIMA en Colombia (estado actual en el Resumen rápido y en la tabla de Información de Mercado en Colombia).
El modelo TxGNN predice que podría ser efectivo para **trastorno de migraña (migraine disorder)**, pero la evidencia es limitada: un único ensayo clínico de Fase 2 completado sin resultados disponibles y una publicación general sobre uso médico del cannabis, por lo que el nivel de evidencia es **L5**.

<!-- review:begin co-lic-20261201s-dronabinol-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Dronabinol (delta-9-tetrahidrocannabinol) es un agonista de los receptores cannabinoides, con registros sanitarios en Colombia que actualmente no se comercializan." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-dronabinol-1 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Trastorno de migraña (migraine disorder) |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Autorizado pero no comercializado (registros: 4) |
| Número de Registros Sanitarios | 4 (vigentes: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Dronabinol es un agonista de los receptores CB1 y CB2. El sistema endocannabinoide modula la señalización nociceptiva en la vía trigeminovascular, la liberación de serotonina y la sensibilización central del dolor, procesos relevantes para la fisiopatología de la migraña. Los datos compilados para este informe no incluyen una descripción detallada del mecanismo de acción, por lo que este vínculo se basa en la biología general de los cannabinoides.

El puntaje del modelo es muy alto y coherente con esta biología, pero es una predicción computacional y no una prueba clínica. No hay estudios publicados que evalúen dronabinol en migraña y demuestren eficacia o seguridad.

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00123201](https://clinicaltrials.gov/study/NCT00123201) | Fase 2 | Completado | No informada | Estudio multicéntrico, aleatorizado, doble ciego y controlado con placebo de dronabinol en inhalador de dosis medida para el tratamiento agudo de la migraña moderada a grave (2005-2007). No se dispone de resultados publicados ni registrados. |

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [10575286](https://pubmed.ncbi.nlm.nih.gov/10575286/) | 1999 | Encuesta | Forschende Komplementarmedizin | Encuesta sobre el uso médico de productos de cannabis en países de habla alemana; es de carácter general y no evalúa específicamente la migraña. |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19967436 | LAXENOL 2.5 MG | CAPSULA BLANDA | DRONABINOL | Temp. no comerc - Vigente |
| 19967437 | LAXENOL 5 MG | CAPSULA BLANDA | DRONABINOL | Temp. no comerc - Vigente |
| 19967647 | LAXENOL 10 MG | CAPSULA BLANDA | DRONABINOL | Temp. no comerc - Vigente |
| 20233134 | LAXENOL® 5 MG | CAPSULA BLANDA | DRONABINOL | Temp. no comerc - Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 357 interacciones registradas. Entre las principales:
  - **Mayor**: tramadol.
  - **Moderadas**: fentanilo, codeína, dihidrocodeína, alfentanilo, etanol, butalbital, clorfeniramina, gabapentina, fluvoxamina, nifedipino, furosemida, fosfenitoína, acebutolol, aldesleucina, entre otros. Destaca el posible efecto aditivo con depresores del sistema nervioso central.
- Dronabinol puede causar taquicardia e hipotensión, lo que es una preocupación cardiovascular.
- Los datos compilados señalan posibles condiciones de precaución: trastornos hipertensivos e hipotensivos, epilepsia, trastornos de ansiedad, trastorno bipolar, esquizofrenia y trastornos por consumo de sustancias.

Consultar el prospecto para información de seguridad adicional.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto y plausibilidad biológica, pero el único ensayo directamente relacionado (Fase 2) no tiene resultados disponibles y no existen estudios publicados que evalúen dronabinol en migraña. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Obtener los resultados del ensayo NCT00123201 (publicación o contacto con los patrocinadores) para verificar la intervención, la población y los desenlaces.
- Datos detallados del mecanismo de acción.
- Revisión del prospecto aprobado por INVIMA (advertencias y contraindicaciones).
- Evaluación del perfil de seguridad cardiovascular y neuropsiquiátrico en pacientes con migraña.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | „registros que actualmente no se comercializan“ → figura en los datos del INVIMA (ver Resumen rápido y tabla) | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

