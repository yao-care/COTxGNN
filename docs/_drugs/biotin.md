---
layout: default
title: Biotin
parent: Solo Predicción del Modelo (L5)
nav_order: 107
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-01
description: "Biotin: nueva indicación predicha, Dispepsia (nivel de evidencia L5). En Colombia, registros sanitarios del INVIMA: 4 (vigentes: 3; además, temporalmente no comercializados: 1)"
monitor_inn: "Biotin"
predicted_indications: ["dyspepsia", "gastroparesis (disease)"]
---

# Biotin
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

## Biotina: De Multivitaminas y Elementos Traza a Dispepsia
{: .text-alpha }

## Resumen en Una Frase

La biotina (vitamina B7) se registró en Colombia como parte de una preparación multivitamínica inyectable (CERNEVIT®), con indicación de "multivitaminas y elementos traza".
El modelo TxGNN predice que podría ser efectiva para **dispepsia**, pero hasta ahora **no hay ensayos clínicos** y solo **6 publicaciones**, todas de relevancia indirecta o baja, que respaldan esta dirección.

<!-- review:begin co-lic-20261201y-biotin-3 -->

> **Nota de revisión (2026-12-01)**: La indicación original citada aquí corresponde a un producto de varios componentes (CERNEVIT®), en el que Biotin es solo un componente; no es una indicación aprobada del propio fármaco (véase el Resumen rápido). Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201y-biotin-3 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Dispepsia |
| Puntaje de Predicción TxGNN | 0.9943 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 3) |
| Decisión Recomendada | Hold |

<!-- review:begin co-lic-20261201y-biotin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Indicación Original / Multivitaminas y elementos traza" El texto anterior era la indicación o el ATC de un producto de varios componentes (CERNEVIT®), en el que Biotin es solo uno de los componentes; los datos locales no tienen un producto propio de este fármaco con indicación. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201y-biotin-1 -->

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción en los datos compilados para este informe. Según la información conocida, la biotina es un cofactor de carboxilasas que participan en el metabolismo de carbohidratos, ácidos grasos y aminoácidos, y su eficacia como suplemento vitamínico en la corrección de deficiencias es conocida.

La relación con la dispepsia es débil e indirecta. La deficiencia de biotina puede causar síntomas gastrointestinales como náuseas y anorexia, por lo que cualquier beneficio probablemente sería la corrección de una deficiencia y no un efecto terapéutico directo sobre la dispepsia.

