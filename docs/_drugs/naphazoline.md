---
layout: default
title: Naphazoline
parent: Solo Predicción del Modelo (L5)
nav_order: 460
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Naphazoline: nueva indicación predicha, Hipotricosis simple del cuero cabelludo (nivel de evidencia L5). Indicación original: Nafazolina"
monitor_inn: "naphazoline"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "primary hereditary glaucoma", "hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "open-angle glaucoma", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature"]
---

# Naphazoline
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

## Nafazolina: De Indicación Oftálmica (Descongestionante Conjuntival) a Hipotricosis Simple del Cuero Cabelludo
{: .text-alpha }

## Resumen en Una Frase

Nafazolina es un vasoconstrictor oftálmico de uso tópico, registrado en Colombia como solución oftálmica y utilizado habitualmente para aliviar el enrojecimiento ocular.
El modelo TxGNN predice que podría ser efectivo para **hipotricosis simple del cuero cabelludo**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección. Se trata de una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Nafazolina (el registro sanitario no detalla una indicación más específica; el uso conocido es el alivio del enrojecimiento ocular) |
| Nueva Indicación Predicha | Hipotricosis simple del cuero cabelludo |
| Puntaje de Predicción TxGNN | 0.9983 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 17) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción detallado del fármaco. Según la información conocida, la nafazolina es un agonista adrenérgico (receptores alfa-1A, alfa-2A y alfa-2C) que produce vasoconstricción y reduce el enrojecimiento ocular al estrechar los vasos sanguíneos inflamados de la conjuntiva.

**La predicción no tiene respaldo mecanístico.** La hipotricosis simple del cuero cabelludo es un trastorno genético del folículo piloso. No existe un mecanismo plausible por el cual un vasoconstrictor tópico modifique ese defecto; en todo caso, la vasoconstricción tendería a reducir la perfusión del cuero cabelludo. El alto puntaje (0.9983) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

Otras predicciones del modelo siguen el mismo patrón. Alopecia, alopecia areata difusa e hipertricosis aparecen todas con puntajes muy altos, aunque el efecto esperado en el pelo sería opuesto (pérdida frente a exceso), lo que sugiere asociaciones inespecíficas. También figuran síndromes malformativos congénitos sin vínculo biológico alguno con el fármaco.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal.

Para la predicción de glaucoma de ángulo abierto (rank 8) existe una publicación vinculada (PMID [1295525](https://pubmed.ncbi.nlm.nih.gov/1295525/), 1992, *Australian and New Zealand Journal of Ophthalmology*). Estudia corticosteroides tópicos y sinequias anteriores periféricas tras trabeculoplastia láser, **no evalúa nafazolina**, por lo que no constituye evidencia directa.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19907773 | OFTALMOTRISOL®SOLUCION OFTALMICA | SOLUCION OFTALMICA | NAFAZOLINA | Vigente |
| 19912760 | ALBASOL ® LIQUIFILM ® SOLUCION OFTALMICA | SOLUCION OFTALMICA | NAFAZOLINA | Vigente |
| 19985533 | NAZIL OFTENO® | SOLUCION OFTALMICA | NAFAZOLINA | Vigente |
| 20032237 | LUZ ZUL SOLUCION OFTALMICA | SOLUCION OFTALMICA | NAFAZOLINA | Vigente |
| 20075424 | NAFVISION® | SOLUCION OFTALMICA | NAFAZOLINA | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

<!-- review:begin co-lic-20261105-naphazoline-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "Los 8 registros sanitarios están cancelados; no hay productos vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-naphazoline-1 -->

<!-- review:begin co-lic-20261124b-naphazoline-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "*(Se muestran los 5 principales de 8 registros.)*" Eliminado: describía la tabla de registros anterior (número de filas, un solo titular o fabricante, o registros que no se mostraban), reemplazada por la tabla generada a partir de los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23). Los registros, titulares y estados actuales están en la tabla de Información de Mercado en Colombia y en el Resumen rápido. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261124b-naphazoline-1 -->

---

<!-- review:begin co-lf-20261225-naphazoline-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Naphazoline los datos contienen 20 registro(s): 17 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION OFTALMICA | 17 |
| Titular del registro | LABORATORIOS INCOBRA S.A. | 2 |
| Titular del registro | LABORATORIOS SOPHIA S.A. DE C.V. | 2 |
| Titular del registro | ABBVIEINC.. 1N. WAUKEGANRD..NORTH CHICAGO.ILLINOIS6006. ESTADOS UNIDOS. | 1 |
| Titular del registro | LUZ ZUL S.A.S. | 1 |
| Titular del registro | VITALIS S.A.C.I. | 1 |
| Titular del registro | PROCAPS S.A. | 1 |
| Titular del registro | otros 9 valor(es) | 9 |
| Descripción ATC | NAFAZOLINA | 15 |
| Descripción ATC | NAFAZOLINA COMBINACIONES | 1 |
| Descripción ATC | CROMOGLICICO ACIDO COMBINACIONES | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 17 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-naphazoline-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones o condiciones de riesgo según el grafo de conocimiento** (no provienen del prospecto): hipertensión, hiperglucemia, diabetes mellitus, cetoacidosis diabética, glaucoma de ángulo cerrado, enfermedad cardiovascular, enfermedad cardíaca, hipertiroidismo, enfermedad de Graves, tirotoxicosis, infecciones oculares y conjuntivitis.
- **Perfil farmacológico**: actúa sobre los receptores adrenérgicos alfa-1A, alfa-2A y alfa-2C humanos. Estos datos describen sus dianas, no interacciones con otros fármacos.
- **Relevancia para las indicaciones predichas**: los simpaticomiméticos oftálmicos pueden afectar el tamaño pupilar y la dinámica del humor acuoso, y los productos con nafazolina llevan advertencias en glaucoma de ángulo cerrado. Para las predicciones de glaucoma esto representa una preocupación de seguridad, no una justificación terapéutica.

No se dispone de las advertencias y contraindicaciones del prospecto; consultar el prospecto para información de seguridad completa.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo (L5), sin ensayos ni literatura, y carece de plausibilidad biológica. Además, existen alertas de seguridad en patologías oculares y cardiovasculares.

<!-- review:begin co-lic-20261105-naphazoline-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, no hay productos vigentes en Colombia y existen alertas de seguridad en patologías oculares y cardiovasculares." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-naphazoline-2 -->

**Para avanzar se necesita:**
- Una hipótesis mecanística creíble que vincule la vasoconstricción alfa-adrenérgica con el ciclo del folículo piloso (hoy inexistente)
- Datos preclínicos (modelos foliculares in vitro o in vivo) antes de plantear cualquier estudio clínico
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones), que sigue pendiente
- Completar los datos del mecanismo de acción desde DrugBank
- Evaluar la viabilidad regulatoria y de vía de administración, dado que el medicamento está comercializado con licencias vigentes y la única forma farmacéutica es oftálmica
- Considerar priorizar otros candidatos o indicaciones con mayor plausibilidad biológica

<!-- review:begin co-lic-20261112-naphazoline-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "8 licencias vigentes" Corregido: el número de registros sanitarios escrito en el texto no coincidía con los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23); el texto ya no indica una cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261112-naphazoline-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Eliminado: "Los 8 registros sanitarios están cancelados; no hay productos vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "no hay productos vigentes en Colombia y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Número de registros sanitarios corregido (sin cifra fija; ver Resumen rápido) | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Eliminado: "(Se muestran los 5 principales de 8 registros.)" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 17 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

