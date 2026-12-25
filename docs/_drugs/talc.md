---
layout: default
title: Talc
parent: Solo Predicción del Modelo (L5)
nav_order: 603
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Talc: nueva indicación predicha, Enfermedad trombótica (nivel de evidencia L5). En Colombia, registros sanitarios del INVIMA: 1 (vigentes: 1)"
monitor_inn: "talc"
drugbank_id: DB09511
predicted_indications: ["thrombotic disease", "exostosis", "rheumatoid arthritis", "bronchitis", "heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "vein disease", "fibromyalgia", "myositis fibrosa"]
---

# Talc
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

## Talco: De Clindamicina (registro sanitario) a Enfermedad Trombótica
{: .text-alpha }

## Resumen en Una Frase

El registro sanitario colombiano asociado a este candidato corresponde a un producto de clindamicina en cápsulas, aunque el principio activo identificado en los datos es el talco. El modelo TxGNN predice que podría ser efectivo para la **enfermedad trombótica**, pero **no hay ensayos clínicos** y las 11 publicaciones recuperadas describen al talco como causa de daño trombótico y embólico, no como tratamiento.

<!-- review:begin co-lic-20261105-talc-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "El registro sanitario colombiano asociado a este candidato corresponde a un producto de clindamicina en cápsulas (cuyo registro está cancelado), aunque el principio activo identificado en los datos es el talco." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-talc-1 -->

<!-- review:begin co-lic-20261201y-talc-3 -->

> **Nota de revisión (2026-12-01)**: La indicación original citada aquí corresponde a un producto de varios componentes (CLINDAMICINA 300 MG CÁPSULA), en el que Talc es solo un componente; no es una indicación aprobada del propio fármaco (véase el Resumen rápido). Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201y-talc-3 -->

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad trombótica |
| Puntaje de Predicción TxGNN | 0.9985 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

<!-- review:begin co-lic-20261201y-talc-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Indicación Original / CLINDAMICINA (texto del registro; no describe una indicación clínica específica)" El texto anterior era la indicación o el ATC de un producto de varios componentes (CLINDAMICINA 300 MG CÁPSULA), en el que Talc es solo uno de los componentes; los datos locales no tienen un producto propio de este fármaco con indicación. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201y-talc-1 -->

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Talc (traducción no oficial): «Se considera que el talco instilado en la cavidad pleural provoca una reacción inflamatoria. Esta reacción favorece la adherencia de la pleura visceral y la parietal para impedir la reacumulación de aire o líquido pleural.» Texto original en inglés: "Talc instilled into the pleural cavity is thought to result in an inflammatory reaction. This reaction promotes adherence of the visceral and parietal pleura to prevent reaccumulation of pleural air or fluid." ([DailyMed: Steritalc 2G (talc) prescribing information, Novatech SA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c94e51d9-beef-4b06-e053-2a95a90a754a), versión del 2025-06-25; consultado el 2026-11-19). Además, el único registro sanitario local corresponde a clindamicina, un antibiótico, y no guarda relación evidente con el talco ni con la enfermedad trombótica.

La literatura recuperada indica que el talco **causa** enfermedad trombótica y embólica, no que la trate. El talco inyectado por vía intravenosa (por ejemplo, en tabletas trituradas usadas por personas que consumen drogas) produce granulomatosis pulmonar, hipertensión pulmonar angiotrombótica y microembolización retiniana y cerebral. La dirección del efecto es dañina.

El alto puntaje del modelo probablemente es un artefacto de proximidad en la red de conocimiento: el talco se asocia con patología vascular y pleural, pero esa asociación no implica beneficio terapéutico. Por ello, el reposicionamiento no está respaldado.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [7756380](https://pubmed.ncbi.nlm.nih.gov/7756380/) | 1995 | Revisión | Current Opinion in Oncology | Complicaciones intratorácicas del cáncer; el síndrome de vena cava superior por trombosis aumenta con los catéteres venosos |
| [41646593](https://pubmed.ncbi.nlm.nih.gov/41646593/) | 2026 | Reporte de caso | Cureus | Neumotórax recurrente tras neumonectomía manejado con soporte ECMO |
| [7387487](https://pubmed.ncbi.nlm.nih.gov/7387487/) | 1980 | Reporte de caso | Archives of Neurology | Síndrome medular medial con infartos y granulomatosis sistémica por talco en una consumidora de drogas |
| [35648447](https://pubmed.ncbi.nlm.nih.gov/35648447/) | 2022 | Reporte de caso | Texas Heart Institute Journal | Síndrome de Trousseau con neoplasia oculta de colon y síndrome de Lynch |
| [8537192](https://pubmed.ncbi.nlm.nih.gov/8537192/) | 1995 | Observacional | International Ophthalmology | Zona avascular foveal ampliada en oclusión de rama venosa; se menciona la retinopatía por talco |
| [6893924](https://pubmed.ncbi.nlm.nih.gov/6893924/) | 1981 | Reporte de caso | Arch Pathol Lab Med | Embolia pulmonar y granulomatosis por celulosa inyectada; la lesión vascular principal es la trombosis |
| [4854601](https://pubmed.ncbi.nlm.nih.gov/4854601/) | 1974 | Serie de casos | J Can Assoc Radiol | Granulomatosis por talco e hipertensión pulmonar angiotrombótica en adictos |
| [4692998](https://pubmed.ncbi.nlm.nih.gov/4692998/) | 1973 | Reporte de caso | Am J Med Sci | Microembolización retiniana y cerebral por talco |
| [1784766](https://pubmed.ncbi.nlm.nih.gov/1784766/) | 1991 | Serie de casos | Rev Clin Esp | Granulomatosis pulmonar angiotrombótica en usuarios de drogas intravenosas; el talco provoca fenómenos trombóticos |
| [8010794](https://pubmed.ncbi.nlm.nih.gov/8010794/) | 1994 | Serie de casos | Ann Thorac Surg | Cirugía toracoscópica para quilotórax (tangencial a la indicación) |

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20270123 | CLINDAMICINA 300 MG CÁPSULA | CAPSULA DURA | CLINDAMICINA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-talc-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Talc los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 1 |
| Titular del registro | LABORATORIO PROFESIONAL FARMACEUTICO S.A.S. - LABORATORIOS LAPROFF S.A.S. | 1 |
| Descripción ATC | CLINDAMICINA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-talc-1 -->

## Consideraciones de Seguridad

- **Daño documentado en la literatura**: el talco por vía intravenosa se asocia con granulomatosis pulmonar, hipertensión pulmonar angiotrombótica y microembolización retiniana y cerebral. Los hallazgos respiratorios por inhalación (bronquitis, estenosis de vía aérea) también son relevantes para otras indicaciones predichas.

Para advertencias, contraindicaciones e interacciones del producto registrado, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos y la literatura disponible muestra que el talco es causa de eventos trombóticos y embólicos, por lo que el puntaje de 0.9985 parece un artefacto del modelo. Las demás indicaciones predichas (exostosis, artritis reumatoide, bronquitis, deficiencias de factores de coagulación, enfermedad venosa, fibromialgia, miositis fibrosa) tampoco cuentan con evidencia terapéutica; en bronquitis y enfermedad venosa la evidencia apunta a daño.

**Para avanzar se necesita:**
- Aclarar la inconsistencia entre el principio activo (talco) y el registro sanitario asociado (clindamicina).
- Datos del mecanismo de acción desde DrugBank.
- Prospecto del INVIMA con advertencias y contraindicaciones.
- Evidencia clínica o preclínica que demuestre un efecto terapéutico, no dañino, en la indicación propuesta; de lo contrario, descartar el candidato.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "(cuyo registro está cancelado)" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Steritalc 2G (talc) prescribing information, Novatech SA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c94e51d9-beef-4b06-e053-2a95a90a754a) |
| 2026-12-01 | Indicación Original: «CLINDAMICINA (texto del registro; no des» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | description: «CLINDAMICINA» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | note: El registro sanitario colombiano asociad | Nota añadida | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

