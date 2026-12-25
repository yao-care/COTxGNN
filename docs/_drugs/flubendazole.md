---
layout: default
title: Flubendazole
parent: Solo Predicción del Modelo (L5)
nav_order: 288
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Flubendazole: nueva indicación predicha, Carcinoma de vejiga urinaria (urinary bladder carcinoma) (nivel de evidencia L5). Indicación original: Flubendazol"
monitor_inn: "flubendazole"
predicted_indications: ["urinary bladder carcinoma", "urinary bladder neoplasm", "infiltrating bladder urothelial carcinoma", "non-invasive bladder urothelial carcinoma", "bladder urachal urothelial carcinoma", "bladder squamous papilloma", "bladder signet ring cell adenocarcinoma", "bladder colloid adenocarcinoma", "bladder mixed adenocarcinoma", "bladder colonic type adenocarcinoma"]
---

# Flubendazole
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

## Flubendazol: De Antihelmíntico (Flubendazol) a Carcinoma de Vejiga Urinaria
{: .text-alpha }

## Resumen en Una Frase

Flubendazol es un antihelmíntico bencimidazólico, registrado en Colombia bajo el principio activo "flubendazol" en suspensión oral y tabletas.
El modelo TxGNN predice que podría ser efectivo para el **carcinoma de vejiga urinaria**,
pero actualmente **no hay ensayos clínicos** ni **publicaciones sobre flubendazol** que respalden esta dirección; solo existen 2 publicaciones preclínicas con fenbendazol, un fármaco análogo, para la neoplasia de vejiga (indicación ubicada en el segundo lugar de la lista de predicciones).

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Flubendazol (el registro sanitario solo indica el principio activo, sin texto de indicación detallado; antihelmíntico según la clase del fármaco) |
| Nueva Indicación Predicha | Carcinoma de vejiga urinaria (urinary bladder carcinoma) |
| Puntaje de Predicción TxGNN | 0.9999 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 6) |
| Número de Registros Sanitarios | 6 (vigentes: 4) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción en los datos compilados para este informe. Según la información conocida, flubendazol pertenece a la clase de los bencimidazoles antihelmínticos. En general, esta clase se une a la beta-tubulina e interfiere con la polimerización de los microtúbulos. Esta descripción proviene del conocimiento general de la clase y no está respaldada por los datos suministrados.

Mecanísticamente, la alteración de los microtúbulos es una vía antimitótica plausible en células tumorales, lo que podría aplicarse al cáncer de vejiga. Sin embargo, la relación entre la indicación original (antiparasitaria) y la nueva indicación (oncológica) es solo inferida; no se ha evaluado formalmente la similitud entre ambas.

Las dos publicaciones disponibles estudian fenbendazol (no flubendazol) en cáncer de vejiga, en combinación con terapia fototérmica y con CRISPR-Cas13a. Ofrecen apoyo indirecto a nivel de clase, pero no demuestran eficacia de flubendazol ni eficacia en humanos. El puntaje alto del modelo (0.9999) es una predicción computacional y, en los subtipos raros de vejiga de la lista, probablemente refleja la cercanía en la ontología de enfermedades con otras neoplasias de vejiga.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Para la predicción principal (carcinoma de vejiga urinaria) no hay literatura disponible. Para la predicción relacionada "neoplasia de vejiga urinaria" se identificaron las siguientes publicaciones, que tratan sobre **fenbendazol, no flubendazol**:

<!-- review:begin co-lic-20261105-flubendazole-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los 6 registros sanitarios están cancelados; actualmente no hay productos vigentes con flubendazol." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-flubendazole-1 -->

<!-- review:begin co-lic-20261105-flubendazole-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "*(Existe además un sexto registro cancelado: 19960792, FLUBENDAZOL 300 MG, tableta, de PROCAPS S.A.)*" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-flubendazole-2 -->

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [41861111](https://pubmed.ncbi.nlm.nih.gov/41861111/) | 2026 | Preclínico (inferido del título) | Advanced Science | Nanoplataforma intravesical con fenbendazol que combina inducción de ferroptosis, muerte celular inmunogénica y terapia fototérmica contra el cáncer de vejiga |
| [39128990](https://pubmed.ncbi.nlm.nih.gov/39128990/) | 2024 | Preclínico (inferido del título) | J Exp Clin Cancer Res | Instilación intravesical que combina CRISPR-Cas13a con fenbendazol para el cáncer de vejiga |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19959902 | FERITREX® 500 MG TABLETAS | TABLETA | FLUBENDAZOL | Vigente |
| 20020871 | FERITREX® SUSPENSION | SUSPENSION ORAL | FLUBENDAZOL | Vigente |
| 20039210 | DECAFLUSAN® 500 MG TABLETAS | TABLETA | FLUBENDAZOL | Vigente |
| 40823 | FLUOBEN® SUSPENSION 2% | SUSPENSION ORAL | FLUBENDAZOL | Vigente |
| 19929393 | FUGOS SUSPENSIÓN | SUSPENSION ORAL | FLUBENDAZOL | Temp. no comerc - Vigente |

Se muestran 5 de 6 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-flubendazole-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Flubendazole los datos contienen 6 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 2 |
| Forma farmacéutica | SUSPENSION ORAL | 2 |
| Titular del registro | QUIMICA PATRIC LTDA. | 2 |
| Titular del registro | INVERSIONES COMERFAR LTDA. | 1 |
| Titular del registro | ANGLOPHARMA S.A. | 1 |
| Descripción ATC | FLUBENDAZOL | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-flubendazole-1 -->

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el puntaje del modelo TxGNN (nivel de evidencia L5): no hay ensayos clínicos, no hay literatura sobre flubendazol en esta indicación y los estudios disponibles usan otro fármaco (fenbendazol). Además, el fármaco está comercializado en Colombia, con 6 registros sanitarios vigentes de 6, y faltan datos de seguridad y de mecanismo de acción.

**Para avanzar se necesita:**
- Obtener el mecanismo de acción confirmado de flubendazol (por ejemplo, desde DrugBank).
- Conseguir el prospecto y la información de advertencias y contraindicaciones (INVIMA), necesarios antes de cualquier evaluación de seguridad.
- Estudios preclínicos específicos de flubendazol en modelos de cáncer de vejiga (in vitro e in vivo).
- Evaluar la compatibilidad de la vía de administración (oral frente a intravesical), hoy pendiente de análisis.
- Aclarar la situación regulatoria.

<!-- review:begin co-lic-20261105-flubendazole-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria, dado que no hay registros vigentes en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-flubendazole-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los 6 registros sanitarios están cancelados; actualmente no hay productos vigentes con flubendazol" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "*(Existe además un sexto registro cancelado: 19960792, FLUBENDAZOL 300 MG, tableta, de PROCAPS S.A.)*" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

