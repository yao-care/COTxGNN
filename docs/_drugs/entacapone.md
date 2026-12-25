---
layout: default
title: Entacapone
parent: Solo Predicción del Modelo (L5)
nav_order: 253
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Entacapone: nueva indicación predicha, Neurodegeneración asociada a PLA2G6 (nivel de evidencia L5). Indicación original: Levodopa e inhibidor de decarboxilasa"
monitor_inn: "ENTACAPONE"
predicted_indications: ["PLA2G6-associated neurodegeneration", "Rasmussen subacute encephalitis", "myelitis", "paralysis agitans, juvenile, of Hunt", "transaldolase deficiency", "lethal infantile mitochondrial myopathy", "Lewy body dementia", "fructose-1,6-bisphosphatase deficiency", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "progressive supranuclear palsy-corticobasal syndrome"]
---

# Entacapone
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

## Entacapona: De Terapia Adyuvante con Levodopa a Neurodegeneración Asociada a PLA2G6
{: .text-alpha }

## Resumen en Una Frase

Entacapona es un inhibidor de la COMT que se usa junto con levodopa/inhibidor de la descarboxilasa; en Colombia su único registro sanitario se asocia a esa indicación original.
El modelo TxGNN predice que podría ser efectivo para la **neurodegeneración asociada a PLA2G6**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta predicción.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Levodopa e inhibidor de decarboxilasa |
| Nueva Indicación Predicha | Neurodegeneración asociada a PLA2G6 |
| Puntaje de Predicción TxGNN | 0.9976 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 6 de 7) |
| Número de Registros Sanitarios | 7 (vigentes: 6) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción detallado. Según lo conocido, la entacapona es un inhibidor periférico de la catecol-O-metiltransferasa (COMT) que prolonga la acción de la levodopa. Su utilidad está establecida como tratamiento adyuvante en la enfermedad de Parkinson.

La neurodegeneración asociada a PLA2G6 incluye la distrofia neuroaxonal infantil y la distonía-parkinsonismo relacionada con PLA2G6. Un vínculo es concebible solo para el fenotipo parkinsoniano, como tratamiento sintomático. No modificaría la enfermedad de fondo, que implica el metabolismo de fosfolípidos y la acumulación de hierro.

La predicción se basa únicamente en el modelo y no cuenta con respaldo clínico ni bibliográfico. Debe interpretarse como una hipótesis para explorar, no como una indicación validada.

### Otras predicciones del modelo

| Posición | Enfermedad | Puntaje TxGNN | Nivel | Comentario |
|---|---|---|---|---|
| 2 | Encefalitis subaguda de Rasmussen | 0.9973 | L5 | Sin relevancia mecanística establecida |
| 3 | Mielitis | 0.9963 | L5 | Sin mecanismo antiinflamatorio conocido |
| 4 | Parálisis agitante juvenil de Hunt | 0.9960 | L5 | Plausible biológicamente (déficit dopaminérgico), sin estudios |
| 7 | Demencia con cuerpos de Lewy | 0.9925 | L4 | Apoyo indirecto solo preclínico |
| 10 | Síndrome de parálisis supranuclear progresiva-corticobasal | 0.9904 | L5 | Respuesta pobre a levodopa; rationale limitado |

Las demás predicciones (deficiencia de transaldolasa, miopatía mitocondrial infantil letal, deficiencia de fructosa-1,6-bisfosfatasa, polimicrogiria perisilviana) no muestran un vínculo mecanístico plausible y carecen de evidencia.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para neurodegeneración asociada a PLA2G6.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta indicación.

<!-- review:begin co-lic-20261105-entacapone-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El único registro está cancelado, por lo que actualmente no hay presentaciones vigentes en el mercado colombiano." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-entacapone-1 -->

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20147960 | LEVOCAPONE 50/12.5/200 TABLETA RECUBIERTA. | TABLETA RECUBIERTA | LEVODOPA E INHIBIDOR DE DECARBOXILASA | Vigente |
| 20148063 | LEVOCAPONE 200/50/200 TABLETA RECUBIERTA. | TABLETA RECUBIERTA | LEVODOPA INHIBIDOR DE DECARBOXILASA E INHIBIDOR COMT | Vigente |
| 20149316 | LEVOCAPONE (100/25/200) TABLETA RECUBIERTA. | TABLETA RECUBIERTA | LEVODOPA INHIBIDOR DE DECARBOXILASA E INHIBIDOR COMT | Vigente |
| 20149322 | LEVOCAPONE 150/37.5/200 TABLETA RECUBIERTA. | TABLETA RECUBIERTA | LEVODOPA INHIBIDOR DE DECARBOXILASA E INHIBIDOR COMT | Vigente |
| 20165956 | CARLEVEN® TABLETAS RECUBIERTAS | TABLETA RECUBIERTA | LEVODOPA INHIBIDOR DE DECARBOXILASA E INHIBIDOR COMT | Vigente |

