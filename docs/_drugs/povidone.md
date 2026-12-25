---
layout: default
title: Povidone
parent: Solo Predicción del Modelo (L5)
nav_order: 525
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Povidone: nueva indicación predicha, Eritrodermia ictiosiforme congénita (nivel de evidencia L5). Indicación original: Atorvastatina y ezetimibe"
monitor_inn: "povidone"
predicted_indications: ["congenital ichthyosiform erythroderma"]
---

# Povidone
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

## Povidona: De Atorvastatina y Ezetimibe a Eritrodermia Ictiosiforme Congénita
{: .text-alpha }

## Resumen en Una Frase

Povidona figura en el registro sanitario de Colombia dentro del producto COLMIBE® 40/10 tabletas (atorvastatina y ezetimibe), donde en realidad actúa como excipiente y no como principio activo. El modelo TxGNN predice que podría ser efectivo para **eritrodermia ictiosiforme congénita**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; la predicción se apoya únicamente en el modelo computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Atorvastatina y ezetimibe |
| Nueva Indicación Predicha | Eritrodermia ictiosiforme congénita |
| Puntaje de Predicción TxGNN | 0.9911 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción. Según la información conocida, la povidona es un polímero sintético que se usa principalmente como excipiente y aglutinante; en su forma de povidona yodada se emplea como antiséptico tópico. La indicación original que consta en el registro (atorvastatina y ezetimibe) corresponde a un producto combinado en el que la povidona no es el principio activo.

No se pudo establecer un vínculo mecanístico validado entre la povidona y la eritrodermia ictiosiforme congénita. El único respaldo es el puntaje alto del modelo TxGNN (aprendizaje profundo) (0.9911), que puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica, y es una inferencia computacional sin corroboración clínica.

Una conexión posible, pero puramente especulativa, sería el efecto emoliente, formador de película y retenedor de humedad sobre piel hiperqueratósica. Ninguna evidencia recuperada respalda esta hipótesis, y además no actuaría sobre el defecto genético de fondo (mutaciones en genes como TGM1, ALOXE3, ALOX12B o NIPAL4, que afectan la barrera epidérmica y el metabolismo lipídico). La compatibilidad de vías de administración tampoco ha sido evaluada: el único producto registrado es oral (tableta).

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
| 20249624 | COLMIBE® 40/10 TABLETAS | TABLETA | ATORVASTATINA Y EZETIMIBE | Vigente |
| 20258933 | HETOPIR® 801 MG TABLETA RECUBIERTAS | TABLETA RECUBIERTA | PIRFENIDONA | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-povidone-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Povidone los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 1 |
| Forma farmacéutica | TABLETA RECUBIERTA | 1 |
| Titular del registro | FARMACEUTICA PARAGUAYA S.A. | 1 |
| Titular del registro | HETERO LABS LIMITED | 1 |
| Descripción ATC | ATORVASTATINA Y EZETIMIBE | 1 |
| Descripción ATC | PIRFENIDONA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-povidone-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento** (relaciones fármaco-enfermedad del modelo, no texto de prospecto): epilepsia, enfermedad hepática, enfermedad de la vesícula biliar, insuficiencia respiratoria, disociación auriculoventricular, bloqueo auriculoventricular y bloqueo cardíaco (término obsoleto).

Para advertencias, contraindicaciones oficiales e interacciones farmacológicas, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el puntaje del modelo, sin ensayos clínicos ni literatura, y no existe un vínculo mecanístico validado.

<!-- review:begin co-lic-20261105-povidone-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa solo en el puntaje del modelo, sin ensayos clínicos ni literatura, y no existe un vínculo mecanístico validado. Además, la povidona consta en el registro como excipiente de un producto combinado cuyo único registro sanitario está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-povidone-1 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones), indispensable para el tamizaje de seguridad
- Consultar datos del mecanismo de acción en DrugBank
- Aclarar si la hipótesis se refiere a povidona como compuesto activo (p. ej., povidona yodada tópica) o como excipiente
- Realizar una búsqueda sistemática de literatura y ensayos sobre povidona en ictiosis
- Evaluar la compatibilidad de vías de administración (oral frente a tópica) con la nueva indicación
- Aportar estudios preclínicos o de mecanismo que justifiquen un vínculo biológico con las vías genéticas de la enfermedad

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, la povidona consta en el registro como excipiente de un producto combinado cuyo único registro sanitario está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

