---
layout: default
title: Octreotide
parent: Solo Predicción del Modelo (L5)
nav_order: 477
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Octreotide: nueva indicación predicha, Queratosis folicular invertida vulvar (nivel de evidencia L5). Indicación original: Octreotido"
monitor_inn: "Octreotide"
predicted_indications: ["vulvar inverted follicular keratosis", "seborrheic keratosis"]
---

# Octreotide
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

## Octreotida: De Octreotido (indicación registrada sin detalle) a Queratosis Folicular Invertida Vulvar
{: .text-alpha }

## Resumen en Una Frase

Octreotida es un análogo de la somatostatina que cuenta con registros sanitarios vigentes en Colombia (entre ellos Sandostatin®), cuyo texto de indicación se limita al nombre del principio activo ("Octreotido"). El modelo TxGNN predice que podría ser efectivo para **queratosis folicular invertida vulvar**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta predicción; se trata de una señal puramente computacional.

<!-- review:begin co-lic-20261105-octreotide-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Octreotida es un análogo de la somatostatina que cuenta con un registro sanitario en Colombia (Sandostatin®), actualmente cancelado, cuyo texto de indicación se limita al nombre del principio activo ("Octreotido")." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-octreotide-2 -->

<!-- review:begin co-lic-20261112-octreotide-1 -->

> **Corrección de revisión (2026-11-24)**: Texto original: "cuenta con un registro sanitario en Colombia (Sandostatin®)" Corregido: el número de registros sanitarios escrito en el texto no coincidía con los datos del INVIMA (Código Único de Medicamentos, datos al 2026-11-23) (entre ellos 20007947, Sandostatin® ampollas, y 228254, Sandostatin® LAR); el texto ya no indica una cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261112-octreotide-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Octreotido (el registro no detalla la indicación) |
| Nueva Indicación Predicha | Queratosis folicular invertida vulvar |
| Puntaje de Predicción TxGNN | 0.9958 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Octreotide (traducción no oficial): «Sandostatin Inyectable ejerce acciones farmacológicas similares a las de la hormona natural somatostatina. Es un inhibidor aún más potente de la GH, el glucagón y la insulina que la somatostatina. […] En virtud de estas acciones farmacológicas, la octreotida se ha utilizado para tratar los síntomas asociados con los tumores carcinoides metastásicos (rubefacción y diarrea) y los adenomas secretores de VIP (diarrea acuosa).» Texto original en inglés: "Sandostatin Injection exerts pharmacologic actions similar to the natural hormone, somatostatin. It is an even more potent inhibitor of GH, glucagon, and insulin than somatostatin. […] By virtue of these pharmacological actions, octreotide has been used to treat the symptoms associated with metastatic carcinoid tumors (flushing and diarrhea), and VIP secreting adenomas (watery diarrhea)." ([DailyMed: Sandostatin (octreotide acetate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e2c9856-1836-49f0-9472-4dbeeb408f39), versión del 2026-07-22; consultado el 2026-11-19). Según la información farmacológica disponible, octreotida es un péptido análogo de la somatostatina que se une a los receptores de somatostatina SST2, SST3 y SST5. Su uso clínico conocido incluye tumores productores de hormona de crecimiento (acromegalia), tumores hipofisarios secretores de TSH y la obtención de imágenes de medicina nuclear de tumores neuroendocrinos que expresan receptores de somatostatina.

La relación entre estas indicaciones y la queratosis folicular invertida vulvar, una lesión epidérmica benigna, **no está respaldada por los datos disponibles**. Un papel de la señalización de receptores de somatostatina en la proliferación de queratinocitos benignos es meramente especulativo.

El puntaje alto de TxGNN (0.9958) es solo una predicción del modelo. La segunda predicción, queratosis seborreica (0.9955), también proviene del modelo TxGNN (deep learning) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica independiente. Por tanto, esta predicción debe considerarse una hipótesis exploratoria.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin co-lic-20261105-octreotide-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El único registro, a nombre de Novartis Pharma AG, está cancelado, por lo que actualmente no hay producto vigente en Colombia con este principio activo según los datos compilados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-octreotide-3 -->

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20007947 | SANDOSTATIN® AMPOLLAS 0.1 MG | SOLUCION INYECTABLE | OCTREOTIDO | Vigente |
| 228254 | SANDOSTATIN® LAR20 MGMICROESFERAS PARA INYECCION | POLVO ESTERIL PARA RECONSTITUIR A SUSPENSIONINYECTABLE | OCTREOTIDO | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida a receptores (análogo peptídico de somatostatina); no es un citotóxico convencional |
| Riesgo de Mielosupresión | Sin datos en la información compilada; consultar el prospecto |
| Clasificación de Emetogenicidad | Sin datos; consultar el prospecto |
| Items de Monitoreo | Consultar las advertencias y precauciones del prospecto |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

## Consideraciones de Seguridad

- **Contraindicaciones / condiciones de precaución según el grafo de conocimiento (TxGNN/PrimeKG):** estas relaciones provienen del grafo de conocimiento y no del texto del prospecto, por lo que deben verificarse con la ficha técnica oficial. Las condiciones asociadas son:
  - Metabólicas y endocrinas: hiperglucemia, hipoglucemia, diabetes mellitus, cetoacidosis diabética, hipotiroidismo (incluido el congénito), mixedema, deficiencia de vitamina B12.
  - Hepatobiliares: cirrosis hepática, enfermedad hepática, enfermedad de la vesícula biliar, colelitiasis, colecistolitiasis, coledocolitiasis.
  - Gastrointestinales: íleo, obstrucción intestinal.
  - Cardiovasculares: paro cardíaco súbito, enfermedad de la conducción cardíaca.
  - Renales: insuficiencia renal, uremia.
- **Interacciones farmacológicas:** los datos disponibles describen únicamente la afinidad farmacológica de octreotida por los receptores SST2, SST3 y SST5; no se identificaron interacciones con otros fármacos con nivel de gravedad asignado.

Para advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura, sin vínculo mecanístico respaldado por los datos. No hay base para avanzar en este momento.

<!-- review:begin co-lic-20261105-octreotide-4 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura, sin vínculo mecanístico respaldado por los datos y con el único registro sanitario colombiano cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-octreotide-4 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consulta a DrugBank) y análisis de un posible vínculo entre la señalización de somatostatina y la queratinocitosis benigna.
- Revisión sistemática de literatura y de registros de ensayos para queratosis folicular invertida y queratosis seborreica.
- Obtención y análisis del prospecto oficial (INVIMA u otra fuente) para advertencias y contraindicaciones, necesario antes de cualquier evaluación de seguridad.
- Evaluar la compatibilidad de la vía de administración (la presentación conocida es inyectable) con una lesión cutánea/vulvar benigna.

<!-- review:begin co-lic-20261031-octreotide-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Aclarar el estado regulatorio en Colombia (registro cancelado) y la disponibilidad de otras presentaciones de octreotida. / Evaluar la compatibilidad de la vía de administración (la presentación conocida es inyectable) con una lesión cutánea/vulvar benigna." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-octreotide-1 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar el estado regulatorio en Colombia (registro cancelado) y la disponibilidad de otras presentaciones de octreotida" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "actualmente cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "El único registro, a nombre de Novartis Pharma AG, está cancelado, por lo que actualmente no hay producto vigente en Colombia con este princ" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "y con el único registro sanitario colombiano cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-24 | Número de registros sanitarios corregido (sin cifra fija; ver Resumen rápido) | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Sandostatin (octreotide acetate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e2c9856-1836-49f0-9472-4dbeeb408f39) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

