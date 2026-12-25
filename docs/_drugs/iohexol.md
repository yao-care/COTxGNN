---
layout: default
title: Iohexol
parent: Solo Predicción del Modelo (L5)
nav_order: 352
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-25
description: "Iohexol: nueva indicación predicha, Insomnio (nivel de evidencia L5). Indicación original: IOHEXOL"
monitor_inn: "IOHEXOL"
predicted_indications: ["insomnia (disease)", "anxiety"]
---

# Iohexol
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

## Iohexol: De Medio de Contraste Radiológico a Insomnio
{: .text-alpha }

## Resumen en Una Frase

Iohexol es un medio de contraste yodado no iónico, utilizado en estudios de imagen radiológica; en el registro sanitario colombiano su indicación aparece simplemente como "IOHEXOL".
El modelo TxGNN predice que podría ser efectivo para **insomnio**, pero no existen **ensayos clínicos** ni **publicaciones** que respalden esta dirección.
La predicción se considera un artefacto del modelo, sin evidencia real que la sustente.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | IOHEXOL (el registro no detalla una indicación clínica; corresponde a un medio de contraste radiológico) |
| Nueva Indicación Predicha | Insomnio |
| Puntaje de Predicción TxGNN | 0.9987 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Iohexol (traducción no oficial): «Los átomos de yodo del iohexol atenúan los rayos X en proporción directa a la concentración de iohexol. Dado que la concentración varía con el tiempo, el iohexol proporciona un contraste de imagen dependiente del tiempo que puede ayudar a visualizar las estructuras corporales.» Texto original en inglés: "The iodine atoms in iohexol provide attenuation of X-rays in direct proportion to the concentration of iohexol. Since concentration changes over time, iohexol provides time-dependent image contrast which may assist in visualizing body structures." ([DailyMed: Omnipaque (iohexol) prescribing information, Medical Purchasing Solutions, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=508c42eb-f5e5-44f1-e063-6294a90a4d1f), versión del 2026-04-28; consultado el 2026-11-19). Según la información conocida, iohexol es un medio de contraste yodado no iónico, farmacológicamente inerte, que se utiliza para visualizar estructuras en estudios radiológicos y no actúa sobre dianas del sistema nervioso central.

No se identifica una relación plausible entre su uso original (imagenología diagnóstica) y el tratamiento del insomnio. No existe un mecanismo conocido por el cual un agente de contraste pueda intervenir en la regulación del sueño.

El puntaje muy alto del modelo (0.9987) parece ser un artefacto del modelo TxGNN (aprendizaje profundo): no hay mecanismo plausible, ensayos clínicos ni literatura de apoyo. Por ello, la predicción debe tomarse con mucha cautela.

**Otra predicción del modelo: ansiedad (puntaje 0.9925).** Tampoco existe un vínculo farmacológico creíble. La literatura recuperada menciona la ansiedad solo como contexto del procedimiento o como efecto adverso (por ejemplo, tras mielografía), no como un resultado terapéutico. Su nivel de evidencia también es L5 y la recomendación es Hold.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para insomnio.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para insomnio.

---

<!-- review:begin co-lt-20261225-iohexol-1 -->

## Ensayos Clínicos Registrados en Colombia

Esta tabla recoge los ensayos clínicos de tipo intervencional registrados en ClinicalTrials.gov que indican Iohexol como intervención y que tienen al menos un centro de investigación en Colombia. Se diferencia de la sección «Evidencia de Ensayos Clínicos» de esta página, que trata los ensayos de las indicaciones predichas por el modelo sin filtrar por país; esta tabla responde a otra pregunta: si este medicamento tiene ensayos registrados en Colombia. Los títulos de los ensayos y los nombres de los centros se copian del registro original y no se traducen. El registro de un ensayo no es prueba de que el medicamento funcione para esa indicación y no modifica el nivel de evidencia ni las recomendaciones de esta página.