Se muestran 5 de 7 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-entacapone-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Entacapone los datos contienen 7 registro(s): 6 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 6 |
| Titular del registro | HUMAX PHARMACEUTICAL S.A. | 4 |
| Titular del registro | CLINICOS Y HOSPITALARIOS DE COLOMBIA S.A.S. | 1 |
| Titular del registro | CLINICOS Y HOSPITALARIOS DE COLOMBIA S.A.S | 1 |
| Descripción ATC | LEVODOPA INHIBIDOR DE DECARBOXILASA E INHIBIDOR COMT | 5 |
| Descripción ATC | LEVODOPA E INHIBIDOR DE DECARBOXILASA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 6 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-entacapone-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según el grafo de conocimiento, no el prospecto):** el grafo de conocimiento TxGNN (PrimeKG) asocia la entacapona con contraindicaciones en múltiples condiciones, entre ellas:
  - Neurológicas y autonómicas: atrofia multisistémica, hipotensión ortostática, síndrome de taquicardia postural ortostática, discinesia inducida por fármacos, epilepsia.
  - Psiquiátricas: trastornos psicóticos, esquizoafectivo, ansiedad, trastorno neurótico, distimia.
  - Cardiovasculares: infarto de miocardio, trombosis coronaria, paro cardíaco súbito, enfermedad de conducción cardíaca.
  - Hepáticas, renales y digestivas: enfermedad hepática, renal, de la vesícula biliar, úlcera gástrica y péptica, enfermedad diarreica.
  - Otras: glaucoma de ángulo abierto y cerrado, diabetes mellitus, cetoacidosis diabética, melanoma, hemoglobinopatías.
- **Interacciones Farmacológicas:** se identificaron 82 interacciones. Entre las de nivel **moderado** se encuentran epinefrina (incluidas las formas oftálmica y tópica), morfina (incluida la liposomal), dronabinol, opio, nabilona, metoclopramida y hierro. Otras, de nivel no clasificado, incluyen pantoprazol, omeprazol, lansoprazol, doxiciclina, metformina, atropina, lactulosa, prednisona, simvastatina y cloruro de potasio.
- **Consideraciones específicas:** en la parálisis agitante juvenil, las complicaciones motoras a largo plazo en pacientes jóvenes son una preocupación. En enfermedades mitocondriales, la posible hepatotoxicidad sería relevante.

Para advertencias y contraindicaciones del prospecto, consultar el prospecto del producto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción principal tiene un puntaje alto en TxGNN, pero no cuenta con ensayos clínicos ni literatura (nivel L5). Además, el vínculo mecanístico se limita a un posible efecto sintomático en el fenotipo parkinsoniano.

<!-- review:begin co-lic-20261105-entacapone-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el vínculo mecanístico se limita a un posible efecto sintomático en el fenotipo parkinsoniano. No hay registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-entacapone-2 -->

**Para avanzar se necesita:**
- Obtener los datos del mecanismo de acción (por ejemplo, desde DrugBank).
- Descargar y analizar el prospecto de INVIMA para completar el tamizaje de seguridad.
- Revisar la literatura sobre respuesta a levodopa en la distonía-parkinsonismo por PLA2G6.
- Evaluar, como línea con mayor sustento biológico, la demencia con cuerpos de Lewy (L4) y el parkinsonismo juvenil, antes que las demás predicciones.
- Si se avanza, diseñar estudios preclínicos o series de casos con un plan de monitoreo de seguridad (cardiovascular, hepático y psiquiátrico).
- Confirmar la situación regulatoria.

<!-- review:begin co-lic-20261125b-entacapone-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: ": la ausencia de registros vigentes condiciona cualquier ruta de acceso local" Corregido según los datos del INVIMA: el medicamento cuenta con registros sanitarios vigentes; se quitó la premisa de que no hay registros vigentes o de que habría que reactivar o volver a solicitar el registro. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125b-entacapone-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "El único registro está cancelado, por lo que actualmente no hay presentaciones vigentes en el mercado colombiano" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "No hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | Eliminado: «la ausencia de registros vigentes condiciona cualquier ruta de acceso…» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 6 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

