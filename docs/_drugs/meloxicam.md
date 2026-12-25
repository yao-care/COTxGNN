---
layout: default
title: Meloxicam
parent: Solo Predicción del Modelo (L5)
nav_order: 425
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Meloxicam: nueva indicación predicha, Displasia acromesomélica, tipo Hunter-Thompson (nivel de evidencia L5). Indicación original: Meloxicam"
monitor_inn: "MELOXICAM"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "rheumatoid nodulosis", "WHIM syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
---

# Meloxicam
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Meloxicam: De Indicación Registrada (Meloxicam) a Displasia acromesomélica, tipo Hunter-Thompson
{: .text-alpha }

## Resumen en Una Frase

Meloxicam es un antiinflamatorio no esteroideo (AINE) con registros sanitarios en Colombia, cuyo texto de indicación aprobada solo menciona el nombre del principio activo.
El modelo TxGNN predice que podría ser efectivo para la **displasia acromesomélica tipo Hunter-Thompson**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección: es una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Meloxicam (el registro no detalla una indicación clínica específica) |
| Nueva Indicación Predicha | Displasia acromesomélica, tipo Hunter-Thompson |
| Puntaje de Predicción TxGNN | 0.9992 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 19) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

<!-- review:begin co-lic-20261112-meloxicam-2 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "3 registros vigentes" Corregido: el número de registros sanitarios escrito en el texto no coincidía con los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23); el texto ya no indica una cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261112-meloxicam-2 -->

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Meloxicam (traducción no oficial): «El meloxicam tiene propiedades analgésicas, antiinflamatorias y antipiréticas. El mecanismo de acción de Zybic™, al igual que el de otros AINE, no se conoce por completo, pero implica la inhibición de la ciclooxigenasa (COX-1 y COX-2).» Texto original en inglés: "Meloxicam has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of Zybic™, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Zybic (meloxicam) prescribing information, Redmont Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a1c2d65f-ebb1-48bf-8fa1-c216f7d570ec), versión del 2026-09-25; consultado el 2026-11-19). Según la información conocida, meloxicam es un AINE con preferencia por la inhibición de COX-2, que reduce la inflamación y el dolor mediada por prostaglandinas.

La displasia acromesomélica tipo Hunter-Thompson es un trastorno esquelético genético raro, causado por mutaciones en CDMP1/GDF5, que afecta el crecimiento óseo. No se identifica un vínculo mecanístico plausible entre la inhibición de COX y los defectos de la señalización de GDF5. El puntaje alto del modelo parece reflejar cercanía en la red de conocimiento y no una justificación biológica.

**Otras predicciones del modelo (también sin respaldo clínico, salvo una con evidencia indirecta):**
- **Espondiloartropatía (susceptibilidad):** es la más plausible biológicamente, porque los AINE son tratamiento de primera línea en espondiloartritis. Sin embargo, no sería un reposicionamiento novedoso y no hay evidencia en los datos compilados.
- **Artritis idiopática juvenil poliarticular FR-positiva:** cuenta con una publicación indirecta sobre seguridad de AINE en AIJ (nivel L4).

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal predicha.

