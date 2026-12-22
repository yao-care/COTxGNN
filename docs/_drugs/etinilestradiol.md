---
layout: default
title: Etinilestradiol
parent: Solo Predicción del Modelo (L5)
nav_order: 343
evidence_level: L5
indication_count: 1
drugbank_id: DB00977
monitor_inn: "Ethinylestradiol"
predicted_indications: ["zinc, elevated plasma"]
last_modified_at: 2026-12-22
description: "Etinilestradiol: nueva indicación predicha, zinc plasmático elevado (zinc, elevated plasma) (nivel de evidencia L5). Indicación original: CIPROTERONE Y ESTROGENO"
---

# Etinilestradiol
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

## Etinilestradiol: zinc plasmático elevado (zinc, elevated plasma)
{: .text-alpha }

## Resumen en Una Frase

Etinilestradiol es un estrógeno sintético que actúa como agonista del receptor de estrógenos y se utiliza en Colombia en anticonceptivos orales combinados y en un anillo vaginal.
El modelo TxGNN predice que podría ser efectivo para **zinc plasmático elevado (zinc, elevated plasma)**, pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CIPROTERONE Y ESTROGENO; LEVONORGESTREL Y ETINILESTRADIOL; CLORMADINONA Y ETINILESTRADIOL; DROSPIRENONA Y ESTROGENO; DROSPIRENONA Y ETINILESTRADIOL; ANILLO VAGINAL CON PROGESTAGENO Y ESTROGENO; CLORMADINONA Y ESTROGENO; DIENOGEST Y ETINILESTRADIOL |
| Nueva Indicación Predicha | zinc plasmático elevado (zinc, elevated plasma) |
| Puntaje de Predicción TxGNN | 0.9963 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 18) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para norelgestromin and ethinyl estradiol (combinación que contiene Etinilestradiol) (traducción no oficial): «El NGMN es el progestágeno activo principalmente responsable de la actividad progestacional que se produce en las mujeres tras la aplicación del sistema transdérmico de norelgestromina y etinilestradiol.» Texto original en inglés: "NGMN is the active progestin largely responsible for the progestational activity that occurs in women following application of norelgestromin and ethinyl estradiol transdermal system." ([DailyMed: norelgestromin and ethinyl estradiol prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10fa1458-c8ed-4197-922a-1ba7271d2b02), versión del 2026-04-16; consultado el 2026-12-22). Por conocimiento general, el etinilestradiol es un agonista del receptor de estrógenos, y la exposición a estrógenos (por ejemplo, con anticonceptivos orales) puede alterar la homeostasis de oligoelementos, como el cobre (por aumento de ceruloplasmina) y el zinc (por cambios en la albúmina y en la unión a metalotioneínas).

Sin embargo, no existe un mecanismo validado que respalde un beneficio terapéutico. Los efectos publicados sobre el zinc plasmático son inconsistentes y con más frecuencia se describen como niveles más bajos, no más altos. Además, "zinc plasmático elevado" es un hallazgo de laboratorio más que una enfermedad tratable, por lo que la predicción podría ser un artefacto del modelo. Cualquier efecto real sería probablemente un cambio adverso o de biomarcador, no un beneficio. El puntaje alto (0,9963) es solo una predicción computacional, sin respaldo clínico ni bibliográfico en los datos compilados.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

La lista de registros puede ser parcial: hay al menos 20 registros sanitarios, de los cuales 18 están vigentes y 2 cancelados. Se presentan los 5 primeros.

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19902231 | FACETIX® TABLETAS RECUBIERTAS | TABLETA | CIPROTERONE Y ESTROGENO | Vigente |
| 19907975 | MICROFEMIN | TABLETA CUBIERTA (GRAGEA) | LEVONORGESTREL Y ETINILESTRADIOL | Vigente |
| 19908328 | BELARA® TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | CLORMADINONA Y ETINILESTRADIOL | Vigente |
| 19951775 | YAX® | TABLETA RECUBIERTA | DROSPIRENONA Y ESTROGENO | Vigente |
| 19968665 | YASMINIQ® | TABLETA CUBIERTA CON PELICULA | DROSPIRENONA Y ETINILESTRADIOL | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (L5), sin ensayos ni publicaciones, y el supuesto efecto sobre el zinc sería más probablemente un cambio de laboratorio o adverso que un beneficio terapéutico.

**Para avanzar se necesita:**
- Estudios clínicos o bibliográficos que evalúen directamente el efecto del etinilestradiol sobre el zinc plasmático
- Datos del mecanismo de acción
- Información de seguridad del prospecto (advertencias y contraindicaciones), actualmente no disponible
- Aclarar si "zinc plasmático elevado" constituye una indicación terapéutica válida

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: norelgestromin and ethinyl estradiol prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10fa1458-c8ed-4197-922a-1ba7271d2b02) |
| 2026-12-22 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: norelgestromin and ethinyl estradiol prescribing information, Zydus Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10fa1458-c8ed-4197-922a-1ba7271d2b02) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

