---
layout: default
title: Denosumab
parent: Solo Predicción del Modelo (L5)
nav_order: 202
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-25
description: "Denosumab: nueva indicación predicha, Retinopatía diabética no proliferativa grave (nivel de evidencia L5). Indicación original: Denosumab"
monitor_inn: "DENOSUMAB"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy"]
---

# Denosumab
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

## Denosumab: De Denosumab (indicación original no especificada en el registro) a Retinopatía Diabética No Proliferativa Grave
{: .text-alpha }

## Resumen en Una Frase

Denosumab es un anticuerpo monoclonal dirigido contra RANKL, comercializado en Colombia bajo las marcas XGEVA® y PROLIA®; el registro sanitario local solo lista el nombre del principio activo como indicación aprobada, sin detallar el uso clínico.
El modelo TxGNN predice que podría ser efectivo para **retinopatía diabética no proliferativa grave**,
pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden directamente esta indicación (la segunda predicción, retinopatía diabética, cuenta con 2 publicaciones indirectas).

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Denosumab (el registro sanitario no detalla la indicación aprobada) |
| Nueva Indicación Predicha | Retinopatía diabética no proliferativa grave |
| Puntaje de Predicción TxGNN | 0.9963 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 5 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 5) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Denosumab (traducción no oficial): «Los productos de denosumab se unen al RANKL, una proteína transmembrana o soluble esencial para la formación, la función y la supervivencia de los osteoclastos, las células responsables de la resorción ósea. Los productos de denosumab impiden que el RANKL active su receptor, RANK, en la superficie de los osteoclastos y sus precursores.» Texto original en inglés: "Denosumab products bind to RANKL, a transmembrane or soluble protein essential for the formation, function, and survival of osteoclasts, the cells responsible for bone resorption. Denosumab products prevent RANKL from activating its receptor, RANK, on the surface of osteoclasts and their precursors." ([DailyMed: Conexxence (denosumab) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39a0a789-778f-4695-b3a9-61643e6396cd), versión del 2026-11-04; consultado el 2026-11-19). Según el conocimiento general, denosumab es un anticuerpo monoclonal que inhibe RANKL (ligando del receptor activador del factor nuclear kappa-B), y se utiliza en osteoporosis y otras condiciones de pérdida ósea. Esta descripción del mecanismo proviene de conocimiento general y no de los datos compilados.

Un vínculo hipotético con la retinopatía diabética podría pasar por la señalización RANKL/RANK/OPG, que se ha relacionado con calcificación vascular, inflamación y disfunción microvascular asociada a la diabetes. Sin embargo, este vínculo **no está establecido** por la evidencia disponible: es una predicción computacional sin datos clínicos ni mecanísticos de respaldo.

La similitud entre la indicación original y la nueva indicación queda pendiente de evaluación. Por ahora, el puntaje alto de TxGNN (0.9963) debe interpretarse solo como una señal para priorizar la investigación, no como evidencia de eficacia.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Para la indicación principal (retinopatía diabética no proliferativa grave) no hay literatura relacionada disponible.

Para la segunda predicción, **retinopatía diabética** (puntaje TxGNN 0.9923), se recuperaron dos publicaciones de contexto indirecto. Ninguna evalúa desenlaces retinianos:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [38899553](https://pubmed.ncbi.nlm.nih.gov/38899553/) | 2024 | Observacional/Cohorte (con revisión sistemática y metaanálisis) | Diabetes, Obesity & Metabolism | Evalúa si denosumab en osteoporosis, frente a bisfosfonatos, se asocia con menor incidencia de diabetes tipo 2 y con mejores desenlaces a largo plazo (complicaciones microvasculares y macrovasculares, mortalidad por todas las causas). El título reporta menor incidencia de diabetes tipo 2, menos ulceración del pie y menor mortalidad. |
| [36960265](https://pubmed.ncbi.nlm.nih.gov/36960265/) | 2023 | Observacional | Cureus | Evalúa el uso de la herramienta FRAX para estimar el riesgo de fractura en adultos con diabetes tipo 2 y la proporción de pacientes de alto riesgo bajo tratamiento antiosteoporótico. No estudia retinopatía. |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20028103 | PROLIA® | SOLUCION INYECTABLE | DENOSUMAB | Vigente |
| 20052945 | XGEVA® 120 MG/1.7 ML | SOLUCION INYECTABLE | DENOSUMAB | Vigente |
| 20286909 | CLONOMAB® | SOLUCION INYECTABLE | DENOSUMAB | Vigente |
| 20286937 | ASUMLEA® DENOSUMAB 60 MG/ML SOLUCIÓN INYECTABLE | SOLUCION INYECTABLE | DENOSUMAB | Vigente |
| 20287591 | DNOCLAST® | SOLUCION INYECTABLE | DENOSUMAB | Vigente |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Entre los titulares de los registros figuran AMGEN MANUFACTURING LIMITED LLC y EXELTIS S. A.S.

<!-- review:begin co-lic-20261105-denosumab-2 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "Ambos registros pertenecen a AMGEN MANUFACTURING LIMITED LLC. Actualmente no hay registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Además, «Ambos registros» se cambió por «Todos los registros» para no fijar una cifra. Actualizado el 2026-11-25 según los datos del INVIMA (registros agregados). Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-denosumab-2 -->

---

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: la consulta de interacciones se completó y arrojó 100 interacciones registradas. Las primeras 20 listadas son de nivel **moderado**:
  - Corticosteroides: hidrocortisona, triamcinolona (incluida la oftálmica), dexametasona, betametasona, budesonida, prednisolona, prednisona, metilprednisolona.
  - Hormonas adrenocorticotrópicas: corticotropina, tetracosactida.
  - Radiofármacos y anticuerpos relacionados: ibritumomab tiuxetán, iobenguano (I-131), tositumomab (I-131), tositumomab.
  - Inmunomoduladores y antimetabolitos: levamisol, trimetrexato, mercaptopurina, dupilumab, tacrolimus.

Cabe destacar que la triamcinolona oftálmica figura entre las interacciones, un dato relevante si se considerara un uso en enfermedad retiniana.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura que estudien desenlaces retinianos con denosumab.

<!-- review:begin co-lic-20261031-denosumab-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura que estudien desenlaces retinianos con denosumab. Además, el mercado colombiano solo muestra registros cancelados, lo que complica cualquier vía de acceso inmediata." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-denosumab-1 -->

**Para avanzar se necesita:**
- Obtener los datos del mecanismo de acción (por ejemplo, consultando DrugBank) y analizar el vínculo RANKL/OPG con la patología retiniana diabética.
- Obtener el prospecto de INVIMA para completar el perfil de advertencias y contraindicaciones (requisito previo para cualquier evaluación de seguridad).
- Realizar una búsqueda dirigida de estudios preclínicos y clínicos de denosumab o la vía RANKL en retinopatía diabética.
- Aclarar el estado regulatorio: verificar si existen otros registros vigentes de denosumab en Colombia (incluidos biosimilares) o si se requeriría una nueva solicitud.
- Evaluar la compatibilidad de la vía de administración (pendiente) para un posible uso en enfermedad retiniana.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Además, el mercado colombiano solo muestra registros cancelados, lo que complica cualquier vía de acceso inmediata" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-25 | Eliminado: "Actualmente no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Conexxence (denosumab) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39a0a789-778f-4695-b3a9-61643e6396cd) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

