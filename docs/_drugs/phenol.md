---
layout: default
title: Phenol
parent: Solo Predicción del Modelo (L5)
nav_order: 512
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-25
description: "Phenol: nueva indicación predicha, Acrodermatitis crónica atrófica (nivel de evidencia L5). Indicación original: FENOL"
monitor_inn: "phenol"
predicted_indications: ["acrodermatitis chronica atrophicans", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "neonatal dermatomyositis", "amyopathic dermatomyositis", "acne keloid", "hydroa vacciniforme, familial", "severe nonproliferative diabetic retinopathy", "dry eye syndrome"]
---

# Phenol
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

## Fenol: De Combinaciones/Fenol a Acrodermatitis Crónica Atrófica
{: .text-alpha }

## Resumen en Una Frase

El fenol es un compuesto antiséptico y cáustico, registrado en Colombia en soluciones bucales, bucofaríngeas y óticas (indicación registrada: "FENOL" y "COMBINACIONES").
El modelo TxGNN predice que podría ser efectivo para **acrodermatitis crónica atrófica**, con un puntaje muy alto (0,9995), pero sin **ningún ensayo clínico** ni **publicación** que respalde esta predicción.
Se trata de una predicción puramente computacional, sin sustento mecanístico identificado.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | FENOL (registro sanitario sin indicación terapéutica detallada) |
| Nueva Indicación Predicha | Acrodermatitis crónica atrófica |
| Puntaje de Predicción TxGNN | 0,9995 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 7 de 8) |
| Número de Registros Sanitarios | 8 (vigentes: 7) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción registrado para este informe. Por conocimiento general, el fenol actúa desnaturalizando proteínas, con efecto antiséptico, cáustico y neurolítico; se usa en soluciones de aplicación local en boca, garganta y oído, y en peelings químicos.

La acrodermatitis crónica atrófica es la fase cutánea tardía de la borreliosis de Lyme y se trata con antibióticos. No se identificó un vínculo mecanístico plausible entre las acciones del fenol y esta enfermedad.

El alto puntaje (rank 1459 en el modelo) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, no evidencia biológica ni un mecanismo demostrado. Por ello, esta predicción debe considerarse una hipótesis sin respaldo farmacológico.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para acrodermatitis crónica atrófica.

> Nota: entre las demás predicciones, solo "queloide acneico" (acné queloide) tiene un estudio sobre fenol: un peeling de fenol modificado (Exoderm) para arrugas y cicatrices de acné (PMID 17204096, 2007, *The Journal of Dermatology*). Este estudio no corresponde a la indicación principal de este informe.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20049882 | OTIFIX® SOLUCION OTICA | SOLUCION OTICA | COMBINACIONES | Vigente |
| 20066518 | IBUCOFLEX | SOLUCION BUCAL | FENOL | Vigente |
| 20097131 | EFRIMEL® | SOLUCION BUCOFARINGUEA | FENOL | Vigente |
| 20113559 | BUCALIV SPRAY® | SOLUCION BUCOFARINGUEA | FENOL | Vigente |
| 20139703 | GARGANTQRP 1.4G | SOLUCION BUCOFARINGUEA | FENOL | Vigente |

Se muestran 5 de 8 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-phenol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Phenol los datos contienen 8 registro(s): 7 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION BUCAL | 3 |
| Forma farmacéutica | SOLUCION BUCOFARINGUEA | 3 |
| Forma farmacéutica | SOLUCION OTICA | 1 |
| Titular del registro | COASPHARMA S.A.S. | 1 |
| Titular del registro | SOCIEDAD ALDANKEMI LTDA. | 1 |
| Titular del registro | GLOBAL INTERNATIONAL MEDICINE S.A.S. GIMED S.A.S. | 1 |
| Titular del registro | BELLEZA EXPRESS S.A. | 1 |
| Titular del registro | QUIRUPOS LTDA | 1 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 1 |
| Titular del registro | otros 1 valor(es) | 1 |
| Descripción ATC | FENOL | 6 |
| Descripción ATC | COMBINACIONES | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 7 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-phenol-1 -->

## Consideraciones de Seguridad

- **Posibles contraindicaciones según el grafo de conocimiento** (relaciones fármaco-enfermedad, no texto de prospecto): epilepsia, enfermedad hepática, enfermedad de la vesícula biliar, diabetes mellitus, cetoacidosis diabética, neutropenia, agranulocitosis, paro cardíaco súbito, enfermedad de la conducción cardíaca, bloqueo auriculoventricular, dermatitis, insuficiencia respiratoria, enfermedad vascular periférica, claudicación intermitente, apendicitis, úlcera péptica activa, infecciones por herpes simple, herpes zóster y citomegalovirus, verrugas comunes y virus del papiloma humano anogenital, leucoencefalopatía multifocal progresiva, cáncer y linfomas.
- **Consideraciones adicionales señaladas en el análisis:** el fenol es tóxico a nivel sistémico y puede absorberse por vía dérmica, lo que preocupa especialmente en neonatos; además, es irritante y corrosivo para tejidos oculares.
- No se encontraron interacciones farmacológicas registradas.

Consultar el prospecto para la información de seguridad oficial.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa solo en el modelo (L5), sin ensayos, sin literatura y sin vínculo mecanístico plausible; además, el fenol tiene un perfil de toxicidad desfavorable y está comercializado en Colombia, con 7 registros vigentes.

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consultar DrugBank).
- Prospecto de INVIMA con advertencias y contraindicaciones oficiales.
- Una justificación biológica que relacione el fenol con la borreliosis de Lyme cutánea tardía, o priorizar otras predicciones con algún respaldo, como el uso en cicatrices (acné queloide), que sigue siendo solo una pregunta de investigación (L4) y exige cautela por el riesgo de empeorar cicatrices queloides.
- Evaluación de compatibilidad de vía de administración y de formulación.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-12 | Número de registros vigentes: 3 → 7 | Ya no aparece tras una corrección del programa (2026-11-24: el número de registros sanitarios de esta frase lo actualiza ahora un programa según los datos del INVIMA (scripts/rewrite_license_counts.py), por lo que esta corrección puntual ya no se muestra; antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 7 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

