---
layout: default
title: Upadacitinib
parent: Solo Predicción del Modelo (L5)
nav_order: 650
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Upadacitinib: nueva indicación predicha, Síndrome de microftalmía colobomatosa con displasia rizomélica (nivel de evidencia L5). Indicación original: No especificada en el registro (el texto aprobado…"
monitor_inn: "upadacitinib"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
---

# Upadacitinib
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Upadacitinib: De Indicación Original No Especificada a Síndrome de Microftalmía Colobomatosa con Displasia Rizomélica
{: .text-alpha }

## Resumen en Una Frase

Upadacitinib (marca RINVOQ®) es un inhibidor de JAK1 de administración oral; en los registros sanitarios de Colombia la indicación aprobada figura solo con el nombre del principio activo, sin detalle de la enfermedad.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de microftalmía colobomatosa con displasia rizomélica**, con **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección.
La predicción se basa únicamente en el puntaje del modelo, sin estudios reales.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No especificada en el registro (el texto aprobado solo indica "UPADACITINIB") |
| Nueva Indicación Predicha | Síndrome de microftalmía colobomatosa con displasia rizomélica |
| Puntaje de Predicción TxGNN | 0.9961 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Upadacitinib (traducción no oficial): «El upadacitinib es un inhibidor de las cinasas Janus (JAK). Las JAK son enzimas intracelulares que transmiten señales derivadas de las interacciones entre citocinas o factores de crecimiento y sus receptores en la membrana celular para influir en los procesos celulares de la hematopoyesis y la función de las células inmunitarias.» Texto original en inglés: "Upadacitinib is a Janus kinase (JAK) inhibitor. JAKs are intracellular enzymes which transmit signals arising from cytokine or growth factor-receptor interactions on the cellular membrane to influence cellular processes of hematopoiesis and immune cell function." ([DailyMed: Rinvoq (upadacitinib) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2966aec7-2ef0-923c-d8ff-fe1a957bf095), versión del 2026-06-30; consultado el 2026-11-19). Según la información conocida, upadacitinib es un inhibidor de JAK1, que bloquea la señalización inflamatoria JAK-STAT.

La nueva indicación predicha es un síndrome congénito raro que afecta el desarrollo ocular y esquelético. Estos trastornos suelen tener origen genético y no depender de la señalización inflamatoria mediada por JAK-STAT, que es el blanco de upadacitinib. No se puede establecer un vínculo mecanístico plausible a partir de los datos disponibles.

El puntaje alto (0.9961) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica. Esta predicción debe considerarse con mucha cautela.

**Otra predicción del modelo:** el síndrome de braquidactilia-sindactilia (puntaje 0.9958, nivel L5, Hold). También es una malformación congénita de las extremidades, ligada a vías de desarrollo (por ejemplo HOX o BMP/GDF5) y no a la señalización inflamatoria JAK-STAT. Tampoco cuenta con ensayos clínicos ni literatura.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20178268 | RINVOQ® | TABLETA DE LIBERACION PROLONGADA | UPADACITINIB | Vigente |
| 20224531 | RINVOQ® 45 MG | TABLETA DE LIBERACION PROLONGADA | UPADACITINIB | Temp. no comerc - Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Todos los registros pertenecen a ABBVIE S.A.S.

<!-- review:begin co-lic-20261105-upadacitinib-2 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Ambos registros pertenecen a ABBVIE S.A.S. y actualmente no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Además, «Ambos registros» se cambió por «Todos los registros» para no fijar una cifra. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-upadacitinib-2 -->

---

## Consideraciones de Seguridad

**Interacciones Farmacológicas:** se identificaron 359 interacciones. Entre las principales:

- **Gravedad mayor:** hidrocortisona, triamcinolona, dexametasona, beclometasona, betametasona, budesonida, prednisona, prednisolona, claritromicina, cobicistat, deferiprona, iobenguano (I-131).
- **Gravedad moderada:** aprepitant, cimetidina, miconazol, deferasirox.
- **Gravedad menor:** sulfato, acetato y gluconato de zinc.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La única base es un puntaje alto del modelo, sin ensayos clínicos ni literatura, y sin un vínculo mecanístico plausible entre la inhibición de JAK1 y un síndrome congénito del desarrollo.

<!-- review:begin co-lic-20261105-upadacitinib-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La única base es un puntaje alto del modelo, sin ensayos clínicos ni literatura, y sin un vínculo mecanístico plausible entre la inhibición de JAK1 y un síndrome congénito del desarrollo. Además, el producto no tiene registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-upadacitinib-3 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consultar la API de DrugBank)
- Advertencias y contraindicaciones del prospecto de INVIMA
- Evidencia biológica o preclínica que vincule la vía JAK-STAT con la fisiopatología de este síndrome
- Evaluación de compatibilidad de vía de administración y similitud con la indicación original (pendientes)

<!-- review:begin co-lic-20261031-upadacitinib-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Aclarar la indicación original aprobada y la situación regulatoria (registros cancelados) / Evaluación de compatibilidad de vía de administración y similitud con la indicación original (pendientes)" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-upadacitinib-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la indicación original aprobada y la situación regulatoria (registros cancelados)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Eliminado: "y actualmente no hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el producto no tiene registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Rinvoq (upadacitinib) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2966aec7-2ef0-923c-d8ff-fe1a957bf095) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

