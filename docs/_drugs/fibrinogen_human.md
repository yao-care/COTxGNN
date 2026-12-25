---
layout: default
title: Fibrinogen Human
parent: Solo Predicción del Modelo (L5)
nav_order: 284
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-25
description: "Fibrinogen Human: nueva indicación predicha, Hemoglobinopatía (nivel de evidencia L5). Indicación original: Fibrinógeno humano"
monitor_inn: "fibrinogen human"
drugbank_id: DB09222
predicted_indications: ["hemoglobinopathy"]
---

# Fibrinogen Human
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

## Fibrinógeno Humano: De Fibrinógeno Humano (reposición de fibrinógeno) a Hemoglobinopatía
{: .text-alpha }

## Resumen en Una Frase

El fibrinógeno humano es un concentrado de factor de coagulación derivado del plasma, utilizado para reponer fibrinógeno en la hipofibrinogenemia congénita o adquirida.
El modelo TxGNN predice que podría ser efectivo para **hemoglobinopatía**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: la predicción se basa únicamente en el modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Fibrinógeno humano |
| Nueva Indicación Predicha | Hemoglobinopatía |
| Puntaje de Predicción TxGNN | 0.9912 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción registrado para este fármaco. Según la información conocida, el fibrinógeno humano es un concentrado plasmático que repone el fibrinógeno en la hipofibrinogenemia congénita o adquirida, favoreciendo la formación del coágulo.

La relación con la hemoglobinopatía es débil. Enfermedades como la drepanocitosis o la talasemia cursan con un estado de hipercoagulabilidad, hemólisis crónica y activación endotelial. Esto no respalda claramente el uso de un reponedor procoagulante, que incluso podría aumentar el riesgo trombótico en estos pacientes.

Es probable que la predicción, con una puntuación de 0.9912 del modelo TxGNN (aprendizaje profundo), refleje similitudes que el modelo aprendió entre enfermedades relacionadas (coagulación o hematología) y no evidencia biológica ni un efecto terapéutico real. Un uso de nicho, como el sangrado durante cirugía o trauma en un paciente con hemoglobinopatía, sería manejo de la coagulopatía y no tratamiento de la hemoglobinopatía. Los datos compilados no aportan evidencia para ninguno de estos escenarios.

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
| 20150730 | FIBRYGA® | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | FIBRINOGENO HUMANO | Vigente |
| 20094324 | CLOTTAFACT ® 1.5G/100ML POLVO Y DISOLVENTE PARA SOLUCION INYECTABLE | POLVO LIOFILIZADO | FIBRINOGENO HUMANO | Temp. no comerc - Vigente |
| 20059137 | TACHOSIL® | ESPONJA MEDICADA | COMBINACIONES | Perdida Fuerza Ejec |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-fibrinogen_human-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Fibrinogen Human los datos contienen 3 registro(s): 1 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO ESTERIL PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | OCTAPHARMA A.G | 1 |
| Descripción ATC | FIBRINOGENO HUMANO | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-fibrinogen_human-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificó 1 interacción de nivel **Mayor** con **carfilzomib**.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo (nivel L5), sin ensayos ni literatura. Además, el perfil protrombótico de la hemoglobinopatía plantea una posible preocupación de seguridad.

<!-- review:begin co-lic-20261125b-fibrinogen_human-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "El producto tampoco cuenta hoy con registros vigentes en Colombia." Corregido según los datos del INVIMA: el medicamento cuenta con registros sanitarios vigentes; se quitó la premisa de que no hay registros vigentes o de que habría que reactivar o volver a solicitar el registro. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125b-fibrinogen_human-1 -->

**Para avanzar se necesita:**
- Obtener datos del mecanismo de acción (consultar DrugBank).
- Obtener las advertencias y contraindicaciones del prospecto de INVIMA.
- Revisión de literatura sobre fibrinógeno y estados protrombóticos en hemoglobinopatías, con evaluación del riesgo trombótico.
- Definir si existe una hipótesis clínica concreta (p. ej., manejo de sangrado perioperatorio) distinta del tratamiento de la hemoglobinopatía.
- Aclarar la situación regulatoria.

<!-- review:begin co-lic-20261105-fibrinogen_human-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria, dado que ambos registros están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-fibrinogen_human-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "dado que ambos registros están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | Eliminado: «El producto tampoco cuenta hoy con registros vigentes en Colombia.» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

