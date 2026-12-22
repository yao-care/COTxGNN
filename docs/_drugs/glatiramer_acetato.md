---
layout: default
title: Glatiramer Acetato
parent: Solo Predicción del Modelo (L5)
nav_order: 407
evidence_level: L5
indication_count: 1
drugbank_id: DB05259
monitor_inn: "Glatiramer"
predicted_indications: ["hemoglobinopathy"]
last_modified_at: 2026-12-22
description: "Glatiramer Acetato: nueva indicación predicha, hemoglobinopatía (hemoglobinopathy) (nivel de evidencia L5). En Colombia, registros sanitarios del INVIMA: 2 (vigentes: 0; además, temporalmente no comercializados: 2)"
---

# Glatiramer Acetato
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

## Glatiramer Acetato: hemoglobinopatía (hemoglobinopathy)
{: .text-alpha }

## Resumen en Una Frase

Glatiramer acetato es un inmunomodulador utilizado en esclerosis múltiple. El modelo TxGNN predice que podría ser efectivo para **hemoglobinopatía (hemoglobinopathy)**, pero actualmente no hay ensayos clínicos y solo se identificó **1 publicación**, que no estudia directamente esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | hemoglobinopatía (hemoglobinopathy) |
| Puntaje de Predicción TxGNN | 0.9903 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Autorizado pero no comercializado (registros: 2) |
| Número de Registros Sanitarios | 2 (vigentes: 0) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Glatiramer Acetato (traducción no oficial): «No se comprende por completo el mecanismo o los mecanismos por los cuales el acetato de glatirámero ejerce sus efectos en los pacientes con EM. Sin embargo, se cree que el acetato de glatirámero actúa modificando los procesos inmunitarios que se consideran responsables de la patogenia de la EM.» Texto original en inglés: "The mechanism(s) by which glatiramer acetate exerts its effects in patients with MS are not fully understood. However, glatiramer acetate is thought to act by modifying immune processes that are believed to be responsible for the pathogenesis of MS." ([DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=028fdf0e-2340-407b-bcd8-5a99accdddbf), versión del 2026-10-26; consultado el 2026-12-21). Según la información conocida, el glatiramer acetato actúa como inmunomodulador: favorece un desplazamiento de la respuesta inmune de tipo Th1 hacia Th2 e induce linfocitos T reguladores.

Una relación posible, pero meramente especulativa, sería que esta modulación inmune influyera sobre la inflamación crónica y la activación inmune que se observan en las hemoglobinopatías (por ejemplo, enfermedad de células falciformes o talasemia). Ningún dato compilado respalda este vínculo.

La puntaje del modelo es muy alto (0,9903), pero es solo una predicción computacional. La única publicación recuperada describe trastornos inmunes tras suspender natalizumab en una paciente con esclerosis múltiple que además tenía beta-talasemia; es un caso aislado y no evalúa el glatiramer acetato en hemoglobinopatía.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|------|------|------|---------|
| [28372806](https://pubmed.ncbi.nlm.nih.gov/28372806/) | 2017 | Revisión | Revue neurologique | Caso de una mujer de 35 años con esclerosis múltiple (y antecedente de beta-talasemia) que desarrolló múltiples trastornos inmunes tras suspender natalizumab. No evalúa glatiramer acetato en hemoglobinopatía. |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20137938 | GLATIR® 40 MG/ML | SOLUCION INYECTABLE | GLATIRAMER ACETATO | Temp. no comerc - Vigente |
| 20235619 | MERIGLAT® 40 MG/ML | SOLUCION INYECTABLE | GLATIRAMER ACETATO | Temp. no comerc - Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo; no hay ensayos clínicos ni estudios que evalúen directamente el glatiramer acetato en hemoglobinopatía, por lo que el nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del glatiramer acetato y de su posible relación con la fisiopatología de las hemoglobinopatías
- Estudios preclínicos o clínicos que evalúen directamente el fármaco en hemoglobinopatía
- Información de seguridad del prospecto (advertencias y contraindicaciones) antes de cualquier evaluación de seguridad
- Evaluación de compatibilidad de la vía de administración (inyectable) con la nueva indicación

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=028fdf0e-2340-407b-bcd8-5a99accdddbf) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=028fdf0e-2340-407b-bcd8-5a99accdddbf) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

