---
layout: default
title: Interferon Beta-1B
parent: Solo Predicción del Modelo (L5)
nav_order: 349
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Interferon Beta-1B: nueva indicación predicha, Leucemia de células pilosas (hairy cell leukemia) (nivel de evidencia L5). Indicación original: Interferón beta-1b"
monitor_inn: "INTERFERON BETA-1B"
predicted_indications: ["hairy cell leukemia", "autoimmune disease of central nervous system"]
---

# Interferon Beta-1B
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

## Interferón beta-1b: De Esclerosis Múltiple (indicación registrada como "Interferón beta-1b") a Leucemia de Células Pilosas
{: .text-alpha }

## Resumen en Una Frase

Interferón beta-1b es un inmunomodulador registrado en Colombia bajo el producto Betaferon, utilizado en la práctica clínica para la esclerosis múltiple. El modelo TxGNN predice que podría ser efectivo para **leucemia de células pilosas**, pero hasta ahora **no hay ensayos clínicos ni publicaciones** que respalden esta dirección. Por separado, la segunda predicción del modelo (enfermedad autoinmune del sistema nervioso central) corresponde en la práctica a la esclerosis múltiple, indicación ya conocida, con **6 ensayos clínicos** y **17 publicaciones**.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Interferón beta-1b (el registro sanitario no detalla el texto de la indicación) |
| Nueva Indicación Predicha | Leucemia de células pilosas (hairy cell leukemia) |
| Puntaje de Predicción TxGNN | 0.9916 |
| Nivel de Evidencia | L5 (solo predicción del modelo) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

> Nota: la segunda predicción (enfermedad autoinmune del sistema nervioso central, puntaje 0.9902) tiene nivel de evidencia L1 y recomendación "Proceed with Guardrails". Se presenta más abajo como información complementaria, ya que corresponde al uso conocido del fármaco (esclerosis múltiple) y no a un reposicionamiento real.

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Interferon Beta-1B (traducción no oficial): «Se desconoce el mecanismo de acción de BETASERON (interferón beta-1b) en pacientes con esclerosis múltiple.» Texto original en inglés: "The mechanism of action of BETASERON (interferon beta-1b) in patients with multiple sclerosis is unknown." ([DailyMed: Betaseron (interferon beta-1b) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66311f74-0472-4fa3-848a-06002ca0def5), versión del 2026-03-03; consultado el 2026-11-19). Según la información conocida, el interferón beta-1b es un interferón tipo I con efectos inmunomoduladores y antiproliferativos, y su eficacia en esclerosis múltiple ha sido ampliamente estudiada.

Para la leucemia de células pilosas, el vínculo es indirecto: el interferón alfa, otro interferón tipo I, tiene uso histórico en esta enfermedad. El modelo podría estar captando la señalización compartida de los interferones tipo I (efecto antiproliferativo e inmunomodulador). Es una inferencia a partir de un fármaco relacionado y **no constituye evidencia directa** para el interferón beta-1b.

La predicción es puramente computacional. Aunque el puntaje es muy alto, no existen datos clínicos ni bibliográficos que la respalden.

## Evidencia de Ensayos Clínicos

Para leucemia de células pilosas: actualmente no hay ensayos clínicos relacionados registrados.

