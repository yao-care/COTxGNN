---
layout: default
title: Mirtazapine
parent: Solo Predicción del Modelo (L5)
nav_order: 449
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-25
description: "Mirtazapine: nueva indicación predicha, Síndrome de Ohdo y variantes (nivel de evidencia L5). Indicación original: Mirtazapina"
monitor_inn: "Mirtazapine"
predicted_indications: ["Ohdo syndrome and variants", "blepharophimosis - intellectual disability syndrome, Ohdo type", "benign paroxysmal torticollis of infancy"]
---

# Mirtazapine
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Mirtazapina: De Mirtazapina (indicación registrada) a Síndrome de Ohdo y variantes
{: .text-alpha }

## Resumen en Una Frase

Mirtazapina es un antidepresivo cuyos registros sanitarios en Colombia figuran bajo el nombre del principio activo, sin un texto de indicación detallado; en la literatura farmacológica se usa para el trastorno depresivo mayor.
El modelo TxGNN predice que podría ser efectivo para el **Síndrome de Ohdo y variantes**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección.
Se trata de una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Mirtazapina (el texto de indicación registrado en INVIMA solo menciona el nombre del principio activo) |
| Nueva Indicación Predicha | Síndrome de Ohdo y variantes |
| Puntaje de Predicción TxGNN | 0.9942 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 9 de 10) |
| Número de Registros Sanitarios | 10 (vigentes: 9) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Mirtazapine (traducción no oficial): «El mecanismo de acción de la mirtazapina en el tratamiento del trastorno depresivo mayor no está claro. Sin embargo, su eficacia podría estar mediada por su actividad como antagonista de los autorreceptores y heterorreceptores inhibidores α 2 -adrenérgicos presinápticos centrales y por la potenciación de la actividad noradrenérgica y serotoninérgica central.» Texto original en inglés: "The mechanism of action of mirtazapine for the treatment of major depressive disorder, is unclear. However, its efficacy could be mediated through its activity as an antagonist at central presynaptic α 2 -adrenergic inhibitory autoreceptors and heteroreceptors and enhancing central noradrenergic and serotonergic activity." ([DailyMed: Remeronsoltab (mirtazapine) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98ad1917-a094-44f5-a28f-a64a8cfcd887), versión del 2025-08-06; consultado el 2026-11-19). Según el conocimiento farmacológico general y los datos de afinidad por receptores, la mirtazapina es un antidepresivo noradrenérgico y serotoninérgico específico: tiene mayor afinidad por los adrenoceptores α2 (α2A, α2B, α2C) y por los receptores serotoninérgicos 5-HT2A y 5-HT2C, donde actúa como antagonista.

El síndrome de Ohdo y sus variantes son trastornos raros del neurodesarrollo, asociados comúnmente con mutaciones en KAT6B y desregulación de la cromatina o de mecanismos epigenéticos. **No se identifica una vía plausible** que conecte el perfil receptorial de la mirtazapina con la etiología genética de la enfermedad. El puntaje alto de TxGNN (0.9942) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni clínica independiente.

Cualquier uso sintomático (por ejemplo, para el sueño, el apetito o el estado de ánimo) sería especulativo y no está respaldado por los datos disponibles.

**Otras predicciones del modelo (todas con nivel L5 y recomendación Hold):**

<!-- review:begin co-lic-20261105-mirtazapine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los cuatro registros son de monofármaco y están cancelados; actualmente no hay productos vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-mirtazapine-2 -->

| Posición | Enfermedad | Puntaje TxGNN | Comentario |
|------|------|------|------|
| 2 | Síndrome de blefarofimosis con discapacidad intelectual, tipo Ohdo | 0.9911 | Se solapa con la predicción principal (espectro KAT6B); el puntaje proviene del modelo TxGNN (deep learning) y puede reflejar similitudes aprendidas entre enfermedades relacionadas, no evidencia biológica |
| 3 | Tortícolis paroxística benigna de la infancia | 0.9911 | Una conexión especulativa sería la modulación serotoninérgica (antagonismo 5-HT2 usado en profilaxis de migraña), pero no hay estudios y la condición se resuelve sola; faltan datos de seguridad en lactantes y los antidepresivos llevan advertencias pediátricas |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19928993 | MIRTAPAX ® | TABLETA RECUBIERTA | MIRTAZAPINA | Vigente |
| 19955888 | TAZEPIN® 30 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | MIRTAZAPINA | Vigente |
| 19974935 | MIRTAZAPINA 30 MG TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | MIRTAZAPINA | Vigente |
| 20052424 | MIRTAZAPINA HUMAX® TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | MIRTAZAPINA | Vigente |
| 20084048 | MIRTAZAPINA 15 MG | TABLETA | MIRTAZAPINA | Vigente |

