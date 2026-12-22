---
layout: default
title: Glimepirida
parent: Solo Predicción del Modelo (L5)
nav_order: 409
evidence_level: L5
indication_count: 9
drugbank_id: DB00222
monitor_inn: "Glimepiride"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
last_modified_at: 2026-12-22
description: "Glimepirida: nueva indicación predicha, Síndrome de la extremidad rígida focal (focal stiff limb syndrome) (nivel de evidencia L5). Indicación original: GLIMEPIRIDA"
---

# Glimepirida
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

## Glimepirida: Síndrome de la extremidad rígida focal (focal stiff limb syndrome)
{: .text-alpha }

## Resumen en Una Frase

Glimepirida es una sulfonilurea que estimula la liberación de insulina desde las células beta del páncreas.
El modelo TxGNN predice que podría ser efectiva para el **síndrome de la extremidad rígida focal (focal stiff limb syndrome)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | GLIMEPIRIDA; METFORMINA Y SULFONILUREAS |
| Nueva Indicación Predicha | Síndrome de la extremidad rígida focal (focal stiff limb syndrome) |
| Puntaje de Predicción TxGNN | 0.9975 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 9 de 10) |
| Número de Registros Sanitarios | 10 (vigentes: 9) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Glimepirida (traducción no oficial): «La glimepirida reduce la glucemia principalmente al estimular la liberación de insulina por las células beta pancreáticas. Las sulfonilureas se unen al receptor de sulfonilurea de la membrana plasmática de las células beta pancreáticas, lo que provoca el cierre del canal de potasio sensible al ATP y, en consecuencia, estimula la liberación de insulina.» Texto original en inglés: "Glimepiride primarily lowers blood glucose by stimulating the release of insulin from pancreatic beta cells. Sulfonylureas bind to the sulfonylurea receptor in the pancreatic beta-cell plasma membrane, leading to closure of the ATP-sensitive potassium channel, thereby stimulating the release of insulin." ([DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa), versión del 2024-08-20; consultado el 2026-12-21). Según la información conocida, glimepirida es una sulfonilurea que bloquea los canales de potasio dependientes de ATP de la célula beta pancreática, lo que aumenta la secreción de insulina.

El síndrome de la extremidad rígida focal es una variante del espectro de la persona rígida, con base autoinmune y alteración de la inhibición GABAérgica o glicinérgica. No se identifica una conexión plausible entre este mecanismo y la farmacología de las sulfonilureas.

Por lo tanto, no se ha establecido un vínculo mecanístico. El puntaje alto (0.9975) es solo una predicción del modelo y podría reflejar la cercanía con la autoinmunidad asociada a la diabetes (por ejemplo, anticuerpos anti-GAD), más que un efecto terapéutico real.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

Según los registros locales, el estado de mercado es comercializado: 9 de 9 registros sanitarios están vigentes y 1 está cancelado.

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19915564 | GLIMEPIRIDA 4 MG COMPRIMIDOS | TABLETA | GLIMEPIRIDA | Vigente |
| 19927153 | GLIMEPIRIDA 2 MG TABLETA | TABLETA | GLIMEPIRIDA | Vigente |
| 19977388 | AMARYL® M 2 MG/500 MG COMPRIMIDOS | TABLETA CUBIERTA CON PELICULA | METFORMINA Y SULFONILUREAS | Vigente |
| 19993840 | AMARYL®M 2MG/1000MG | TABLETA CUBIERTA CON PELICULA | METFORMINA Y SULFONILUREAS | Vigente |
| 19993841 | AMARYL®M 4 MG/ 1000 MG | TABLETA CUBIERTA CON PELICULA | METFORMINA Y SULFONILUREAS | Vigente |

Se muestran 5 de 10 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni literatura que estudien esta enfermedad, y no hay un vínculo mecanístico plausible entre el bloqueo de canales K-ATP y la fisiopatología del síndrome. La predicción se apoya únicamente en el puntaje del modelo.

**Para avanzar se necesita:**
- Datos del mecanismo de acción confirmados (por ejemplo, desde DrugBank)
- Prospecto de INVIMA con advertencias y contraindicaciones para el análisis de seguridad
- Evidencia preclínica o clínica que estudie directamente la enfermedad
- Una hipótesis mecanística que explique la asociación, distinguiéndola de la simple coocurrencia con diabetes y autoinmunidad anti-GAD

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

