---
layout: default
title: Tropicamida
parent: Solo Predicción del Modelo (L5)
nav_order: 849
evidence_level: L5
indication_count: 3
drugbank_id: DB00809
monitor_inn: "Tropicamide"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome"]
last_modified_at: 2026-12-22
description: "Tropicamida: nueva indicación predicha, Síndrome de la cauda equina (cauda equina syndrome) (nivel de evidencia L5). Indicación original: TROPICAMIDA COMBINACIONES"
---

# Tropicamida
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

## Tropicamida: Síndrome de la cauda equina (cauda equina syndrome)
{: .text-alpha }

## Resumen en Una Frase

Tropicamida es un antagonista muscarínico de uso oftálmico, empleado como midriático y cicloplégico de acción corta.
El modelo TxGNN predice que podría ser efectivo para el **síndrome de la cauda equina (cauda equina syndrome)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; es una predicción basada solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | TROPICAMIDA COMBINACIONES; FENILEFRINA COMBINACIONES |
| Nueva Indicación Predicha | Síndrome de la cauda equina (cauda equina syndrome) |
| Puntaje de Predicción TxGNN | 0.9953 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 4) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tropicamida (traducción no oficial): «Esta preparación anticolinérgica bloquea las respuestas del músculo esfínter del iris y del músculo ciliar a la estimulación colinérgica, lo que dilata la pupila (midriasis). La preparación más concentrada (1%) también paraliza la acomodación.» Texto original en inglés: "This anticholinergic preparation blocks the responses of the sphincter muscle of the iris and the ciliary muscle to cholinergic stimulation, dilating the pupil (mydriasis). The stronger preparation (1%) also paralyzes accommodation." ([DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d), versión del 2023-02-15; consultado el 2026-12-21). Según la información conocida, la tropicamida es un antagonista muscarínico (anticolinérgico), formulado como solución oftálmica para dilatación pupilar y cicloplejía.

El síndrome de la cauda equina es una emergencia neurológica compresiva que requiere descompresión quirúrgica. Un anticolinérgico podría, a lo sumo, influir de forma indirecta en síntomas secundarios como la hiperactividad del detrusor vesical. Además, la formulación oftálmica tópica limita la exposición sistémica, por lo que no existe un vínculo terapéutico directo sustentado por los datos.

La puntuación alta (0,9953) probablemente refleja la cercanía en la red del modelo con la disfunción vesical, y no una relación terapéutica comprobada. Por ello, la predicción debe tratarse con mucha cautela.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19978455 | TROPIFEN® | SOLUCION OFTALMICA | TROPICAMIDA COMBINACIONES | Vigente |
| 20069775 | T-P OFTENO | SOLUCION OFTALMICA | TROPICAMIDA COMBINACIONES | Vigente |
| 20140008 | BIOGLOZYL® SOLUCIONOFTALMICA | SOLUCION OFTALMICA | TROPICAMIDA COMBINACIONES | Vigente |
| 20215215 | FOTORRETIN® SOLUCIÓN OFTÁLMICA ESTÉRIL | SOLUCION OFTALMICA | FENILEFRINA COMBINACIONES | Vigente |
| 19950677 | FOTORRETIN ® SOLUCIÓN OFTÁLMICA | SOLUCION OFTALMICA | FENILEFRINA COMBINACIONES | Temp. no comerc - Vigente |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-tropicamida-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Tropicamida los datos contienen 5 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION OFTALMICA | 4 |
| Titular del registro | PHARMA MEDICS S.A.S | 1 |
| Titular del registro | LABORATORIOS SOPHIA S.A. DE C.V. | 1 |
| Titular del registro | SOFAR PRODUCTOS LTDA | 1 |
| Titular del registro | MEGALABS COLOMBIA S.A.S | 1 |
| Descripción ATC | TROPICAMIDA COMBINACIONES | 3 |
| Descripción ATC | FENILEFRINA COMBINACIONES | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-tropicamida-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el modelo, sin ensayos ni publicaciones sobre esta enfermedad, y no hay un mecanismo plausible directo. Además, la formulación disponible es exclusivamente oftálmica, con exposición sistémica mínima.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del fármaco
- Estudios preclínicos o clínicos que evalúen directamente el síndrome de la cauda equina
- Información de seguridad del prospecto (advertencias y contraindicaciones)
- Evaluación de la viabilidad de una vía de administración sistémica o alternativa, dado que solo existe la formulación oftálmica

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