Se muestran 5 de 10 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-mirtazapine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Mirtazapine los datos contienen 10 registro(s): 9 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 6 |
| Forma farmacéutica | TABLETA | 2 |
| Forma farmacéutica | TABLETA ORODISPERSABLE | 1 |
| Titular del registro | TECNOQUIMICAS S.A. | 2 |
| Titular del registro | MONTE VERDE S.A. | 1 |
| Titular del registro | MEGALABS COLOMBIA S.A.S | 1 |
| Titular del registro | SANDOZ GMBH | 1 |
| Titular del registro | HUMAX PHARMACEUTICAL S.A. | 1 |
| Titular del registro | ALTADIS FARMACÉUTICA S.A | 1 |
| Titular del registro | otros 2 valor(es) | 2 |
| Descripción ATC | MIRTAZAPINA | 9 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 9 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-mirtazapine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones y condiciones de riesgo según el grafo de conocimiento (no provienen del prospecto):** el grafo de conocimiento asocia la mirtazapina con las siguientes condiciones:
  - Neurológicas y psiquiátricas: epilepsia, trastorno bipolar maníaco, síndrome serotoninérgico, acatisia inducida por fármacos, atrofia multisistémica.
  - Cardiovasculares: hipotensión ortostática, trastornos hipotensivos, síndrome de taquicardia postural ortostática, accidente cerebrovascular y trastornos cerebrovasculares, infarto cerebral, infarto de miocardio, trombosis coronaria.
  - Hematológicas: neutropenia, agranulocitosis, hemoglobinopatías.
  - Hepáticas, biliares y renales: enfermedad hepática, enfermedad de la vesícula biliar, función renal alterada.
  - Metabólicas: hipertrigliceridemia, obesidad (incluida la monogénica).
- **Perfil farmacológico (receptores diana):** receptores 5-HT2A, 5-HT2C, y adrenoceptores α2A, α2B y α2C. Esta información describe el perfil de unión a receptores y no constituye una lista de interacciones fármaco-fármaco clínicas.
- **Población pediátrica:** los antidepresivos llevan advertencias pediátricas y no hay datos de seguridad en lactantes, relevante para la tercera predicción.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción es puramente computacional (nivel L5), sin ensayos clínicos ni literatura, y no existe un vínculo mecanístico plausible entre el perfil receptorial de la mirtazapina y la causa genética del síndrome de Ohdo.

<!-- review:begin co-lic-20261105-mirtazapine-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción es puramente computacional (nivel L5), sin ensayos clínicos ni literatura, y no existe un vínculo mecanístico plausible entre el perfil receptorial de la mirtazapina y la causa genética del síndrome de Ohdo. Además, no hay registros sanitarios vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-mirtazapine-3 -->

**Para avanzar se necesita:**
- Datos oficiales del mecanismo de acción (consulta a DrugBank)
- Advertencias y contraindicaciones del prospecto de INVIMA
- Evidencia preclínica o mecanística que conecte la acción de la mirtazapina con la vía KAT6B/epigenética
- Revisión de literatura dirigida sobre síndrome de Ohdo y antidepresivos

<!-- review:begin co-lic-20261031-mirtazapine-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Revisión de literatura dirigida sobre síndrome de Ohdo y antidepresivos / Clarificar la situación regulatoria (registros cancelados) si se considerara avanzar" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-mirtazapine-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Clarificar la situación regulatoria (registros cancelados) si se considerara avanzar" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Los cuatro registros son de monofármaco y están cancelados; actualmente no hay productos vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, no hay registros sanitarios vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Remeronsoltab (mirtazapine) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98ad1917-a094-44f5-a28f-a64a8cfcd887) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 9 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

