---
layout: default
title: Topiramate
parent: Solo Predicción del Modelo (L5)
nav_order: 631
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-23
description: "Topiramate: nueva indicación predicha, Neoplasia del nervio trigémino (nivel de evidencia L5). Indicación original: Topiramato"
monitor_inn: "Topiramate"
predicted_indications: ["trigeminal nerve neoplasm"]
---

# Topiramate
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

## Topiramato: De Indicación Registrada (Topiramato) a Neoplasia del Nervio Trigémino
{: .text-alpha }

## Resumen en Una Frase

Topiramato es un fármaco antiepiléptico de amplio espectro; el registro sanitario de TOPAMAC® 100 mg tabletas en Colombia figura solo con el nombre del principio activo, sin una indicación detallada.
El modelo TxGNN predice que podría ser efectivo para **neoplasia del nervio trigémino** (puntaje 0.9970), pero para esta predicción **no se encontraron ensayos clínicos ni publicaciones**; se trata únicamente de una predicción del modelo.
Entre las demás predicciones, las que tienen más respaldo son subtipos de epilepsia (por ejemplo, convulsiones inducidas por el pensamiento), que se comentan más abajo.

<!-- review:begin co-lic-20261125b-topiramate-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "su único registro sanitario en Colombia (TOPAMAC® 100 mg tabletas) figura" Corregido según los datos del INVIMA: topiramato tiene más de un registro sanitario en Colombia, no uno solo. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125b-topiramate-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Topiramato (el registro no detalla la indicación; el fármaco se usa en epilepsia) |
| Nueva Indicación Predicha | Neoplasia del nervio trigémino |
| Puntaje de Predicción TxGNN | 0.9970 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 7 de 9) |
| Número de Registros Sanitarios | 9 (vigentes: 7) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Topiramate (traducción no oficial): «Se desconocen los mecanismos precisos por los cuales el topiramato ejerce sus efectos anticonvulsivos y preventivos de la migraña; sin embargo, los estudios preclínicos han revelado cuatro propiedades que podrían contribuir a la eficacia del topiramato en la epilepsia y en el tratamiento preventivo de la migraña.» Texto original en inglés: "The precise mechanisms by which topiramate exerts its anticonvulsant and preventive migraine effects are unknown; however, preclinical studies have revealed four properties that may contribute to topiramate's efficacy for epilepsy and the preventive treatment of migraine." ([DailyMed: Trokendi Xr (topiramate) prescribing information, Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc7957e-a3e5-46bb-aa66-f3250f872f5e), versión del 2026-10-05; consultado el 2026-11-19). Según la información farmacológica conocida, topiramato bloquea los canales de sodio dependientes de voltaje, potencia la actividad GABA-A, antagoniza receptores glutamatérgicos AMPA/kainato e inhibe la anhidrasa carbónica. Los datos compilados confirman su interacción con las isoformas CA1, CA4, CA7 y CA12.

Estos mecanismos explican su eficacia antiepiléptica, pero **no corresponden a un mecanismo antineoplásico establecido**. Cualquier vínculo con una neoplasia del nervio trigémino sería, como mucho, sintomático (por ejemplo, alivio de dolor de tipo neuralgia del trigémino) y no dirigido contra el tumor. El puntaje alto de TxGNN (0.9970) proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica.

### Otras predicciones evaluadas

Los datos incluyen otras indicaciones predichas, casi todas epilepsias reflejas, donde el vínculo mecanístico sí es plausible:

| Indicación predicha | Puntaje TxGNN | Nivel | Observación |
|------|------|------|------|

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para neoplasia del nervio trigémino (ni para ninguna de las otras indicaciones predichas).

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para neoplasia del nervio trigémino.