El puntaje del modelo TxGNN (aprendizaje profundo) es muy alto (0.9943), pero proviene del modelo y puede reflejar similitudes que este aprendió entre enfermedades relacionadas, no evidencia biológica. Los datos compilados no sustentan una vía biológica concreta que conecte la biotina con la dispepsia. Esta predicción debe considerarse una hipótesis sin validar.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [15863846](https://pubmed.ncbi.nlm.nih.gov/15863846/) | 2005 | Reporte de caso | The Journal of Dermatology | Deficiencia de biotina en un lactante de 5 meses alimentado solo con fórmula de aminoácidos, con diagnóstico neonatal de dispepsia; presentó alopecia y dermatitis, con biotina sérica y urinaria bajas |
| [21695955](https://pubmed.ncbi.nlm.nih.gov/21695955/) | 2011 | Revisión/Otro | Eksperimental'naia i klinicheskaia gastroenterologiia | Suplemento con prebióticos y vitaminas (incluida biotina) para alteraciones de la microbiota intestinal en pacientes con patología broncopulmonar tras antibióticos; evidencia indirecta |
| [25110039](https://pubmed.ncbi.nlm.nih.gov/25110039/) | 2014 | Observacional | International Journal of Molecular Medicine | Células endocrinas del antro gástrico en pacientes con síndrome de intestino irritable; la biotina no fue la intervención |
| [24891930](https://pubmed.ncbi.nlm.nih.gov/24891930/) | 2014 | Observacional | World Journal of Gastrointestinal Endoscopy | Células endocrinas de la mucosa oxíntica en síndrome de intestino irritable; la biotina no fue la intervención |
| [11304845](https://pubmed.ncbi.nlm.nih.gov/11304845/) | 2001 | Observacional | Journal of Clinical Pathology | Interleucina 10 en gastritis asociada a *Helicobacter pylori*; relación indirecta |
| [10354275](https://pubmed.ncbi.nlm.nih.gov/10354275/) | 1999 | Observacional | Kidney International | Linfocitos T del intestino delgado en nefropatía por IgA; no relacionado con el tratamiento de la dispepsia |

Ninguna de estas publicaciones evalúa la biotina como tratamiento de la dispepsia.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 215439 | CERNEVIT® | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | MULTIVITAMINAS Y ELEMENTOS TRAZA | Vigente |
| 43462 | SOLUVIT® N | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | COMBINACIONES | Vigente |
| 20266387 | VITEASY® POLVO PARA SOLUCIÓN PARA PERFUSIÓN | POLVO PARA SOLUCIÓN INYECTABLE | VITAMINAS EN COMBINACION | Vigente |
| 19936177 | GESTAVIT ® MATERNO | CAPSULA BLANDA | MULTIVITAMINAS MAS HIERRO | Temp. no comerc - Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-biotin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Biotin los datos contienen 4 registro(s): 3 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 2 |
| Forma farmacéutica | POLVO PARA SOLUCIÓN INYECTABLE | 1 |
| Titular del registro | CLINTEC PARENTERAL S.A. | 1 |
| Titular del registro | FRESENIUS KABI AB | 1 |
| Titular del registro | B. BRAUN MELSULGEN AG | 1 |
| Descripción ATC | MULTIVITAMINAS Y ELEMENTOS TRAZA | 1 |
| Descripción ATC | COMBINACIONES | 1 |
| Descripción ATC | VITAMINAS EN COMBINACION | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 3 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-biotin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto)**: el grafo de conocimiento asocia la biotina con las siguientes enfermedades como posibles contraindicaciones: enfermedad renal, piouréter, sarcoidosis, hiperparatiroidismo, osteítis fibrosa, hipercalcemia, nefrocalcinosis, trastornos del metabolismo del fósforo, nefrolitiasis (incluida la susceptibilidad asociada a SLC26A1), nefropatía aguda por uratos, estreñimiento y lesiones óseas metastásicas líticas. Estas asociaciones deben verificarse con fuentes clínicas, ya que no se basan en el texto de una etiqueta.
- **Interacciones farmacológicas**: no se encontraron interacciones registradas en la consulta realizada.

Para información de seguridad completa, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Aunque el puntaje de TxGNN es alto, no existen ensayos clínicos y la literatura disponible es indirecta o de baja relevancia (nivel de evidencia L5). Además, no hay información de seguridad de prospecto, por lo que no es posible avanzar a una evaluación de seguridad.

<!-- review:begin co-lic-20261105-biotin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el único registro sanitario en Colombia está cancelado y no hay información de seguridad de prospecto, por lo que no es posible avanzar a una evaluación de seguridad." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-biotin-1 -->

**Para avanzar se necesita:**
- Obtener y analizar el prospecto de INVIMA (advertencias y contraindicaciones), que es un vacío bloqueante para el cribado de seguridad
- Completar los datos del mecanismo de acción desde DrugBank
- Realizar una revisión sistemática de la literatura sobre biotina en síntomas gastrointestinales y dispepsia
- Evaluar la plausibilidad de un beneficio más allá de la corrección de una deficiencia nutricional
- Verificar las contraindicaciones del grafo de conocimiento (en particular las renales y del metabolismo del calcio y el fósforo) con fuentes clínicas
- Aclarar la situación regulatoria y la disponibilidad de productos con biotina en Colombia

<!-- review:begin co-lic-20261105-biotin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria y la disponibilidad de productos con biotina en Colombia, dado que el único registro está cancelado" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-biotin-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "el único registro sanitario en Colombia está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el único registro está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Indicación Original: «Multivitaminas y elementos traza» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | description: «Multivitaminas y elementos traza» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | note: La biotina (vitamina B7) se registró en | Nota añadida | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 3 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

