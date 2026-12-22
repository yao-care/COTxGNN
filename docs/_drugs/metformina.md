---
layout: default
title: Metformina
parent: Solo Predicción del Modelo (L5)
nav_order: 558
evidence_level: L5
indication_count: 5
drugbank_id: DB00331
monitor_inn: "Metformin"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy"]
last_modified_at: 2026-12-22
description: "Metformina: nueva indicación predicha, Síndrome de la persona rígida clásico (classic stiff person syndrome) (nivel de evidencia L5). Indicación original: METFORMINA Y SULFONILUREAS"
---

# Metformina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **5** 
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

## Metformina: Síndrome de la persona rígida clásico (classic stiff person syndrome)
{: .text-alpha }

## Resumen en Una Frase

Metformina es un fármaco de la clase de las biguanidas, comercializado en Colombia en varias presentaciones orales.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de la persona rígida clásico (classic stiff person syndrome)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: es solo una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | METFORMINA Y SULFONILUREAS; METFORMINA; METFORMINA Y SITAGLIPTINA; METFORMINA / VILDAGLIPTINA |
| Nueva Indicación Predicha | Síndrome de la persona rígida clásico (classic stiff person syndrome) |
| Puntaje de Predicción TxGNN | 0.9945 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 19) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Metformina (traducción no oficial): «La metformina es un antihiperglucemiante que mejora la tolerancia a la glucosa en pacientes con diabetes mellitus de tipo 2 y reduce tanto la glucosa plasmática basal como la posprandial. La metformina disminuye la producción hepática de glucosa, disminuye la absorción intestinal de glucosa y mejora la sensibilidad a la insulina al aumentar la captación y la utilización periféricas de glucosa.» Texto original en inglés: "Metformin is an antihyperglycemic agent which improves glucose tolerance in patients with type 2 diabetes mellitus, lowering both basal and postprandial plasma glucose. Metformin decreases hepatic glucose production, decreases intestinal absorption of glucose, and improves insulin sensitivity by increasing peripheral glucose uptake and utilization." ([DailyMed: Metformin Hydrochloride Extended Release (metformin hydrochloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14f3091c-f243-4364-b433-727c7d4ef8d5), versión del 2026-07-07; consultado el 2026-12-21). Metformina es una biguanida, y en la literatura general se le atribuyen la activación de AMPK y efectos antiinflamatorios. Estos mecanismos no están documentados en los datos de este informe y se mencionan solo como contexto.

El síndrome de la persona rígida clásico es un trastorno neurológico de base autoinmune, asociado con frecuencia a anticuerpos anti-GAD65 y a una alteración de la señalización GABAérgica. Los datos compilados no muestran un vínculo mecanístico entre metformina y esta enfermedad. La conexión con la modulación inmunitaria o metabólica es una hipótesis especulativa, sin ensayos ni literatura que la sustenten.

El puntaje de 0,9945 es una salida del modelo, no una prueba de eficacia. Sin estudios que evalúen directamente esta enfermedad, la predicción no es accionable clínicamente por ahora.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19924741 | GLUCOVANCE 500/2.5 MG TABLETAS | TABLETA CUBIERTA CON PELICULA | METFORMINA Y SULFONILUREAS | Vigente |
| 19936956 | METFORMINA CLORHIDRATO TABLETAS 850 MG | TABLETA RECUBIERTA | METFORMINA | Vigente |
| 19941292 | GLUCOPHAGE ® XR TABLETA DE LIBERACION PROLONGADA | TABLETA DE LIBERACION PROLONGADA | METFORMINA | Vigente |
| 19944665 | METFORMINA CLORHIDRATO 850 MG | TABLETA RECUBIERTA | METFORMINA | Vigente |
| 19977388 | AMARYL® M 2 MG/500 MG COMPRIMIDOS | TABLETA CUBIERTA CON PELICULA | METFORMINA Y SULFONILUREAS | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

Metformina figura como **comercializada** en Colombia. Las presentaciones son tabletas orales: recubiertas, cubiertas con película, de liberación prolongada y simples.

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos clínicos ni publicaciones que estudien directamente el síndrome de la persona rígida clásico. Tampoco hay un vínculo mecanístico respaldado por datos.

**Para avanzar se necesita:**
- Datos del mecanismo de acción de metformina y un análisis de su relación con la fisiopatología de la enfermedad (autoinmunidad anti-GAD65, señalización GABAérgica)
- Revisión sistemática de la literatura preclínica y clínica sobre esta enfermedad
- Información de seguridad del prospecto (advertencias, contraindicaciones e interacciones), actualmente no disponible
- Evaluación de la viabilidad de estudios exploratorios, dada la rareza de la enfermedad, solo si la revisión previa aporta respaldo

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Metformin Hydrochloride Extended Release (metformin hydrochloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14f3091c-f243-4364-b433-727c7d4ef8d5) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Metformin Hydrochloride Extended Release (metformin hydrochloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14f3091c-f243-4364-b433-727c7d4ef8d5) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

