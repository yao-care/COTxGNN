---
layout: default
title: Trabectedin
parent: Solo Predicción del Modelo (L5)
nav_order: 633
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-25
description: "Trabectedin: nueva indicación predicha, Carcinoma de mama femenino (nivel de evidencia L5). Indicación original: Trabectedina"
monitor_inn: "trabectedin"
predicted_indications: ["female breast carcinoma"]
---

# Trabectedin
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

## Trabectedina: De Indicación Registrada (Trabectedina) a Carcinoma de Mama Femenino
{: .text-alpha }

## Resumen en Una Frase

Trabectedina es un agente antitumoral de origen marino, registrado en Colombia bajo el nombre Yondelis®. El modelo TxGNN predice que podría ser efectivo para **carcinoma de mama femenino**, con **1 ensayo clínico** registrado (de farmacología, no de eficacia) y **20 publicaciones** relacionadas, incluidos estudios de Fase 2 en cáncer de mama avanzado.

<!-- review:begin co-lic-20261105-trabectedin-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Trabectedina es un agente antitumoral de origen marino, registrado en Colombia bajo el nombre Yondelis®, cuyo registro sanitario actualmente figura como cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-trabectedin-1 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Trabectedina (el registro solo consigna el nombre del principio activo, sin indicación detallada) |
| Nueva Indicación Predicha | Carcinoma de mama femenino |
| Puntaje de Predicción TxGNN | 0.9973 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción estructurado del fármaco. Según la literatura publicada, trabectedina se une al surco menor del ADN y alquila la guanina en posición N2, lo que produce roturas de doble cadena que dependen de la reparación por escisión de nucleótidos acoplada a la transcripción. Además, parece modular el microambiente tumoral al reducir los macrófagos asociados al tumor.

La relación con la nueva indicación es oncológica: trabectedina se usa en sarcoma de tejidos blandos y en cáncer de ovario recurrente sensible a platino (en combinación con doxorrubicina liposomal pegilada). Los tumores con deficiencia de recombinación homóloga, como los cánceres de mama con mutaciones en BRCA1/2, serían especialmente sensibles, lo que da un fundamento mecanístico plausible. En modelos preclínicos de cáncer de mama triple negativo también se observó que potencia el efecto antitumoral de la IL-12.

