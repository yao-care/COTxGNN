---
layout: default
title: Sulfamethoxazole
parent: Solo Predicción del Modelo (L5)
nav_order: 596
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Sulfamethoxazole: nueva indicación predicha, Conjuntivitis contagiosa aguda (nivel de evidencia L5). Indicación original: Sulfametoxazol y trimetoprim"
monitor_inn: "Sulfamethoxazole"
predicted_indications: ["acute contagious conjunctivitis"]
---

# Sulfamethoxazole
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

## Sulfametoxazol: De Sulfametoxazol y Trimetoprim a Conjuntivitis Contagiosa Aguda
{: .text-alpha }

## Resumen en Una Frase

Sulfametoxazol es un antibacteriano del grupo de las sulfonamidas, registrado en Colombia en combinación con trimetoprim.
El modelo TxGNN predice que podría ser efectivo para **conjuntivitis contagiosa aguda**,
con **0 ensayos clínicos** y **1 publicación** que actualmente respaldan esta dirección (un estudio de bacteriología y susceptibilidad antimicrobiana, no de eficacia del fármaco).

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Sulfametoxazol y trimetoprim |
| Nueva Indicación Predicha | Conjuntivitis contagiosa aguda |
| Puntaje de Predicción TxGNN | 0.9963 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: al menos 20) |
| Número de Registros Sanitarios | al menos 20 |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según ChEMBL (EMBL-EBI), el mecanismo de acción registrado para Sulfamethoxazole es (traducción no oficial): «Inhibidor de la dihidropteroato sintasa bacteriana». Texto original en inglés: "Bacterial dihydropteroate synthase inhibitor" ([ChEMBL CHEMBL443 (sulfamethoxazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL443), CC BY-SA 3.0; consultado el 2026-11-19). Según la información conocida, sulfametoxazol es una sulfonamida que inhibe la enzima bacteriana dihidropteroato sintetasa, bloqueando la síntesis de folato. Su uso como antibacteriano (habitualmente combinado con trimetoprim) está bien establecido, y mecanísticamente podría ser aplicable a infecciones bacterianas oculares.

La conjuntivitis aguda contagiosa es con frecuencia de origen bacteriano (por ejemplo, *Haemophilus influenzae*, *Streptococcus pneumoniae* y *Staphylococcus aureus*), por lo que un mecanismo antibacteriano es biológicamente plausible. Además, las sulfonamidas se han usado históricamente por vía tópica en infecciones oculares (por ejemplo, sulfacetamida), lo que respalda la verosimilitud de la predicción.

Sin embargo, conviene ser cautos: el sulfametoxazol sistémico no es un tratamiento establecido para la conjuntivitis, la única publicación disponible es un estudio de susceptibilidad y no evalúa la eficacia de este fármaco, y el puntaje alto de TxGNN es una predicción computacional que no sustituye la evidencia clínica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [31788487](https://pubmed.ncbi.nlm.nih.gov/31788487/) | 2019 | Cohorte (retrospectivo) | Medical Hypothesis, Discovery & Innovation Ophthalmology Journal | Análisis retrospectivo de la bacteriología y los patrones de susceptibilidad antimicrobiana en conjuntivitis bacteriana aguda infantil en el oeste de Grecia. No evalúa directamente la eficacia del sulfametoxazol. |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19904212 | TRIMETOPRIM SULFA TABLETAS | TABLETA | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |
| 19939728 | SUPRIBAC®F SUSPENSIÓN | SUSPENSION ORAL | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |
| 19940672 | SUPRIBAC SIMPLE SUSPENSION | SUSPENSION ORAL | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |
| 19951050 | TRIMETROPRIMA160 MGSULFAMETOXAZOL 800 MG TABLETAS | TABLETA | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |
| 19951051 | DECASULF FORTE TABLETAS | TABLETA | SULFAMETOXAZOL Y TRIMETOPRIM | Vigente |

Se muestran 5 de al menos 20 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes. Los datos de este informe solo incluyen parte de los registros.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-sulfamethoxazole-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Sulfamethoxazole los datos contienen 20 registro(s): 20 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 8 |
| Forma farmacéutica | SUSPENSION ORAL | 8 |
| Forma farmacéutica | SOLUCION INYECTABLE | 4 |
| Titular del registro | LABORATORIOS ECAR S.A. | 3 |
| Titular del registro | INVERSIONES COMERFAR LTDA. | 2 |
| Titular del registro | COLOMBIANA DE SUMINISTROS MEDICOS HOSPITALARIOS LTDA - COLMED LTDA | 1 |
| Titular del registro | BIOQUIFAR PHARMACEUTICAS.A. | 1 |
| Titular del registro | BIOQUIFAR PHARMACEUTICA S.A. | 1 |
| Titular del registro | PENTACOOP S.A. | 1 |
| Titular del registro | otros 11 valor(es) | 11 |
| Descripción ATC | SULFAMETOXAZOL Y TRIMETOPRIM | 20 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 20 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-sulfamethoxazole-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas por el grafo de conocimiento (no provienen del prospecto):** porfiria (incluida la hereditaria y los trastornos del metabolismo de porfirinas), enfermedad renal, insuficiencia renal, uremia, glomerulonefritis, piuria/pioureter, enfermedad hepática, enfermedad de la vesícula biliar, trombocitopenia, neutropenia, agranulocitosis, anemia por deficiencia de ácido fólico, deficiencia de G6PD, colitis por *Clostridium difficile*, enterocolitis necrosante perinatal, enfermedad por almacenamiento de glucógeno, cistinuria y galactosemia.
- **Interacciones farmacológicas:** se identificaron 100 interacciones en total; las principales visibles son:
  - *Moderadas:* sulfonilureas (clorpropamida, glimepirida, acetohexamida, glipizida, glibenclamida), insulinas (humana, aspart, degludec, detemir, glargina, glulisina), balsalazida y ácido picosulfúrico (posible riesgo de hipoglucemia con antidiabéticos).
  - *Leves:* famotidina, claritromicina, dolasetrón, palonosetrón, cisaprida y granisetrón.

<!-- review:begin co-lic-20261105-sulfamethoxazole-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Ambos registros figuran como cancelados; no hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-sulfamethoxazole-1 -->

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el modelo y en un estudio de susceptibilidad sin evaluación directa del fármaco (nivel L4), sin ensayos clínicos. Además, el medicamento está comercializado en Colombia, con registros sanitarios vigentes.

<!-- review:begin co-lic-20261112-sulfamethoxazole-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "2 registros sanitarios vigentes" Corregido: el número de registros sanitarios escrito en el texto no coincidía con los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23); el texto ya no indica una cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261112-sulfamethoxazole-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción confirmados (por ejemplo, desde DrugBank)
- Advertencias y contraindicaciones del prospecto de INVIMA
- Evidencia clínica directa sobre la eficacia de sulfametoxazol (o su combinación) en conjuntivitis bacteriana
- Evaluación de la compatibilidad de vías de administración (probable formulación oftálmica tópica frente a las formas orales registradas)
- Análisis de viabilidad regulatoria y comercial

<!-- review:begin co-lic-20261105-sulfamethoxazole-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Análisis de viabilidad regulatoria y comercial dado que no hay registros vigentes" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-sulfamethoxazole-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Ambos registros figuran como cancelados; no hay registros vigentes" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes" | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Número de registros sanitarios corregido (sin cifra fija; ver Resumen rápido) | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la base de datos ChEMBL | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente (revisado el 2026-11-20; la versión anterior se guarda en el registro) | [ChEMBL CHEMBL443 (sulfamethoxazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL443) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 20 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

