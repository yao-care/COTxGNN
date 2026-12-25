---
layout: default
title: Tapentadol
parent: Solo Predicción del Modelo (L5)
nav_order: 606
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-25
description: "Tapentadol: nueva indicación predicha, Trastorno de migraña (migraine disorder) (nivel de evidencia L5). Indicación original: Tapentadol"
monitor_inn: "tapentadol"
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
---

# Tapentadol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **2** 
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

## Tapentadol: De Tapentadol (indicación no detallada en el registro) a Trastorno de Migraña
{: .text-alpha }

## Resumen en Una Frase

Tapentadol es un analgésico opioide de acción central, comercializado en Colombia como PALEXIS® RETARD en tabletas de liberación prolongada.
El modelo TxGNN predice que podría ser efectivo para **trastorno de migraña**, pero **no hay ensayos clínicos** y solo **2 publicaciones** (asociadas a una predicción secundaria) que no demuestran eficacia.
La predicción se basa únicamente en el modelo computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Tapentadol (el registro sanitario no detalla una indicación específica) |
| Nueva Indicación Predicha | Trastorno de migraña (migraine disorder) |
| Puntaje de Predicción TxGNN | 0.9967 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 8 de 9) |
| Número de Registros Sanitarios | 9 (vigentes: 8) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tapentadol (traducción no oficial): «El tapentadol es un analgésico sintético de acción central. Se desconoce el mecanismo de acción exacto. Aunque la relevancia clínica no está clara, los estudios preclínicos han demostrado que el tapentadol es un agonista del receptor opioide mu (MOR) y un inhibidor de la recaptación de noradrenalina (NRI).» Texto original en inglés: "Tapentadol is a centrally-acting synthetic analgesic. The exact mechanism of action is unknown. Although the clinical relevance is unclear, preclinical studies have shown that tapentadol is a mu-opioid receptor (MOR) agonist and a norepinephrine reuptake inhibitor (NRI)." ([DailyMed: Nucynta (tapentadol hydrochloride) prescribing information, Collegium Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=80938c30-9fe3-4c7d-9d9c-5476638cfb2d), versión del 2025-12-30; consultado el 2026-11-19). Según el conocimiento farmacológico general, tapentadol es un agonista del receptor opioide mu y un inhibidor de la recaptación de noradrenalina. Su eficacia se ha establecido en dolor, y mecanísticamente podría relacionarse con la migraña mediante la modulación central del dolor.

Sin embargo, este vínculo es solo teórico. Los opioides generalmente **no se recomiendan** para la migraña por el riesgo de cefalea por sobreuso de medicación, cronificación y su menor eficacia frente a triptanes, gepantes y AINE. El puntaje alto de TxGNN (0.9967) es una predicción computacional que no cuenta con respaldo clínico.

Las otras predicciones del modelo (migraña con aura del tronco encefálico y susceptibilidad a migraña con o sin aura) siguen el mismo razonamiento. La última es un fenotipo de susceptibilidad genética, no una indicación tratable, por lo que probablemente es un artefacto del mapeo de ontologías. En la migraña con aura del tronco encefálico, las características neurológicas del aura hacen que un mecanismo puramente analgésico sea aún menos adecuado.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Para la predicción principal (trastorno de migraña) no hay literatura disponible. Las únicas publicaciones identificadas corresponden a la predicción "susceptibilidad a migraña con o sin aura" y **no evalúan la eficacia de tapentadol en migraña**:

