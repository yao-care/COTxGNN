---
layout: default
title: Rasburicase
parent: Solo Predicción del Modelo (L5)
nav_order: 551
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Rasburicase: nueva indicación predicha, Hipouricemia renal (nivel de evidencia L5). Indicación original: RASBURICASA"
monitor_inn: "rasburicase"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "hepatic porphyria", "idiopathic copper-associated cirrhosis", "early-onset familial noncirrhotic portal hypertension", "primitive portal vein thrombosis", "hepatopulmonary syndrome", "hepatoportal sclerosis", "renal tubular acidosis", "disorder of phenylalanine metabolism"]
---

# Rasburicase
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **10** 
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

## Rasburicasa: De Rasburicasa (indicación sin detallar) a Hipouricemia Renal
{: .text-alpha }

## Resumen en Una Frase

Rasburicasa es una enzima urato oxidasa recombinante, registrada en Colombia bajo el nombre FASTURTEC®, cuyo texto de indicación aprobada solo consigna "RASBURICASA".
El modelo TxGNN predice que podría ser efectivo para **hipouricemia renal**, pero actualmente no hay **ningún ensayo clínico** ni **publicación** que respalde esta dirección, y el análisis mecanístico sugiere que la predicción es contraproducente.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | RASBURICASA (el registro no detalla la indicación clínica) |
| Nueva Indicación Predicha | Hipouricemia renal |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Rasburicase (traducción no oficial): «En los seres humanos, el ácido úrico es el paso final de la vía catabólica de las purinas. La rasburicasa cataliza la oxidación enzimática del ácido úrico, poco soluble, a un metabolito inactivo y más soluble (alantoína).» Texto original en inglés: "In humans, uric acid is the final step in the catabolic pathway of purines. Rasburicase catalyzes enzymatic oxidation of poorly soluble uric acid into an inactive and more soluble metabolite (allantoin)." ([DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922), versión del 2026-07-30; consultado el 2026-11-19). Según la información conocida, la rasburicasa es una urato oxidasa recombinante que convierte el ácido úrico en alantoína, lo que reduce el nivel de urato en sangre. Se usa en situaciones de hiperuricemia aguda.

En el caso de la hipouricemia renal, la relación con la indicación original es **inversa**. Esta condición se caracteriza por niveles anormalmente bajos de ácido úrico en suero (por ejemplo, por pérdida de función de URAT1 o GLUT9). Reducir aún más el urato sería mecanísticamente contraproducente y podría empeorar el fenotipo.

Por lo tanto, el puntaje alto del modelo (TxGNN, aprendizaje profundo) puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas con el urato, y no una justificación terapéutica real. Esta predicción no debe interpretarse como una señal de eficacia.

### Otras predicciones del modelo

Las demás predicciones de mayor puntaje también tienen nivel de evidencia L5 y recomendación Hold:

| Enfermedad predicha | Puntaje TxGNN | Comentario sobre el mecanismo |
|------|------|------|
| Deficiencia parcial de hipoxantina-guanina fosforribosiltransferasa | 0.9997 | Plausible solo en crisis hiperuricémicas agudas; el manejo crónico usa inhibidores de xantina oxidasa |
| Porfiria hepática | 0.9997 | Sin vínculo mecanístico claro; la puntuación proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes aprendidas entre enfermedades relacionadas, no evidencia biológica |
| Cirrosis idiopática asociada a cobre | 0.9997 | Sin vínculo identificado |
| Hipertensión portal familiar no cirrótica de inicio temprano | 0.9997 | Sin mecanismo plausible |
| Trombosis primitiva de la vena porta | 0.9997 | Sin actividad antitrombótica conocida |
| Síndrome hepatopulmonar | 0.9997 | Sin vía conocida |
| Esclerosis hepatoportal | 0.9997 | Sin vínculo mecanístico |
| Acidosis tubular renal | 0.9985 | Conexión tangencial no respaldada |
| Trastorno del metabolismo de la fenilalanina | 0.9983 | Sin actividad sobre esta vía |

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin co-lic-20261105-rasburicase-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El producto fue fabricado por Sanofi-Aventis de Colombia S.A. y su registro está cancelado, por lo que actualmente no hay presentaciones vigentes en el mercado colombiano." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-rasburicase-1 -->

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20060952 | FASTURTEC®1.5 MG / ML | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | RASBURICASA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-rasburicase-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Rasburicase los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | SANOFI-AVENTIS DE COLOMBIA S.A. | 1 |
| Descripción ATC | RASBURICASA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-rasburicase-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 13 interacciones en la consulta realizada.
  - **Mayores**: prilocaína y ácido nitroso.
  - **Moderadas**: anestésicos locales (tetracaína tópica y oftálmica, lidocaína tópica y oftálmica, benzocaína, cocaína tópica y nasal, proparacaína, oxibuprocaína, cinchocaína) e idelalisib.
- **Consideración adicional (del análisis mecanístico)**: se señala que la rasburicasa está contraindicada en deficiencia de G6PD y que es una enzima intravenosa inmunogénica. Este punto debe verificarse con el prospecto oficial.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción carece de ensayos clínicos y literatura (nivel L5), y el mecanismo de acción de la rasburicasa (reducir el ácido úrico) va en contra de lo que requeriría la hipouricemia renal.

<!-- review:begin co-lic-20261105-rasburicase-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción carece de ensayos clínicos y literatura (nivel L5), y el mecanismo de acción de la rasburicasa (reducir el ácido úrico) va en contra de lo que requeriría la hipouricemia renal. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-rasburicase-2 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción confirmados desde fuentes oficiales.
- Prospecto oficial con advertencias y contraindicaciones, que no está disponible y es un vacío bloqueante para el cribado de seguridad.
- Evaluación de si alguna otra predicción (por ejemplo, crisis hiperuricémicas agudas en la deficiencia parcial de HPRT) tiene un fundamento clínico más coherente.
- Revisión del estado regulatorio en Colombia.
- Evidencia preclínica o clínica que justifique cualquier nueva indicación antes de reconsiderar la decisión.

<!-- review:begin co-lic-20261105-rasburicase-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Revisión del estado regulatorio en Colombia, dado que el registro está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-rasburicase-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "El producto fue fabricado por Sanofi-Aventis de Colombia S.A. y su registro está cancelado, por lo que actualmente no hay presentaciones vig" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el registro está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

