---
layout: default
title: Empagliflozina
parent: Solo Predicción del Modelo (L5)
nav_order: 319
evidence_level: L5
indication_count: 3
drugbank_id: DB09038
monitor_inn: "Empagliflozin"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia"]
last_modified_at: 2026-12-23
description: "Empagliflozina: nueva indicación predicha, Síndrome de la persona rígida clásico (classic stiff person syndrome) (nivel de evidencia L5). Indicación original: EMPAGLIFLOZINA"
---

# Empagliflozina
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

## Empagliflozina: Síndrome de la persona rígida clásico (classic stiff person syndrome)
{: .text-alpha }

## Resumen en Una Frase

Empagliflozina es un inhibidor del cotransportador sodio-glucosa tipo 2 (SGLT2) que cuenta con registros sanitarios vigentes en Colombia.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de la persona rígida clásico (classic stiff person syndrome)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | EMPAGLIFLOZINA; METFORMINA Y EMPAGLIFLOZINA; EMPAGLIFLOZINA / LINAGLIPTINA |
| Nueva Indicación Predicha | Síndrome de la persona rígida clásico (classic stiff person syndrome) |
| Puntaje de Predicción TxGNN | 0.9906 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 11 de 13) |
| Número de Registros Sanitarios | 13 (vigentes: 11) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Empagliflozina (traducción no oficial): «La empagliflozina es un inhibidor del SGLT2, el transportador predominante responsable de la reabsorción de la glucosa desde el filtrado glomerular de vuelta a la circulación. Al inhibir el SGLT2, la empagliflozina reduce la reabsorción renal de la glucosa filtrada y disminuye el umbral renal de glucosa, con lo que aumenta la excreción urinaria de glucosa.» Texto original en inglés: "Empagliflozin is an inhibitor of SGLT2, the predominant transporter responsible for reabsorption of glucose from the glomerular filtrate back into the circulation. By inhibiting SGLT2, empagliflozin reduces renal reabsorption of filtered glucose and lowers the renal threshold for glucose, and thereby increases urinary glucose excretion." ([DailyMed: Jardiance (empagliflozin) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5777b8a8-ada6-4950-8548-43a1de11f075), versión del 2026-12-01; consultado el 2026-12-21). Según la información conocida, empagliflozina pertenece a la clase de inhibidores de SGLT2, que reducen la reabsorción renal de glucosa.

El síndrome de la persona rígida clásico es un trastorno neurológico de origen autoinmune, habitualmente asociado con anticuerpos anti-GAD65 y una alteración de la inhibición mediada por GABA. No se identifica un vínculo mecanístico plausible entre la inhibición de SGLT2 y esta fisiopatología.

El puntaje alto (0,9906) es solo una predicción del modelo y probablemente refleja la estructura de la red de relaciones entre enfermedades, no una justificación biológica. Esta predicción debe considerarse hipotética hasta que exista una revisión biológica y evidencia real.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

Los registros incluyen productos de un solo componente y combinaciones con metformina o linagliptina.

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20061998 | JARDIANCE® 25 MG | TABLETA RECUBIERTA | EMPAGLIFLOZINA | Vigente |
| 20073367 | JARDIANCE 10 MG | TABLETA RECUBIERTA | EMPAGLIFLOZINA | Vigente |
| 20101182 | JARDIANCE DUO® 12.5 MG / 1000 MG | TABLETA CON RECUBRIMIENTO ENTÉRICO | METFORMINA Y EMPAGLIFLOZINA | Vigente |
| 20101206 | JARDIANCE DUO® 12.5MG/850MG | TABLETA CUBIERTA CON PELICULA | METFORMINA Y EMPAGLIFLOZINA | Vigente |
| 20108712 | GLYXAMBI® 25 MG/ 5 MG | TABLETA RECUBIERTA | EMPAGLIFLOZINA / LINAGLIPTINA | Vigente |

Se muestran 5 de 13 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no tiene ensayos clínicos ni publicaciones que estudien directamente el síndrome de la persona rígida, y no se identifica un mecanismo plausible que conecte la inhibición de SGLT2 con esta enfermedad. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de empagliflozina y una revisión biológica de su posible relación con la vía GABAérgica o autoinmune.
- Estudios preclínicos o publicaciones que evalúen directamente esta enfermedad.
- Información de seguridad del prospecto autorizado en Colombia (advertencias y contraindicaciones).

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Jardiance (empagliflozin) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5777b8a8-ada6-4950-8548-43a1de11f075) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Jardiance (empagliflozin) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5777b8a8-ada6-4950-8548-43a1de11f075) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