<!-- review:begin co-lic-20261105-tapentadol-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros, de GRÜNENTHAL GMBH, están cancelados, por lo que actualmente no hay productos vigentes con este principio activo en los datos compilados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-tapentadol-1 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [33689517](https://pubmed.ncbi.nlm.nih.gov/33689517/) | 2021 | Revisión | Expert Opin Pharmacother | Analiza si los AINE y el paracetamol pueden sustituir a los opioides en dolor agudo, ante la crisis de sobredosis de opioides |
| [29760569](https://pubmed.ncbi.nlm.nih.gov/29760569/) | 2018 | Cohorte | Drug Healthc Patient Saf | Uso concomitante de opioides con triptanes o antidepresivos serotoninérgicos; señala que los opioides no se recomiendan para la migraña y advierte del riesgo de síndrome serotoninérgico |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20018741 | PALEXIS® RETARD 50MG | TABLETA DE LIBERACION PROLONGADA | TAPENTADOL | Vigente |
| 20049941 | PALEXIS® RETARD 150 MG | TABLETA DE LIBERACION PROLONGADA | TAPENTADOL | Vigente |
| 20049944 | PALEXIS® RETARD 100 MG | TABLETA DE LIBERACION PROLONGADA | TAPENTADOL | Vigente |
| 20049946 | PALEXIS ® 50 MG. | TABLETA RECUBIERTA | TAPENTADOL | Vigente |
| 20052257 | PALEXIS® RETARD 25MG | TABLETA DE LIBERACION PROLONGADA | TAPENTADOL | Vigente |

Se muestran 5 de 9 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-tapentadol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Tapentadol los datos contienen 9 registro(s): 8 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA DE LIBERACION PROLONGADA | 6 |
| Forma farmacéutica | TABLETA RECUBIERTA | 1 |
| Forma farmacéutica | SOLUCION ORAL | 1 |
| Titular del registro | GRUNENTHAL GMBH. | 3 |
| Titular del registro | EXELTIS S. A.S. | 2 |
| Titular del registro | GRÜNENTHAL GMBH | 1 |
| Titular del registro | GRUNENTHAL GMBH | 1 |
| Titular del registro | GENYX S.A.S. | 1 |
| Descripción ATC | TAPENTADOL | 8 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 8 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-tapentadol-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 120 interacciones en total. Entre las de nivel **Mayor** destacan:
  - Bupropión
  - Morfina
  - Lorcaserina
  - Dietilpropión
  - Dolasetrón
  - Palonosetrón
  - Fentermina

  También hay interacciones de nivel **Moderado** con epinefrina, hiosciamina, atropina, glicopirronio, diciclomina, trospio, naloxona, dronabinol, nabilona y eluxadolina, entre otros.
- **Contexto en migraña**: la literatura señala riesgo de síndrome serotoninérgico al combinar opioides con triptanes o antidepresivos serotoninérgicos (ISRS/IRSN), fármacos de uso frecuente en pacientes con migraña. Además, existe riesgo de cefalea por sobreuso de medicación y de abuso/dependencia.

Consultar el prospecto para información sobre advertencias y contraindicaciones, ya que no están disponibles en los datos compilados.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya solo en el puntaje del modelo (nivel L5), sin ensayos clínicos ni estudios de eficacia. Los opioides no están recomendados para la migraña y existen alternativas establecidas.

<!-- review:begin co-lic-20261105-tapentadol-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los opioides no están recomendados para la migraña y existen alternativas establecidas. Además, no hay registros sanitarios vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-tapentadol-2 -->

**Para avanzar se necesita:**
- Obtener el prospecto del INVIMA (advertencias y contraindicaciones), una brecha de datos bloqueante para el tamizaje de seguridad.
- Complementar los datos del mecanismo de acción desde DrugBank.
- Evidencia clínica o preclínica que respalde un beneficio de tapentadol en migraña frente a los tratamientos estándar.
- Evaluar el riesgo de cefalea por sobreuso de medicación, dependencia e interacciones serotoninérgicas.
- Definir si existe interés en un producto con registro vigente en Colombia.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Ambos registros, de GRÜNENTHAL GMBH, están cancelados, por lo que actualmente no hay productos vigentes con este principio activo en los dat" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, no hay registros sanitarios vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Nucynta (tapentadol hydrochloride) prescribing information, Collegium Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=80938c30-9fe3-4c7d-9d9c-5476638cfb2d) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 8 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