*Referencia indirecta (para la predicción de AIJ poliarticular FR-positiva, no para la indicación principal):*

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [25057265](https://pubmed.ncbi.nlm.nih.gov/25057265/) | 2014 | Estudio de seguridad (registro Fase 4) | Pediatric Rheumatology Online Journal | Evalúa la seguridad a largo plazo y datos de desarrollo en pacientes con AIJ tratados con celecoxib o AINE no selectivos; no es específico de meloxicam |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19906196 | MELOXICAM15 MG TABLETAS | TABLETA | MELOXICAM | Vigente |
| 19907425 | MELOXICAM7.5 MG TABLETAS. | TABLETA | MELOXICAM | Vigente |
| 19907426 | MELOXICAM 15 MG TABLETAS. | TABLETA | MELOXICAM | Vigente |
| 19924074 | FLEXOL SOLUCION INYECTABLE 15 MG / 1.5 ML | SOLUCION INYECTABLE | MELOXICAM | Vigente |
| 19941485 | BIENEX INY® | SOLUCION INYECTABLE | MELOXICAM | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-meloxicam-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Meloxicam los datos contienen 20 registro(s): 19 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 16 |
| Forma farmacéutica | SOLUCION INYECTABLE | 3 |
| Titular del registro | LABORATORIOS MK S.A.S. | 2 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 2 |
| Titular del registro | AMERICAN GENERICS S.A.S. | 2 |
| Titular del registro | MEMPHIS PRODUCTS S.A. | 2 |
| Titular del registro | COOPERATIVA NACIONAL DE DROGUISTAS DETALLISTAS - COOPIDROGAS | 2 |
| Titular del registro | LABORATORIOS LA SANTÉ S.A. | 1 |
| Titular del registro | otros 8 valor(es) | 8 |
| Descripción ATC | MELOXICAM | 19 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 19 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-meloxicam-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (TxGNN/PrimeKG, no del prospecto):** hipertensión, enfermedad renal e insuficiencia renal, insuficiencia cardíaca congestiva, enfermedad cardiovascular, infarto de miocardio, trombosis coronaria, accidente cerebrovascular e infarto cerebral, úlcera péptica activa, gastritis, trastornos de la coagulación, diabetes mellitus y cetoacidosis diabética, hiperlipidemia (incluida la familiar), anemia (incluida la macrocítica), hemoglobinopatías y abuso/dependencia de sustancias.
- **Interacciones farmacológicas (100 registradas; se destacan algunas):**
  - Moderadas: corticoides (hidrocortisona, dexametasona, betametasona, triamcinolona, budesonida), ácido acetilsalicílico, mesalazina, balsalazida, metformina, antidiabéticos sulfonilureicos (glimepirida, clorpropamida), aprepitant, vancomicina, kanamicina, sales de potasio (citrato y bicarbonato) y laxantes/preparaciones intestinales (ácido picosulfúrico, polietilenglicol, sulfato de sodio).
  - Menor: linaclotida.

Para advertencias y contraindicaciones del prospecto, consultar el prospecto del producto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción principal no cuenta con ensayos clínicos ni literatura, carece de un vínculo mecanístico plausible (trastorno genético del crecimiento óseo vs. inhibición de COX) y, aunque el medicamento está comercializado en Colombia con registros sanitarios vigentes, el puntaje alto de TxGNN (modelo de aprendizaje profundo) por sí solo no basta para avanzar.

<!-- review:begin co-lic-20261112-meloxicam-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "3 registros sanitarios vigentes" Corregido: el número de registros sanitarios escrito en el texto no coincidía con los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23); el texto ya no indica una cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261112-meloxicam-1 -->

**Para avanzar se necesita:**
- Confirmar el mecanismo de acción del fármaco (dato faltante) y evaluar cualquier vínculo con la vía GDF5/CDMP1.
- Obtener el prospecto de INVIMA para completar las advertencias y contraindicaciones.
- Aclarar la situación regulatoria: el medicamento está comercializado en Colombia con registros vigentes.
- Si se busca una línea más viable, priorizar la revisión de literatura sobre espondiloartropatía y AIJ, donde los AINE tienen un fundamento clínico establecido (aunque no sería un reposicionamiento novedoso).
- Estudios preclínicos o de mecanismo si se desea explorar la indicación de displasia acromesomélica.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-24 | Número de registros sanitarios corregido (sin cifra fija; ver Resumen rápido) | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Número de registros sanitarios corregido (sin cifra fija; ver Resumen rápido) | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Zybic (meloxicam) prescribing information, Redmont Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a1c2d65f-ebb1-48bf-8fa1-c216f7d570ec) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 19 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

