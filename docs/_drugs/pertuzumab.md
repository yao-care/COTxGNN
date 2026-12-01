---
layout: default
title: Pertuzumab
parent: Solo Predicción del Modelo (L5)
nav_order: 510
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "PERTUZUMAB"
predicted_indications: ["ectomesenchymoma", "malignant cutaneous granular cell skin tumor", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma"]
description: "Pertuzumab: nueva indicación predicha, Ectomesenchymoma (nivel de evidencia L5). Indicación original: PERTUZUMAB Y TRASTUZUMAB"
---

# Pertuzumab
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **6** 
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

## Pertuzumab: Ectomesenchymoma
{: .text-alpha }

## Resumen en Una Frase

Pertuzumab es un anticuerpo monoclonal dirigido contra HER2, utilizado originalmente (solo y combinado con trastuzumab) para el tratamiento del cáncer de mama HER2-positivo.
El modelo TxGNN predice que podría ser efectivo para el **ectomesenquimoma**,
con **1 ensayo clínico** y **20 publicaciones** que actualmente respaldan esta dirección. Cabe aclarar que se trata más de una coincidencia de subtipo dentro de una indicación ya establecida que de un reposicionamiento propiamente dicho.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | PERTUZUMAB Y TRASTUZUMAB; PERTUZUMAB |
| Nueva Indicación Predicha | Ectomesenchymoma |
| Puntaje de Predicción TxGNN | 0.9971 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 3 de 3) |
| Número de Registros Sanitarios | 3 (vigentes: 3) |
| Decisión Recomendada | Proceed with Guardrails |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Pertuzumab (traducción no oficial): «El pertuzumab se dirige al dominio de dimerización extracelular (subdominio II) de la proteína del receptor 2 del factor de crecimiento epidérmico humano (HER2) y, de este modo, bloquea la heterodimerización dependiente de ligando de HER2 con otros miembros de la familia HER, incluidos EGFR, HER3 y HER4. Como resultado, el pertuzumab inhibe la señalización intracelular iniciada por ligando a través de dos vías de señalización principales: la de la proteína cinasa activada por mitógenos (MAP) y la de la fosfoinositida 3-cinasa (PI3K).» Texto original en inglés: "Pertuzumab targets the extracellular dimerization domain (Subdomain II) of the human epidermal growth factor receptor 2 protein (HER2) and, thereby, blocks ligand-dependent heterodimerization of HER2 with other HER family members, including EGFR, HER3, and HER4. As a result, pertuzumab inhibits ligand-initiated intracellular signaling through two major signal pathways, mitogen-activated protein (MAP) kinase, and phosphoinositide 3-kinase (PI3K)." ([DailyMed: Perjeta (pertuzumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=17f85d17-ab71-4f5b-9fe3-0b8c822f69ff), versión del 2026-04-30; consultado el 2026-11-19). Según la información conocida, pertuzumab se une al dominio extracelular de dimerización de HER2 (subdominio II) y bloquea la heterodimerización HER2/HER3, lo que suprime las vías de señalización PI3K/AKT y MAPK. Es complementario a trastuzumab y su eficacia en cáncer de mama HER2-positivo está comprobada.

La nueva indicación predicha corresponde a tumores HER2-positivos que además expresan receptor de progesterona (HR+/HER2+). En este subgrupo existe interacción cruzada entre la señalización de HER2 y la vía endocrina, por lo que el bloqueo dual de HER2, a veces combinado con terapia endocrina, resulta mecanísticamente coherente.

Es importante notar que pertuzumab ya es tratamiento estándar en cáncer de mama HER2-positivo. La predicción, por tanto, refleja la coincidencia con un subtipo de la indicación aprobada y no un uso completamente nuevo.

---

## Evidencia de Ensayos Clínicos

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT04629846](https://clinicaltrials.gov/study/NCT04629846) | Fase 3 | Completado | 517 | Ensayo aleatorizado, doble ciego, de equivalencia del biosimilar QL1209 frente a pertuzumab de referencia, con trastuzumab y docetaxel, en cáncer de mama temprano o localmente avanzado HER2-positivo y ER/PR-negativo. Aporta evidencia de Fase 3 en población HER2-positiva, pero no es un estudio de eficacia estratificado por PR. |

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | ECA | Lancet Oncol | NeoSphere: análisis a 5 años de pertuzumab y trastuzumab neoadyuvantes en cáncer de mama HER2-positivo (supervivencia libre de progresión, libre de enfermedad y seguridad) |
| [37166817](https://pubmed.ncbi.nlm.nih.gov/37166817/) | 2023 | ECA | JAMA Oncol | WSG-TP-II: terapia endocrina más trastuzumab y pertuzumab frente a quimioterapia desescalada en cáncer de mama HR+/HER2+ |
| [42150145](https://pubmed.ncbi.nlm.nih.gov/42150145/) | 2026 | ECA | J Clin Oncol | Análisis de supervivencia de WSG TP-II en cáncer de mama temprano HR+/HER2+ |
| [41109527](https://pubmed.ncbi.nlm.nih.gov/41109527/) | 2026 | ECA | Ann Oncol | TOUCH (fase II): palbociclib + letrozol frente a paclitaxel semanal, ambos con trastuzumab + pertuzumab, en cáncer de mama temprano HR+/HER2+ |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | ECA | Ann Oncol | WSG-ADAPT HER2+/HR-: bloqueo dual neoadyuvante de 12 semanas con o sin paclitaxel |
| [38906970](https://pubmed.ncbi.nlm.nih.gov/38906970/) | 2024 | ECA | Br J Cancer | Equivalencia fase III del biosimilar QL1209 frente a pertuzumab de referencia en población HER2+/ER/PR-negativa |
| [41401771](https://pubmed.ncbi.nlm.nih.gov/41401771/) | 2026 | ECA | ESMO Open | Equivalencia fase III del biosimilar TQB2440 frente a pertuzumab de referencia |
| [35640077](https://pubmed.ncbi.nlm.nih.gov/35640077/) | 2022 | Guía | J Clin Oncol | Actualización de la guía ASCO sobre terapia sistémica en cáncer de mama avanzado HER2-positivo |
| [27057657](https://pubmed.ncbi.nlm.nih.gov/27057657/) | 2016 | Revisión | Cancer Treat Rev | Panorama del cáncer de mama HR+/HER2+ y la interacción entre ambas vías |
| [40983817](https://pubmed.ncbi.nlm.nih.gov/40983817/) | 2025 | Revisión | Breast Cancer | Avances en las vías de señalización y la traslación clínica del cáncer de mama HR+/HER2+ |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20060320 | PERJETA® 420 MG/14 ML SOLUCIÓN CONCENTRADA PARA INFUSIÓN | SOLUCIÓN CONCENTRADA PARA INFUSIÓN | PERTUZUMAB | Vigente |
| 20195789 | PHESGO® 1200 MG/600 MG | SOLUCION INYECTABLE | PERTUZUMAB Y TRASTUZUMAB | Vigente |
| 20195976 | PHESGO® 600MG/600MG | SOLUCION INYECTABLE | PERTUZUMAB Y TRASTUZUMAB | Vigente |

Se muestran los 3 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

## Citotoxicidad

| Item | Contenido |
|------|------|
| Clasificación de Citotoxicidad | Terapia dirigida (anticuerpo monoclonal anti-HER2); no es un citotóxico convencional |
| Riesgo de Mielosupresión | Consultar las advertencias y precauciones del prospecto (la mielosupresión asociada a los regímenes suele provenir de la quimioterapia concomitante, como docetaxel) |
| Clasificación de Emetogenicidad | Consultar las advertencias y precauciones del prospecto |
| Items de Monitoreo | Función cardíaca (FEVI), confirmación del estado HER2, hemograma cuando se combine con quimioterapia |
| Protección en Manejo | Consultar las advertencias y precauciones del prospecto |

---

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se registraron 2 entradas. Con **idelalisib** hay una interacción de nivel moderado. La segunda entrada corresponde a la farmacología del blanco (receptor ERBB2/HER2), no a una interacción con otro fármaco.
- **Monitoreo cardíaco**: las salvaguardas propuestas incluyen vigilar la fracción de eyección del ventrículo izquierdo (FEVI) y confirmar la positividad de HER2. Los estudios de seguridad cardíaca TRYPHAENA y BERENICE respaldan este enfoque.

Para advertencias y contraindicaciones detalladas, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Proceed with Guardrails**

**Justificación:**
Existe un ensayo de Fase 3 completado y varios ECA publicados (NeoSphere, WSG-TP-II, TOUCH) en cáncer de mama HR+/HER2+, lo que sustenta el nivel L1. No obstante, el único ensayo registrado es un estudio de equivalencia de biosimilar en población ER/PR-negativa, por lo que la evidencia específica en PR-positivo proviene sobre todo de la literatura.

<!-- review:begin co-lic-20261105-pertuzumab-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "No obstante, el único ensayo registrado es un estudio de equivalencia de biosimilar en población ER/PR-negativa, por lo que la evidencia específica en PR-positivo proviene sobre todo de la literatura. Además, los tres registros sanitarios en Colombia están cancelados." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-pertuzumab-1 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones), actualmente sin datos.
- Completar los datos del mecanismo de acción desde DrugBank.
- Aclarar la situación regulatoria: el medicamento está comercializado en Colombia y cuenta con 3 registros vigentes; habría que confirmar su situación regulatoria antes de cualquier uso.
- Confirmar la positividad de HER2 y establecer un plan de monitoreo de FEVI.
- Evaluar la coadministración de terapia endocrina en enfermedad HR+.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, los tres registros sanitarios en Colombia están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Perjeta (pertuzumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=17f85d17-ab71-4f5b-9fe3-0b8c822f69ff) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

