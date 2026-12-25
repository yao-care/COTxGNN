---
layout: default
title: Arginina
parent: Solo Predicción del Modelo (L5)
nav_order: 72
evidence_level: L5
indication_count: 1
drugbank_id: DB00125
monitor_inn: "Arginine"
predicted_indications: ["gastroparesis (disease)"]
last_modified_at: 2026-12-22
description: "Arginina: nueva indicación predicha, gastroparesia (gastroparesis (disease)) (nivel de evidencia L5). En Colombia, registros sanitarios del INVIMA: al menos 20"
---

# Arginina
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

## Arginina: gastroparesia (gastroparesis (disease))
{: .text-alpha }

## Resumen en Una Frase

Arginina es un aminoácido que se utiliza en soluciones de nutrición parenteral, solo o en combinación con otros nutrientes.
El modelo TxGNN predice que podría ser efectivo para **gastroparesia (gastroparesis)**, pero no hay ensayos clínicos registrados y las **9 publicaciones** disponibles son casi todas preclínicas o un reporte de caso sin relación directa con la enfermedad en humanos.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | gastroparesia (gastroparesis (disease)) |
| Puntaje de Predicción TxGNN | 0.9942 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 19) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

<!-- review:begin co-lic-20261201y-arginina-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Indicación Original / AMINOACIDOS; COMBINACIONES; ACETILCISTEINA; EMULSIONES LIPIDAS" El texto anterior era la indicación o el ATC de un producto de varios componentes (TRAVASOL PLUS 15% LIBRE DE BISULFITO), en el que Arginina es solo uno de los componentes; los datos locales no tienen un producto propio de este fármaco con indicación. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201y-arginina-1 -->

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Arginina (traducción no oficial): «La infusión intravenosa de R-Gene ® 10 suele inducir un aumento pronunciado de la concentración plasmática de la hormona de crecimiento humana (HGH) en sujetos con función hipofisaria intacta. Este aumento suele estar disminuido o ausente en pacientes con alteración de esta función.» Texto original en inglés: "Intravenous infusion of R-Gene ® 10 often induces a pronounced rise in the plasma level of human growth hormone (HGH) in subjects with intact pituitary function. This rise is usually diminished or absent in patients with impairment of this function." ([DailyMed: R-Gene (arginine hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6accf33f-9841-4327-8923-93c42020ef12), versión del 2024-04-02; consultado el 2026-12-01). Aun así, la L-arginina es el sustrato de la óxido nítrico sintasa (NOS), que produce óxido nítrico (NO), el principal neurotransmisor inhibidor que media la relajación nitrérgica del músculo liso gástrico, del esfínter pilórico y de la acomodación gástrica.

En modelos de gastroparesia diabética se observa pérdida de neuronas mientéricas que expresan nNOS y alteración de la señalización nitrérgica (PMID 18312542, 35380456). Además, un estudio en ratones vinculó la gastroparesia inducida por glucocorticoides con la depleción de L-arginina (PMID 25057793), lo que sugiere que reponerla podría restablecer la producción de NO.

La plausibilidad es razonable, pero la evidencia es preclínica e indirecta. El NO derivado de la arginina podría relajar el píloro y mejorar el vaciamiento gástrico, pero también podría empeorar la acomodación gástrica o causar hipotensión. La dirección del efecto en humanos se desconoce, y el puntaje de 0,9942 es una predicción computacional sin validación clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Ninguno de los estudios evalúa directamente la arginina como tratamiento de la gastroparesia en personas.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [25057793](https://pubmed.ncbi.nlm.nih.gov/25057793/) | 2014 | Preclínico (ratón) | Endocrinology | Los glucocorticoides inducen gastroparesia en ratones mediante la depleción de L-arginina |
| [18312542](https://pubmed.ncbi.nlm.nih.gov/18312542/) | 2008 | Preclínico (rata) | Neurogastroenterology and Motility | Neuropatía mientérica en yeyuno de ratas diabéticas; papel de nNOS en la motilidad |
| [35380456](https://pubmed.ncbi.nlm.nih.gov/35380456/) | 2022 | Preclínico (rata) | Am J Physiol Gastrointest Liver Physiol | Relajación nitrérgica alterada en el píloro de ratas con modelo de Parkinson y gastroparesia |
| [21193530](https://pubmed.ncbi.nlm.nih.gov/21193530/) | 2011 | Preclínico (animal) | Am J Physiol Gastrointest Liver Physiol | La hiperglucemia inhibe la motilidad gástrica mediante canales KATP de los ganglios nodosos |
| [19023028](https://pubmed.ncbi.nlm.nih.gov/19023028/) | 2009 | Preclínico (perro) | Am J Physiol Gastrointest Liver Physiol | La estimulación eléctrica gástrica sincronizada mejora la acomodación mediante la vía nitrérgica |
| [18322959](https://pubmed.ncbi.nlm.nih.gov/18322959/) | 2008 | Preclínico (ratón) | World J Gastroenterol | Efectos motores gástricos de grelina y GHRP-6 en ratones diabéticos con gastroparesia |
| [31984783](https://pubmed.ncbi.nlm.nih.gov/31984783/) | 2020 | Preclínico (rata) | Am J Physiol Gastrointest Liver Physiol | La estimulación del nervio sacro aumenta la acomodación gástrica en ratas |
| [8194696](https://pubmed.ncbi.nlm.nih.gov/8194696/) | 1994 | Preclínico (rata) | Gastroenterology | Respuesta motora gástrica a la anafilaxia por proteína alimentaria en ratas |
| [33867519](https://pubmed.ncbi.nlm.nih.gov/33867519/) | 2021 | Reporte de caso | Am J Case Reports | Normalización del lactato sérico con cambios de estilo de vida en portadora de m.3243A>G; sin relación directa |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19908160 | TRAVASOL PLUS 15% LIBRE DE BISULFITO | SOLUCION INYECTABLE | AMINOACIDOS | Vigente |
| 19931121 | AMINOVEN® 15 % | SOLUCION INYECTABLE | AMINOACIDOS | Vigente |
| 19931123 | AMINOVEN 10% | SOLUCION INYECTABLE | AMINOACIDOS | Vigente |
| 19933606 | AMINOVEN INFANT 10% | SOLUCION INYECTABLE | AMINOACIDOS | Vigente |
| 20022622 | NUTRIFLEXLIPID SPECIAL | EMULSION INYECTABLE | COMBINACIONES | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lic-20261124b-arginina-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "La lista es parcial: hay al menos 20 registros sanitarios." Eliminado: advertía que la lista de registros podría ser parcial. La tabla de Información de Mercado en Colombia se genera a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) e indica cuántos registros muestra y que los datos de este informe solo incluyen parte de los registros. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-arginina-1 -->

<!-- review:begin co-lf-20261225-arginina-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Arginina los datos contienen 20 registro(s): 19 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | EMULSION INYECTABLE | 10 |
| Forma farmacéutica | SOLUCION INYECTABLE | 7 |
| Forma farmacéutica | SOLUCIÓN CONCENTRADA PARA INFUSIÓN | 2 |
| Titular del registro | LABORATORIOS BAXTER S.A. | 7 |
| Titular del registro | FRESENIUS KABI DEUTSCHLAND GMBH | 2 |
| Titular del registro | B. BRAUN MELSUNGEN A.G. | 2 |
| Titular del registro | FRESENIUS KABI AB | 2 |
| Titular del registro | B. BRAUN MELSUNGEN AG | 2 |
| Titular del registro | FRESENIUS KABIDEUTSCHLAND GMBH | 1 |
| Titular del registro | otros 3 valor(es) | 3 |
| Descripción ATC | AMINOACIDOS | 9 |
| Descripción ATC | COMBINACIONES | 8 |
| Descripción ATC | ACETILCISTEINA | 1 |
| Descripción ATC | EMULSIONES LIPIDAS | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 19 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-arginina-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en estudios preclínicos e indirectos, sin ensayos clínicos ni estudios que evalúen la arginina en gastroparesia humana. El efecto en humanos es incierto y podría ser desfavorable (hipotensión, empeoramiento de la acomodación gástrica).

**Para avanzar se necesita:**
- Estudios preclínicos que prueben directamente la suplementación con L-arginina en modelos de gastroparesia
- Datos del mecanismo de acción y de seguridad (advertencias y contraindicaciones del prospecto)
- Evaluación de la vía de administración y la formulación, ya que los productos locales son soluciones parenterales de nutrición
- Si los datos preclínicos son favorables, un ensayo exploratorio en humanos con monitoreo hemodinámico

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "La lista es parcial: hay al menos 20 registros sanitarios." | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: R-Gene (arginine hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6accf33f-9841-4327-8923-93c42020ef12) |
| 2026-12-01 | Indicación Original: «AMINOACIDOS; COMBINACIONES; ACETILCISTEI» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | description: «AMINOACIDOS» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 19 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