Como información complementaria, para la enfermedad autoinmune del sistema nervioso central (esclerosis múltiple):

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00185211](https://clinicaltrials.gov/study/NCT00185211) | Fase 3 | Completado | 468 | Extensión abierta del estudio BENEFIT: seguimiento a largo plazo del tratamiento temprano vs. tardío con interferón beta-1b en esclerosis múltiple e inicio de la enfermedad |
| [NCT01333501](https://clinicaltrials.gov/study/NCT01333501) | Fase 4 | Completado | 151 | Fingolimod vs. interferón beta-1b sobre síntomas cognitivos en EMRR (aleatorizado, evaluador ciego) |
| [NCT01158183](https://clinicaltrials.gov/study/NCT01158183) | N/A | Completado | 226 | Estudio observacional ROBUST: resultados en práctica real con Betaseron durante 12 meses |
| [NCT00893217](https://clinicaltrials.gov/study/NCT00893217) | Fase 2 | Completado | 71 | Seguridad y tolerabilidad de Betaseron 500 mcg vs. 250 mcg (doble ciego) |
| [NCT01111656](https://clinicaltrials.gov/study/NCT01111656) | Fase 2 | Completado | 28 | Seguimiento de atorvastatina combinada con interferón beta-1b en EM (muestra pequeña) |
| [NCT01701856](https://clinicaltrials.gov/study/NCT01701856) | Fase 4 | Terminado | 5 | Desescalada de natalizumab a interferón beta-1b; terminado con solo 5 participantes, sin poder para conclusiones |

## Evidencia de Literatura

Para leucemia de células pilosas: actualmente no hay literatura relacionada disponible.

Como información complementaria (esclerosis múltiple), publicaciones principales:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [38032059](https://pubmed.ncbi.nlm.nih.gov/38032059/) | 2023 | Metaanálisis en red | Cochrane Database Syst Rev | Efectos adversos de las inmunoterapias para esclerosis múltiple |
| [19794123](https://pubmed.ncbi.nlm.nih.gov/19794123/) | 2009 | Cohorte/Análisis | Neurology | Relación entre carga lesional T2 y discapacidad en EM |
| [17439988](https://pubmed.ncbi.nlm.nih.gov/17439988/) | 2007 | Cohorte | Brain | Heterogeneidad de la autoinmunidad anti-acuaporina-4 en EM en pacientes japoneses; sugiere precaución en el espectro de NMO |
| [9266420](https://pubmed.ncbi.nlm.nih.gov/9266420/) | 1997 | Revisión | J Neural Transm Suppl | Papel de los interferones en enfermedades desmielinizantes; interferón beta-1b redujo recaídas y progresión en RMN |
| [8808634](https://pubmed.ncbi.nlm.nih.gov/8808634/) | 1996 | Revisión | Clin Immunol Immunopathol | Interferón beta-1b reduce la frecuencia de ataques y la carga en RMN; modulador inmunitario |
| [8069001](https://pubmed.ncbi.nlm.nih.gov/8069001/) | 1994 | Revisión | Ann Pharmacother | Farmacología, eficacia, efectos adversos y dosificación de interferón beta-1b en EMRR |
| [27640189](https://pubmed.ncbi.nlm.nih.gov/27640189/) | 2016 | Revisión | Neurol Ther | Esclerosis múltiple pediátrica: conceptos y opciones de tratamiento |
| [25482255](https://pubmed.ncbi.nlm.nih.gov/25482255/) | 2014 | Seguimiento | Neurol Neurochir Pol | Efecto del interferón beta sobre la supervivencia a partir del seguimiento del ensayo pivotal |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 202595 | BETAFERON. | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | INTERFERON BETA-1B | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-interferon_beta-1b-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Interferon Beta-1B los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | BAYER A.G. | 1 |
| Descripción ATC | INTERFERON BETA-1B | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-interferon_beta-1b-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones en total. Entre las listadas:
  - **Mayor**: bupropión.
  - **Moderadas** (selección): acarbosa, pioglitazona, rosiglitazona, claritromicina, levofloxacino, minociclina, naltrexona, rosuvastatina, simvastatina, orlistat, clotrimazol, nicotinamida, oxandrolona, oximetolona, estanozolol.
- **Precaución en espectro de NMO**: la literatura sugiere que en neuromielitis óptica el interferón beta podría empeorar la enfermedad, por lo que requeriría evaluación separada.

Para advertencias y contraindicaciones, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción para leucemia de células pilosas tiene un puntaje alto (0.9916), pero no cuenta con ningún ensayo clínico ni publicación; su única base es una analogía con el interferón alfa. (Para la esclerosis múltiple, que es el uso conocido, la evidencia es L1 con recomendación "Proceed with Guardrails", pero no es un reposicionamiento nuevo.)

<!-- review:begin co-lic-20261105-interferon_beta-1b-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado. (Para la esclerosis múltiple, que es el uso conocido, la evidencia es L1 con recomendación "Proceed with Guardrails", pero no es un reposicionamiento nuevo.)" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-interferon_beta-1b-2 -->

**Para avanzar se necesita:**
- Revisión bibliográfica dirigida sobre interferón beta (frente a interferón alfa) en leucemia de células pilosas y estudios preclínicos
- Datos del mecanismo de acción del fármaco
- Obtener el prospecto con advertencias y contraindicaciones
- Evaluar la comparación con tratamientos establecidos para leucemia de células pilosas antes de considerar estudios clínicos

<!-- review:begin co-lic-20261031-interferon_beta-1b-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Verificar el estado regulatorio actual en INVIMA, ya que solo consta un registro cancelado / Obtener el prospecto con advertencias y contraindicaciones" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-interferon_beta-1b-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Verificar el estado regulatorio actual en INVIMA, ya que solo consta un registro cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Betaseron (interferon beta-1b) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66311f74-0472-4fa3-848a-06002ca0def5) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