| Número de registro | Título del ensayo | Fase | Estado | Participantes | Centros de investigación en Colombia | Periodo |
|------|------|------|------|------|------|------|
| [NCT01984411](https://clinicaltrials.gov/study/NCT01984411) | Comparison of Vascular Access for Radial and Femoral Completion of Diagnostic Cardiac Catheterization | Phase 3 | Completed | 220 | Clinica General del Norte | 2013-01 – 2013-08 |

Fuente: ClinicalTrials.gov (filtro AREA[LocationCountry]Colombia AND AREA[StudyType]INTERVENTIONAL). Se encontraron 1 registros; la tabla muestra 1, ordenados por fase y número de participantes. Consultado el 2026-12-25

<!-- review:end co-lt-20261225-iohexol-1 -->

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20139023 | IOHEXOL INYECCION300MG/ML | SOLUCION INYECTABLE | IOHEXOL | Vigente |
| 20258872 | NIOSPECT 647 MG / ML (EQUIVALENTE A 300 MG DE YODO / ML) | SOLUCION INYECTABLE | IOHEXOL | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Entre los titulares de los registros figura Unique Pharmaceutical Laboratories.

<!-- review:begin co-lic-20261105-iohexol-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "El fabricante del único registro es Unique Pharmaceutical Laboratories. No hay registros vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Actualizado el 2026-11-25 según los datos del INVIMA (registros agregados). Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-iohexol-1 -->

---

<!-- review:begin co-lf-20261225-iohexol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Iohexol los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 2 |
| Titular del registro | UNIQUE PHARMACEUTICAL LABORATORIES | 1 |
| Titular del registro | ADVANOV PHARMA PVT. LTD | 1 |
| Descripción ATC | IOHEXOL | 2 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-iohexol-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: Se identificaron 100 interacciones en total. Entre las revisadas, la gran mayoría son de nivel **Mayor** y una de nivel Moderado (manitol). Las principales son:
  - Corticosteroides: hidrocortisona, dexametasona, betametasona, triamcinolona
  - Metformina
  - Anfotericina B (incluida la formulación de complejo lipídico)
  - Aminoglucósidos y glucopéptidos: kanamicina, neomicina, vancomicina
  - Levofloxacino
  - Mesalazina y balsalazida
  - Bupropión, dietilpropión y fentermina
  - Morfina, dronabinol y metoclopramida

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe evidencia clínica ni literatura que respalde el uso de iohexol en insomnio, y no hay un mecanismo farmacológico plausible. El puntaje alto del modelo TxGNN (aprendizaje profundo) puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica, y sus registros sanitarios en Colombia están vigentes.

<!-- review:begin co-lic-20261125-iohexol-1 -->

> **Corrección de revisión (2026-11-25)**: Texto original: "y el único registro sanitario en Colombia está vigente (1 licencia válida de 1)." Corregido según los datos del INVIMA: iohexol tiene más de un registro sanitario vigente (se agregó NIOSPECT); se eliminó la cifra fija. Las cifras actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261125-iohexol-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción y una hipótesis biológica creíble que vincule el fármaco con el sueño
- Estudios preclínicos que demuestren algún efecto sobre el sistema nervioso central
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones) para completar el análisis de seguridad
- Reevaluar la utilidad de la predicción antes de destinar recursos adicionales

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-25 | Eliminado: "No hay registros vigentes" | Corregido (revisado el 2026-11-25; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Omnipaque (iohexol) prescribing information, Medical Purchasing Solutions, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=508c42eb-f5e5-44f1-e063-6294a90a4d1f) |
| 2026-11-25 | «el único registro sanitario en Colombia está vigente (1 licencia válid…» → «sus registros sanitarios en Colombia están vigentes» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |
| 2026-12-25 | Ensayos registrados en Colombia: 1 (seleccionados de ClinicalTrials.gov por el país del centro de investigación) | Sección con fuente añadida | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

