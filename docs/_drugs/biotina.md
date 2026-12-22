---
layout: default
title: Biotina
parent: Solo Predicción del Modelo (L5)
nav_order: 121
evidence_level: L5
indication_count: 2
drugbank_id: DB00121
monitor_inn: "Biotin"
predicted_indications: ["dyspepsia", "gastroparesis (disease)"]
last_modified_at: 2026-12-22
description: "Biotina: nueva indicación predicha, Dispepsia (dyspepsia) (nivel de evidencia L5). Indicación original: MULTIVITAMINAS Y ELEMENTOS TRAZA"
---

# Biotina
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

## Biotina: Dispepsia (dyspepsia)
{: .text-alpha }

## Resumen en Una Frase

La biotina es una vitamina del grupo B que actúa como cofactor de varias enzimas del metabolismo.
El modelo TxGNN predice que podría ser útil para la **Dispepsia (dyspepsia)**,
pero **no hay ensayos clínicos** y **ninguna de las 6 publicaciones** recuperadas evalúa la biotina como tratamiento de esta enfermedad.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | MULTIVITAMINAS Y ELEMENTOS TRAZA; COMBINACIONES |
| Nueva Indicación Predicha | Dispepsia (dyspepsia) |
| Puntaje de Predicción TxGNN | 0.9943 |
| Nivel de Evidencia | L5 (solo predicción del modelo) |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 3) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Por ahora, la predicción tiene poco sustento biológico. Los datos recopilados no incluyen información detallada sobre el mecanismo de acción. Según el conocimiento farmacológico general, la biotina es cofactor de las carboxilasas que participan en la síntesis de ácidos grasos, la gluconeogénesis y el catabolismo de aminoácidos.

No se encontró evidencia que relacione estas funciones con la motilidad gástrica, la secreción de ácido o la sensibilidad visceral, que son procesos relevantes en la dispepsia.

El puntaje de TxGNN es un resultado computacional y no constituye evidencia clínica. Además, los productos registrados en los datos locales son formulaciones multivitamínicas, por lo que no permiten sacar conclusiones sobre el uso de la biotina sola.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Ninguna de estas publicaciones demuestra que la biotina sea eficaz contra la dispepsia. Los hallazgos se basan en los resúmenes disponibles, que en algunos casos están incompletos.

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [15863846](https://pubmed.ncbi.nlm.nih.gov/15863846/) | 2005 | Reporte de caso | The Journal of Dermatology | Lactante de 5 meses, con diagnóstico neonatal de dispepsia y alimentado solo con fórmula de aminoácidos, presentó deficiencia de biotina con lesiones cutáneas. No evalúa la biotina como tratamiento de la dispepsia. |
| [21695955](https://pubmed.ncbi.nlm.nih.gov/21695955/) | 2011 | Estudio clínico (diseño no especificado) | Eksperimental'naia i Klinicheskaia Gastroenterologiia | Evaluó en 50 pacientes con enfermedad broncopulmonar un suplemento con prebióticos, vitaminas (entre ellas biotina) y minerales para alteraciones de la microbiota durante el uso de antibióticos. No estudia la dispepsia ni aísla el efecto de la biotina. |
| [25110039](https://pubmed.ncbi.nlm.nih.gov/25110039/) | 2014 | Observacional (tejido) | International Journal of Molecular Medicine | Examinó células endocrinas del antro gástrico en pacientes con síndrome de intestino irritable. No muestra una evaluación terapéutica de la biotina. |
| [24891930](https://pubmed.ncbi.nlm.nih.gov/24891930/) | 2014 | Observacional (tejido) | World Journal of Gastrointestinal Endoscopy | Estudió células endocrinas de la mucosa oxíntica del estómago en pacientes con síndrome de intestino irritable. No muestra una evaluación terapéutica de la biotina. |
| [11304845](https://pubmed.ncbi.nlm.nih.gov/11304845/) | 2001 | Observacional (tejido e in vitro) | Journal of Clinical Pathology | Investigó la interleucina 10 en la gastritis asociada a *Helicobacter pylori*. No muestra una evaluación terapéutica de la biotina. |
| [10354275](https://pubmed.ncbi.nlm.nih.gov/10354275/) | 1999 | Observacional (tejido) | Kidney International | Analizó la mucosa del intestino delgado en pacientes con nefropatía por IgA. No muestra una evaluación terapéutica de la biotina. |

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

## Consideraciones de Seguridad

Consultar el prospecto para información de seguridad.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción no cuenta con ensayos clínicos, con estudios que evalúen la biotina en la dispepsia ni con un mecanismo establecido. La segunda predicción del modelo, gastroparesia (puntaje 0,9942), tampoco tiene estudios que la respalden.

**Para avanzar se necesita:**
- Obtener el prospecto aprobado por INVIMA y revisar advertencias y contraindicaciones. Este vacío impide iniciar la evaluación de seguridad.
- Completar los datos del mecanismo de acción (por ejemplo, desde DrugBank) y analizar si existe un vínculo plausible con la función gástrica.
- Buscar de forma específica estudios de biotina sola en dispepsia, preclínicos o clínicos.
- Si aparece una señal, definir la dosis y la vía de administración adecuadas para este uso.
## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

