---
layout: default
title: Cefuroxime
parent: Solo Predicción del Modelo (L5)
nav_order: 145
evidence_level: L5
indication_count: 8
monitor_inn: "Cefuroxime"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "Peptostreptococcus infectious disease", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy"]
last_modified_at: 2026-11-24
description: "Cefuroxime: nueva indicación predicha, hiperamilasemia (hyperamylasemia) (nivel de evidencia L5). Indicación original: CEFUROXIMA"
---

# Cefuroxime
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **8** 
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

## Cefuroxima: cefalosporina de segunda generación → hiperamilasemia (hyperamylasemia)
{: .text-alpha }

## Resumen en Una Frase

Cefuroxima es una cefalosporina de segunda generación que inhibe la síntesis de la pared celular bacteriana.
El modelo TxGNN predice que podría ser efectivo para **hiperamilasemia (hyperamylasemia)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata únicamente de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CEFUROXIMA |
| Nueva Indicación Predicha | hiperamilasemia (hyperamylasemia) |
| Puntaje de Predicción TxGNN | 0,9976 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Cefuroxime (traducción no oficial): «La cefuroxima es un agente bactericida que actúa mediante la inhibición de la síntesis de la pared celular bacteriana. La cefuroxima tiene actividad en presencia de algunas betalactamasas, tanto penicilinasas como cefalosporinasas, de bacterias gramnegativas y grampositivas.» Texto original en inglés: "Cefuroxime is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Cefuroxime has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: cefuroxime sodium prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a145288-733a-4966-b7ae-dc96eb103d8c), versión del 2025-03-27; consultado el 2026-11-19). Según la información conocida, cefuroxima es un antibiótico betalactámico que actúa contra bacterias inhibiendo la síntesis de su pared celular.

La hiperamilasemia es un hallazgo de laboratorio (elevación de la amilasa en sangre) y no una infección, por lo que no existe un blanco antibacteriano que la relacione con el fármaco. No se identificó un vínculo mecanístico plausible.

El puntaje alto del modelo (0,9976) refleja solo una asociación calculada por el modelo, sin respaldo en estudios reales. Por ello, esta predicción debe tratarse como una hipótesis sin sustento clínico.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20006926 | ZINNAT® TABLETAS 500 MG | TABLETA | CEFUROXIMA | Vigente |
| 20099285 | CEFUROXIMA AXETIL TABLETAS 500 MG. | TABLETA CUBIERTA CON PELICULA | CEFUROXIMA | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

## Consideraciones de Seguridad

- **Contraindicaciones o condiciones de precaución:** los datos compilados para este informe señalan relaciones de contraindicación con enfermedad renal, enfermedad hepática, enfermedad de la vesícula biliar, trastornos de la coagulación sanguínea, colitis por *Clostridium difficile*, enterocolitis necrosante perinatal, déficit congénito de protrombina y piouréter. No provienen del texto del prospecto, por lo que deben verificarse.
- **Interacciones Farmacológicas** (nivel moderado, 100 interacciones registradas; se listan algunas):
  - Antiácidos y reductores de acidez: famotidina, ranitidina, cimetidina, nizatidina, omeprazol, esomeprazol, lansoprazol, dexlansoprazol, pantoprazol, rabeprazol, hidróxido de aluminio, carbonato de calcio, magaldrato, óxido, hidróxido y carbonato de magnesio.
  - Aminoglucósidos: kanamicina, neomicina.
  - Otros: balsalazida.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existen ensayos clínicos ni publicaciones que estudien la hiperamilasemia con cefuroxima, y no hay un mecanismo plausible que explique la predicción. El nivel de evidencia es L5.

**Para avanzar se necesita:**
- Evidencia directa (preclínica o clínica) que vincule cefuroxima con la hiperamilasemia
- Datos del mecanismo de acción y del prospecto (advertencias y contraindicaciones)
- Revisión de la plausibilidad biológica antes de cualquier inversión adicional

<!-- review:begin log -->

## Registro de revisión

A continuación, el registro de verificación de esta página. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial); las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: cefuroxime sodium prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a145288-733a-4966-b7ae-dc96eb103d8c) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