Conviene aclarar que este vínculo se apoya en publicaciones y no en datos estructurados de dianas farmacológicas. El puntaje de 0.9973 es una predicción computacional y no sustituye la evidencia clínica.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT00786838](https://clinicaltrials.gov/study/NCT00786838) | Fase 2 | Completado | 76 | Estudio simple ciego, controlado con placebo, que evalúa el efecto de una dosis única de trabectedina sobre el intervalo QT en pacientes con tumores sólidos avanzados. Es un estudio de seguridad cardíaca y no aporta evidencia directa de eficacia en cáncer de mama. |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [25239225](https://pubmed.ncbi.nlm.nih.gov/25239225/) | 2014 | Fase 2 aleatorizado | Clin Breast Cancer | Trabectedina en monoterapia en cáncer de mama avanzado tras antraciclinas y taxanos; compara dos regímenes de administración. |
| [27266804](https://pubmed.ncbi.nlm.nih.gov/27266804/) | 2016 | Fase 2 | Clin Breast Cancer | Eficacia de trabectedina (1,3 mg/m²) en cáncer de mama avanzado con receptores hormonales positivos y HER2 negativo, según la expresión del gen XPG. |
| [24692579](https://pubmed.ncbi.nlm.nih.gov/24692579/) | 2014 | Fase 2 | Ann Oncol | Actividad de trabectedina en cáncer de mama metastásico con mutaciones germinales de BRCA1/2 previamente tratado. |
| [19114300](https://pubmed.ncbi.nlm.nih.gov/19114300/) | 2009 | Fase 1 | Eur J Cancer | Trabectedina más doxorrubicina en sarcoma de tejidos blandos y cáncer de mama avanzado; población principalmente de sarcoma (evidencia indirecta). |
| [26592307](https://pubmed.ncbi.nlm.nih.gov/26592307/) | 2016 | Revisión | Expert Opin Investig Drugs | Revisión de trabectedina en cáncer de mama: inhibe la transcripción y reduce los macrófagos asociados al tumor. |
| [27710871](https://pubmed.ncbi.nlm.nih.gov/27710871/) | 2016 | Revisión | Cancer Treat Rev | Trabectedina como opción de quimioterapia en pacientes con deficiencia de BRCA. |
| [18410797](https://pubmed.ncbi.nlm.nih.gov/18410797/) | 2008 | Revisión | Semin Oncol | Agentes emergentes en cáncer de mama metastásico refractario a antraciclinas y taxanos. |
| [39777457](https://pubmed.ncbi.nlm.nih.gov/39777457/) | 2025 | Preclínico | Cancer Immunol Res | Trabectedina potencia el efecto antitumoral de la IL-12 en cáncer de mama triple negativo. |
| [24941346](https://pubmed.ncbi.nlm.nih.gov/24941346/) | 2014 | Preclínico | Eur Cytokine Netw | Efectos antiangiogénicos de trabectedina en células de cáncer de mama humano. |
| [23792433](https://pubmed.ncbi.nlm.nih.gov/23792433/) | 2013 | Preclínico | Toxicol Lett | Inducción diferencial de apoptosis en líneas celulares MCF-7 y MDA-MB-453. |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19997476 | YONDELIS® 1MG POLVO LIOFILIZADO PARA INYECCIÓN | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | TRABECTEDIN | Vigente |
| 20295654 | OSIMERTYK® 1MG POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCIÓN INYECTABLE | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | TRABECTEDIN | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Citotóxico convencional (alcaloide de origen marino que se une al ADN) |
| Riesgo de Mielosupresión | Alto: en la literatura se describe neutropenia y trombocitopenia de grado 3-4 en aproximadamente 50% y 20% de los pacientes, respectivamente; también hay toxicidad hepática |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Hemograma con diferencial, función hepática y renal, electrolitos; considerar monitoreo del intervalo QT según el estudio de ECG disponible |
| Protección en Manejo | Debe seguir las regulaciones de manejo de fármacos citotóxicos |

---

<!-- review:begin co-lf-20261225-trabectedin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Trabectedin los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 2 |
| Titular del registro | ADIUM SAS | 1 |
| Titular del registro | MSN LABS AMERICAS S.A.S | 1 |
| Descripción ATC | TRABECTEDIN | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-trabectedin-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: Se identificaron 450 interacciones potenciales. Entre las mostradas, la de mayor gravedad es con **claritromicina (Mayor)**. Otras de nivel moderado incluyen dexametasona, aprepitant, cimetidina, metronidazol, miconazol, levofloxacino, minociclina, rosuvastatina, simvastatina, pioglitazona, rosiglitazona, acarbosa, bupropión, naltrexona, orlistat, oxandrolona, oximetolona, metreleptina y ácido quenodesoxicólico. Varios de estos (por ejemplo claritromicina, aprepitant y dexametasona) son relevantes en la práctica oncológica y requieren revisión farmacéutica.

Para advertencias y contraindicaciones, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Existen estudios de Fase 2 en cáncer de mama avanzado (incluido BRCA1/2 mutado) y respaldo mecanístico, pero no hay ensayos de Fase 3 ni evidencia clínica de eficacia consolidada, y el único ensayo registrado es de seguridad cardíaca. Además, no se dispone de información de seguridad del prospecto.

<!-- review:begin co-lic-20261105-trabectedin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, el registro sanitario en Colombia está cancelado y no se dispone de información de seguridad del prospecto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-trabectedin-2 -->

**Para avanzar se necesita:**
- Revisar los resultados de los estudios de Fase 2 (PMID 25239225, 27266804 y 24692579) para valorar eficacia y seguridad en cáncer de mama
- Obtener el prospecto de INVIMA con advertencias y contraindicaciones
- Confirmar el mecanismo de acción a partir de datos estructurados (por ejemplo, DrugBank)
- Aclarar el estado regulatorio y la disponibilidad del producto en Colombia
- Definir subpoblaciones candidatas (por ejemplo, BRCA1/2 mutado o triple negativo) y un plan de monitoreo de seguridad hematológica, hepática y cardíaca

<!-- review:begin co-lic-20261105-trabectedin-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar el estado regulatorio y la disponibilidad del producto en Colombia, dado que el único registro está cancelado" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-trabectedin-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "cuyo registro sanitario actualmente figura como cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "el registro sanitario en Colombia está cancelado y" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "dado que el único registro está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

