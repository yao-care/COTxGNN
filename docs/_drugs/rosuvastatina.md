---
layout: default
title: Rosuvastatina
parent: Solo Predicción del Modelo (L5)
nav_order: 736
evidence_level: L5
indication_count: 6
drugbank_id: DB01098
monitor_inn: "Rosuvastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "brain stem infarction", "HIV infectious disease", "hypoalphalipoproteinemia", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "ABri amyloidosis"]
last_modified_at: 2026-12-22
description: "Rosuvastatina: nueva indicación predicha, Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) (nivel de evidencia L5)."
---

# Rosuvastatina
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Rosuvastatina: Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)
{: .text-alpha }

## Resumen en Una Frase

Rosuvastatina es un medicamento hipolipemiante de la clase de las estatinas. El modelo TxGNN predice que podría ser útil para la **deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency)**. Por ahora no hay **ningún ensayo clínico ni publicación** que respalde esta dirección, así que se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | ROSUVASTATINA; ROSUVASTATINA Y EZETIMIBA |
| Nueva Indicación Predicha | Deficiencia de la proteína de transferencia de ésteres de colesterol (cholesterol-ester transfer protein deficiency) |
| Puntaje de Predicción TxGNN | 0.9954 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 17) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Rosuvastatina (traducción no oficial): «CRESTOR es un inhibidor de la HMG‑CoA reductasa, la enzima limitante de la velocidad que convierte la 3‑hidroxi‑3‑metilglutaril coenzima A en mevalonato, un precursor del colesterol.» Texto original en inglés: "CRESTOR is an inhibitor of HMG‑CoA reductase, the rate-limiting enzyme that converts 3‑hydroxy‑3‑methylglutaryl coenzyme A to mevalonate, a precursor of cholesterol." ([DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee), versión del 2026-09-23; consultado el 2026-12-21). Según el conocimiento general de la clase, rosuvastatina reduce el colesterol LDL al inhibir la enzima HMG-CoA reductasa, que participa en la síntesis hepática de colesterol.

La deficiencia de la proteína de transferencia de ésteres de colesterol (CETP) es un trastorno del metabolismo de las lipoproteínas, caracterizado por niveles altos de colesterol HDL. Por eso existe un vínculo plausible a nivel de la vía de los lípidos entre el fármaco y esta condición.

Ese vínculo es solo una hipótesis. La puntuación del modelo es una predicción sin respaldo de ensayos ni de literatura. Tampoco está establecido que, en esta condición, bajar el colesterol LDL sea una necesidad clínica. La compatibilidad de la vía de administración y la similitud con el uso original no se han evaluado.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19942772 | CRESTOR® 10 MG | TABLETA CUBIERTA CON PELICULA | ROSUVASTATINA | Vigente |
| 19985046 | CARDIOMAX® 20MG TABLETAS RECUBIERTAS | TABLETA SUBLINGUAL | ROSUVASTATINA | Vigente |
| 19987776 | CRESTOR® 40 MG | TABLETA RECUBIERTA | ROSUVASTATINA | Vigente |
| 19991863 | ROSUVASTATINA10 MG | TABLETA RECUBIERTA | ROSUVASTATINA | Vigente |
| 19991912 | REX® 10 MG TABLETAS | TABLETA CUBIERTA CON PELICULA | ROSUVASTATINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

Rosuvastatina se encuentra comercializada en Colombia, con registros sanitarios vigentes de productos de un solo principio activo. Las presentaciones registradas son tabletas (recubiertas, cubiertas con película y sublinguales) y cápsulas blandas. La lista de registros sanitarios es parcial. El detalle de cada registro se presenta en la tabla de registros del sitio.

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni publicaciones que estudien rosuvastatina en la deficiencia de CETP, por lo que el nivel de evidencia es L5. La puntuación alta del modelo no basta por sí sola para avanzar, y no está claro que reducir el colesterol LDL aporte un beneficio en esta condición.

**Para avanzar se necesita:**
- Datos del mecanismo de acción del fármaco y un análisis mecanístico específico para esta condición.
- Estudios preclínicos o de mecanismo que muestren un posible efecto en la deficiencia de CETP.
- Definir la necesidad clínica real de reducir el colesterol LDL en esta población.
- Información de seguridad completa del prospecto (advertencias, contraindicaciones e interacciones).
- Evaluar la compatibilidad de la vía de administración y la similitud con el uso original.

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee) |
| 2026-12-21 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