A modo de referencia, la indicación predicha con mayor respaldo bibliográfico (convulsiones inducidas por el pensamiento) cuenta con las siguientes publicaciones relevantes, todas sobre epilepsia en general y no específicas del subtipo:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31642054](https://pubmed.ncbi.nlm.nih.gov/31642054/) | 2019 | Revisión sistemática (Cochrane) | Cochrane Database Syst Rev | Topiramato como terapia adicional en epilepsia focal resistente a fármacos |
| [24570033](https://pubmed.ncbi.nlm.nih.gov/24570033/) | 2014 | Revisión sistemática (Cochrane) | Cochrane Database Syst Rev | Topiramato adicional en epilepsia parcial resistente |
| [18646072](https://pubmed.ncbi.nlm.nih.gov/18646072/) | 2008 | Revisión sistemática (Cochrane) | Cochrane Database Syst Rev | Topiramato adicional en epilepsia parcial resistente |
| [12137625](https://pubmed.ncbi.nlm.nih.gov/12137625/) | 2002 | Revisión sistemática (Cochrane) | Cochrane Database Syst Rev | Topiramato adicional en epilepsia parcial resistente |
| [10796787](https://pubmed.ncbi.nlm.nih.gov/10796787/) | 2000 | Revisión sistemática (Cochrane) | Cochrane Database Syst Rev | Resumen de la evidencia inicial de topiramato adicional |
| [39854828](https://pubmed.ncbi.nlm.nih.gov/39854828/) | 2025 | Revisión/Consenso | Epilepsy Behav | Medicamentos antiepilépticos en síndrome de Lennox-Gastaut; topiramato está aprobado por la FDA |
| [9706735](https://pubmed.ncbi.nlm.nih.gov/9706735/) | 1998 | Revisión | Can J Neurol Sci | Seguridad y tolerabilidad de topiramato en siete estudios doble ciego |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19926868 | TOPAMAC® SPRINKLE 15 MG | CAPSULA DURA | TOPIRAMATO | Vigente |
| 20005150 | TOPICTAL® 25 MG | TABLETA RECUBIERTA | TOPIRAMATO | Vigente |
| 20005151 | TOPICTAL® 50 MG | TABLETA RECUBIERTA | TOPIRAMATO | Vigente |
| 20005152 | TOPICTAL® 100 MG | TABLETA RECUBIERTA | TOPIRAMATO | Vigente |
| 20202318 | TOMZY ® 25MG TABLETA RECUBIERTA | TABLETA RECUBIERTA | TOPIRAMATO | Vigente |

Se muestran 5 de 9 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Conviene verificar si existen otros productos de topiramato (por ejemplo, genéricos) con registro vigente.

<!-- review:begin co-lic-20261105-topiramate-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El único registro encontrado (Janssen Cilag S.A.) está cancelado, por lo que no hay registro vigente en los datos compilados. Conviene verificar si existen otros productos de topiramato (por ejemplo, genéricos) con registro vigente." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-topiramate-1 -->

---

<!-- review:begin co-lf-20261225-topiramate-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Topiramate los datos contienen 9 registro(s): 7 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA RECUBIERTA | 4 |
| Forma farmacéutica | CAPSULA DURA | 1 |
| Forma farmacéutica | TABLETA | 1 |
| Forma farmacéutica | TABLETA CUBIERTA CON PELICULA | 1 |
| Titular del registro | JANSSEN CILAG S.A. | 3 |
| Titular del registro | MONTE VERDE S.A. | 3 |
| Titular del registro | LABORATORIOS LA SANTÉ S.A. | 1 |
| Descripción ATC | TOPIRAMATO | 7 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 7 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-topiramate-1 -->

## Consideraciones de Seguridad

- **Interacciones farmacológicas / farmacología de dianas:** topiramato interactúa con las anhidrasas carbónicas 1, 4, 7 y 12 (4 interacciones registradas, sin nivel de severidad asignado).
- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** trastorno de ansiedad, trastorno neurótico, trastorno distímico, enfermedad renal, piouréter, enfermedad hepática, enfermedad de la vesícula biliar, enfermedad diarreica, hipertensión ocular, nefrolitiasis (incluida la susceptibilidad asociada a SLC26A1), nefropatía aguda por uratos, trastorno acidótico, acidosis metabólica, trastorno amnésico y amnesia retrógrada.
- **Señales de la literatura:** se describen exacerbación psicótica, episodio maníaco, complicaciones durante el embarazo y reacciones adversas en niños.

Para advertencias y contraindicaciones oficiales, consultar el prospecto aprobado, ya que no se dispone de esa información en los datos compilados.

---

## Conclusión y Próximos Pasos

**Decisión: Hold** (para neoplasia del nervio trigémino)

**Justificación:**
- La predicción es solo del modelo (L5): no hay ensayos ni literatura, y topiramato no tiene un mecanismo antineoplásico conocido.
- Si se desea avanzar con topiramato, las indicaciones con mejor soporte son subtipos de epilepsia (convulsiones inducidas por el pensamiento, epilepsia visual); sin embargo, la evidencia es indirecta y proviene de la epilepsia en general, un uso que ya es conocido del fármaco, por lo que aportan poco valor de reposicionamiento. Se consideran preguntas de investigación.

<!-- review:begin co-lic-20261105-topiramate-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción es solo del modelo (L5): no hay ensayos ni literatura, y topiramato no tiene un mecanismo antineoplásico conocido. Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-topiramate-2 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción desde DrugBank y análisis del vínculo mecanístico.
- Descargar y analizar el prospecto de INVIMA (advertencias y contraindicaciones), que constituye una brecha bloqueante para el tamizaje de seguridad.
- Verificar el estado de otros registros de topiramato en Colombia.
- Para neoplasia del nervio trigémino: revisión de literatura dirigida y evidencia preclínica antes de cualquier consideración clínica.
- Para los subtipos de epilepsia refleja: series de casos o estudios específicos de cada subtipo.
- Evaluar las contraindicaciones del grafo de conocimiento (enfermedad renal, litiasis, acidosis metabólica, enfermedad hepática) frente a la población objetivo.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "El único registro encontrado (Janssen Cilag S.A.) está cancelado, por lo que no hay registro vigente en los datos compilados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Trokendi Xr (topiramate) prescribing information, Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc7957e-a3e5-46bb-aa66-f3250f872f5e) |
| 2026-11-25 | «su único registro sanitario en Colombia (TOPAMAC® 100 mg tabletas)…» → «el registro sanitario de TOPAMAC® 100 mg tabletas en Colombia figura» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 7 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

