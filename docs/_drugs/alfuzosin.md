---
layout: default
title: Alfuzosin
parent: Solo Predicción del Modelo (L5)
nav_order: 36
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Alfuzosin: nueva indicación predicha, Hipertricosis universal congénita tipo Ambras (nivel de evidencia L5). Indicación original: ALFUZOSINA"
monitor_inn: "alfuzosin"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial isolated trichomegaly", "allergic urticaria", "persistent fetal circulation syndrome", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia"]
---

# Alfuzosin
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

## Alfuzosina: De Alfuzosina (indicación no detallada en el registro) a Hipertricosis Universal Congénita tipo Ambras
{: .text-alpha }

## Resumen en Una Frase

Alfuzosina es un antagonista de los receptores adrenérgicos alfa-1, registrado en Colombia bajo la marca XATRAL OD. (el texto del registro solo menciona "ALFUZOSINA", sin detallar la indicación).
El modelo TxGNN predice que podría ser efectivo para **hipertricosis universal congénita tipo Ambras**, pero **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; es únicamente una predicción del modelo.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | ALFUZOSINA (el registro no especifica la indicación) |
| Nueva Indicación Predicha | Hipertricosis universal congénita tipo Ambras |
| Puntaje de Predicción TxGNN | 1.0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Alfuzosin (traducción no oficial): «La alfuzosina es un antagonista selectivo de los adrenorreceptores alfa 1 postsinápticos, que se localizan en la próstata, la base de la vejiga, el cuello de la vejiga, la cápsula prostática y la uretra prostática.» Texto original en inglés: "Alfuzosin is a selective antagonist of post-synaptic alpha 1 -adrenoreceptors, which are located in the prostate, bladder base, bladder neck, prostatic capsule, and prostatic urethra." ([DailyMed: Uroxatral (alfuzosin hcl) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9fc7f119-f36b-44cf-945d-940160f3afe3), versión del 2024-12-05; consultado el 2026-11-19). Por farmacología general, la alfuzosina bloquea los receptores adrenérgicos alfa-1, con selectividad por el tracto urogenital, y se usa en síntomas urinarios por hiperplasia prostática benigna.

No se ha identificado un vínculo mecanístico plausible con la hipertricosis de Ambras, una enfermedad congénita asociada a reordenamientos cromosómicos que afectan la regulación de TRPS1. El puntaje alto (1.0000) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni clínica.

Cabe señalar que algunos agentes vasodilatadores (por ejemplo, minoxidil) se asocian con hipertricosis como efecto adverso. Si existiera una señal capilar para la alfuzosina, sería más bien una dirección de efecto adverso que terapéutica. En conjunto, la predicción debe considerarse especulativa.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin co-lic-20261105-alfuzosin-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Fabricante: Sanofi-Aventis de Colombia S.A. No hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-alfuzosin-2 -->

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19908750 | XATRAL OD. | TABLETA DE LIBERACION PROLONGADA | ALFUZOSINA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (relaciones fármaco-enfermedad del grafo de conocimiento, no texto de prospecto): atrofia multisistémica, síndrome de taquicardia ortostática postural, hipotensión ortostática, síndrome de QT largo (incluido el familiar), torsades de pointes, insuficiencia hepática, enfermedad hepática, enfermedad de la vesícula biliar, trastornos hipotensivos y síndrome de iris flácido intraoperatorio.
- **Interacciones farmacológicas**: se identificaron 198 interacciones. Entre las de nivel **mayor** figuran **cisaprida, claritromicina y dolasetrón** (riesgo relacionado con prolongación del QT y/o inhibición metabólica). Hay además numerosas interacciones moderadas (por ejemplo, famotidina, aprepitant, bupropión, inhibidores de SGLT2 como canagliflozina, dapagliflozina y empagliflozina, levofloxacino, granisetrón y laxantes osmóticos). La cimetidina es de nivel menor.
- La hipotensión sistémica es un riesgo relevante, sobre todo en poblaciones vulnerables como los neonatos.

Para advertencias y contraindicaciones del prospecto, consultar el prospecto oficial.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (nivel L5), sin ensayos ni publicaciones, y no existe plausibilidad mecanística para una enfermedad genética congénita.

<!-- review:begin co-lic-20261031-alfuzosin-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "La predicción se basa solo en el modelo (nivel L5), sin ensayos ni publicaciones, y no existe plausibilidad mecanística para una enfermedad genética congénita. Además, el producto solo tiene un registro cancelado en Colombia y el perfil de seguridad incluye riesgos cardiovasculares relevantes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-alfuzosin-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción confirmados (DrugBank)
- Revisión del prospecto de INVIMA (advertencias y contraindicaciones)
- Evidencia preclínica o de mecanismo que vincule el bloqueo alfa-1 con la biología de la hipertricosis
- Evaluación de las demás predicciones del listado (todas con nivel L5) para identificar candidatos con mayor plausibilidad biológica
- Aclarar la situación regulatoria

<!-- review:begin co-lic-20261105-alfuzosin-3 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Aclarar la situación regulatoria, ya que no hay registros vigentes en Colombia" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-alfuzosin-3 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Además, el producto solo tiene un registro cancelado en Colombia y el perfil de seguridad incluye riesgos cardiovasculares relevantes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Fabricante: Sanofi-Aventis de Colombia S.A. No hay registros vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "ya que no hay registros vigentes en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Uroxatral (alfuzosin hcl) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9fc7f119-f36b-44cf-945d-940160f3afe3) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

