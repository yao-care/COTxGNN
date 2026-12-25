---
layout: default
title: Aprepitant
parent: Solo Predicción del Modelo (L5)
nav_order: 62
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Aprepitant: nueva indicación predicha, Síndrome nefrogénico de antidiuresis inapropiada (nivel de evidencia L5). Indicación original: No disponible"
monitor_inn: "APREPITANT"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "hypertrichosis (disease)", "pulmonary hypertension", "leprosy", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "kyphoscoliotic heart disease", "syndrome with a Dandy-Walker malformation as major feature", "subarachnoid hemorrhage (disease)", "isolated genetic hair shaft abnormality"]
---

# Aprepitant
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

## Aprepitant: De Indicación Registrada (sin texto descriptivo) a Síndrome Nefrogénico de Antidiuresis Inapropiada
{: .text-alpha }

## Resumen en Una Frase

Aprepitant es un antagonista del receptor NK1 registrado en Colombia bajo el nombre comercial EMEND®; el texto de indicación del registro sanitario solo repite el nombre del principio activo, por lo que no se dispone de una indicación original descrita.
El modelo TxGNN predice que podría ser efectivo para **síndrome nefrogénico de antidiuresis inapropiada (NSIAD)**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección, de modo que se trata de una predicción puramente computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No disponible (el registro INVIMA solo indica "APREPITANT") |
| Nueva Indicación Predicha | Síndrome nefrogénico de antidiuresis inapropiada |
| Puntaje de Predicción TxGNN | 0.9997 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Aprepitant es un antagonista del receptor NK1 de la sustancia P. Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Aprepitant (traducción no oficial): «El aprepitant es un antagonista selectivo y de alta afinidad de los receptores de la sustancia P/neurocinina 1 (NK 1 ) humanos. El aprepitant tiene poca o ninguna afinidad por los receptores de serotonina (5-HT 3 ), de dopamina y de corticosteroides. Se ha demostrado en modelos animales que el aprepitant inhibe la emesis inducida por agentes quimioterápicos citotóxicos, como el cisplatino, mediante acciones centrales.» Texto original en inglés: "Aprepitant is a selective high-affinity antagonist of human substance P/neurokinin 1 (NK 1 ) receptors. Aprepitant has little or no affinity for serotonin (5-HT 3 ), dopamine, and corticosteroid receptors. Aprepitant has been shown in animal models to inhibit emesis induced by cytotoxic chemotherapeutic agents, such as cisplatin, via central actions." ([DailyMed: Cinvanti (aprepitant) prescribing information, Heron Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4c218d3a-a508-4abc-9ed8-a6e8e191d1b4), versión del 2026-04-01; consultado el 2026-11-19).

Existen reportes de que la señalización sustancia P/NK1 puede modular vías relacionadas con la vasopresina y el manejo renal del agua, lo que ofrece un vínculo mecanístico débil con el NSIAD. Sin embargo, no existe una relación establecida con las mutaciones activadoras del receptor V2 que causan esta enfermedad.

En resumen, el puntaje de TxGNN es alto (0.9997), pero es una predicción puramente computacional, sin ensayos ni literatura de respaldo. Debe tratarse como una hipótesis que requiere validación preclínica antes de cualquier consideración clínica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta indicación.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19945183 | EMEND® 80 MG/125 MG | CAPSULA DURA | APREPITANT | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-aprepitant-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Aprepitant los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA DURA | 1 |
| Titular del registro | MERCK SHARP & DOHME LLC | 1 |
| Descripción ATC | APREPITANT | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-aprepitant-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones (según grafo de conocimiento, no según prospecto)**: el grafo de conocimiento TxGNN (PrimeKG) asocia aprepitant con contraindicación en **insuficiencia hepática**.
- **Interacciones Farmacológicas**: se identificaron 100 interacciones registradas. Entre las de mayor gravedad (nivel Mayor) se encuentran:
  - Fentanilo
  - Alfentanilo
  - Acalabrutinib

  Entre las de nivel Moderado se incluyen paclitaxel, abemaciclib, nifedipino, ibuprofeno, levonorgestrel, hidrocortisona, albendazol, fluvoxamina, fosamprenavir, fosfenitoína, fostamatinib y gefitinib. La carga de interacciones, vinculada al metabolismo por CYP3A4, es una preocupación práctica en pacientes polimedicados.

Para advertencias y contraindicaciones del prospecto, consultar el documento oficial.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción tiene un puntaje alto en TxGNN, pero no cuenta con ensayos clínicos, literatura ni un mecanismo plausible establecido (nivel L5).

<!-- review:begin co-lic-20261105-aprepitant-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción tiene un puntaje alto en TxGNN, pero no cuenta con ensayos clínicos, literatura ni un mecanismo plausible establecido (nivel L5). Además, el producto no tiene registro sanitario vigente en Colombia." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-aprepitant-2 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción y análisis mecanístico específico de la vía NK1/vasopresina en NSIAD
- Estudios preclínicos o de mecanismo que respalden la hipótesis
- Obtención y revisión del prospecto de INVIMA (advertencias y contraindicaciones)
- Evaluación del riesgo de interacciones (CYP3A4) y de la contraindicación en insuficiencia hepática

<!-- review:begin co-lic-20261031-aprepitant-1 -->

> **Corrección de revisión (2026-10-31)**: Texto original: "Aclarar la situación regulatoria (registro cancelado) y la compatibilidad de vía de administración / Evaluación del riesgo de interacciones (CYP3A4) y de la contraindicación en insuficiencia hepática" Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-10-31. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261031-aprepitant-1 -->

---

### Nota sobre otras indicaciones predichas

Las demás predicciones del modelo (hipertricosis, hipertensión pulmonar, lepra, hemorragia subaracnoidea, entre otras) también están en nivel L5 y recomendación Hold. En hipertensión pulmonar, la única publicación recuperada (PMID 28261651, un ensayo de fase I de pazopanib con cisplatino) no es relevante para aprepitant ni para esa enfermedad.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-10-31 | Eliminado: "Aclarar la situación regulatoria (registro cancelado) y la compatibilidad de vía de administración" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Además, el producto no tiene registro sanitario vigente en Colombia" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Cinvanti (aprepitant) prescribing information, Heron Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4c218d3a-a508-4abc-9ed8-a6e8e191d1b4) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

