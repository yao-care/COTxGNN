---
layout: default
title: Adenosine
parent: Solo Predicción del Modelo (L5)
nav_order: 29
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Adenosine: nueva indicación predicha, Bloqueo de rama del haz (término obsoleto) (nivel de evidencia L5). Indicación original: ADENOSINA"
monitor_inn: "Adenosine"
predicted_indications: ["obsolete bundle branch block"]
---

# Adenosine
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

## Adenosina: De Indicación No Especificada a Bloqueo de Rama del Haz (término obsoleto)
{: .text-alpha }

## Resumen en Una Frase

Adenosina es un fármaco inyectable que se ha registrado en Colombia bajo el nombre del principio activo; el texto de indicación del registro no detalla su uso específico, aunque la farmacología conocida la asocia con el tratamiento de taquicardias.
El modelo TxGNN predice que podría ser efectivo para **bloqueo de rama del haz (término obsoleto en la ontología)**, con **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección.
Como alternativa más plausible aparece la **taquicardia ventricular polimórfica catecolaminérgica (TVPC)**, con 0 ensayos clínicos y un único reporte de caso directamente relacionado.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | ADENOSINA (el registro no detalla la indicación; la farmacología conocida la vincula con el tratamiento de taquicardias) |
| Nueva Indicación Predicha | Bloqueo de rama del haz (término obsoleto) |
| Puntaje de Predicción TxGNN | 0.9994 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 4) |
| Número de Registros Sanitarios | 4 (vigentes: 4) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Adenosine (traducción no oficial): «Adenosina Inyectable enlentece el tiempo de conducción a través del nódulo A-V, puede interrumpir las vías de reentrada a través del nódulo A-V y puede restablecer el ritmo sinusal normal en pacientes con taquicardia supraventricular paroxística (TSVP), incluida la TSVP asociada al síndrome de Wolff-Parkinson-White. Adenosina Inyectable es antagonizada de forma competitiva por las metilxantinas, como la cafeína y la teofilina, y potenciada por los bloqueantes del transporte de nucleósidos, como el dipiridamol.» Texto original en inglés: "Adenosine Injection slows conduction time through the A-V node, can interrupt the reentry pathways through the A-V node, and can restore normal sinus rhythm in patients with paroxysmal supraventricular tachycardia (PSVT), including PSVT associated with Wolff-Parkinson-White Syndrome. Adenosine Injection is antagonized competitively by methylxanthines such as caffeine and theophylline, and potentiated by blockers of nucleoside transport such as dipyridamole." ([DailyMed: adenosine prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9508caf5-0e3a-4d32-909d-bff7ea40ec30), versión del 2026-08-31; consultado el 2026-11-19). Según la información farmacológica conocida, la adenosina actúa sobre los receptores de adenosina A1, A2A, A2B y A3, además de interactuar con TRPM4 y con las fosfatidilinositol 4-quinasas tipo 2 alfa y beta. Su uso clínico reconocido es el tratamiento de taquicardias, y actúa como bloqueador del nodo auriculoventricular.

**Bloqueo de rama del haz:** la única base de esta predicción es el puntaje del modelo. No se recuperaron ensayos ni literatura, y el término está marcado como obsoleto en la ontología, por lo que probablemente es un nodo heredado o duplicado y no una entidad clínica distinta. La adenosina se usa de forma diagnóstica en trastornos de conducción, pero los datos no respaldan una justificación para tratar este trastorno.

**Taquicardia ventricular polimórfica catecolaminérgica (TVPC):** esta enfermedad se debe a una fuga de calcio del retículo sarcoplásmico y a postdespolarizaciones tardías (actividad desencadenada) bajo estimulación adrenérgica. La adenosina, a través de los receptores A1, antagoniza la actividad desencadenada mediada por AMPc y catecolaminas, lo que ofrece una base mecanística plausible para terminar la taquicardia asociada a TVPC. La evidencia clínica directa se limita a un reporte de caso en el que el trifosfato de adenosina terminó una taquicardia ventricular bidireccional. Esto respalda, como máximo, un uso agudo o diagnóstico, no un tratamiento crónico ni preventivo. El manejo estándar (betabloqueadores, flecainida, denervación simpática, DAI) está bien establecido, por lo que la adenosina sería, a lo sumo, un complemento o herramienta diagnóstica.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados, ni para bloqueo de rama del haz ni para TVPC.

---

## Evidencia de Literatura

Para la indicación principal (bloqueo de rama del haz) actualmente no hay literatura relacionada disponible. Para la candidata secundaria (TVPC) se identificó la siguiente literatura relevante:

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [18313614](https://pubmed.ncbi.nlm.nih.gov/18313614/) | 2008 | Reporte de caso | Heart Rhythm | El trifosfato de adenosina terminó una taquicardia ventricular bidireccional en un paciente con TVPC |
| [40165484](https://pubmed.ncbi.nlm.nih.gov/40165484/) | 2025 | Declaración de consenso / Revisión | Europace | Consenso internacional sobre el papel diagnóstico de las pruebas de provocación farmacológica en electrofisiología cardíaca |
| [21699856](https://pubmed.ncbi.nlm.nih.gov/21699856/) | 2011 | Observación clínica | Heart Rhythm | Repolarización anormal tras estimulación en TVPC asociada a mutación del receptor de rianodina cardíaco |
| [18368865](https://pubmed.ncbi.nlm.nih.gov/18368865/) | 2007 | Revisión | J Assoc Physicians India | Reconocimiento y manejo de la taquicardia ventricular en corazones estructuralmente normales |
| [39148245](https://pubmed.ncbi.nlm.nih.gov/39148245/) | 2024 | Revisión | Paediatric Anaesthesia | Arritmias pediátricas que debe conocer el anestesiólogo |
| [15324613](https://pubmed.ncbi.nlm.nih.gov/15324613/) | 2004 | Revisión | Curr Treat Options Cardiovasc Med | Alternativas de tratamiento del síncope |
| [41691612](https://pubmed.ncbi.nlm.nih.gov/41691612/) | 2026 | Preclínico (modelo in vitro) | J Physiol | Microtejidos cardio-neurales humanos muestran que la TVPC también afecta a la neurona simpática |
| [38776406](https://pubmed.ncbi.nlm.nih.gov/38776406/) | 2024 | Preclínico (terapia génica) | Cardiovasc Res | La terapia génica con PDE2A y PDE4B mejora la insuficiencia cardíaca y las arritmias en ratones |
| [35577932](https://pubmed.ncbi.nlm.nih.gov/35577932/) | 2022 | Preclínico (mecanístico) | Commun Biol | La deficiencia de TECRL altera la función mitocondrial en cardiomiocitos |
| [30209242](https://pubmed.ncbi.nlm.nih.gov/30209242/) | 2018 | Preclínico (animal) | Sci Transl Med | La fuga de calcio del retículo sarcoplásmico contribuye a la arritmia pero no a la progresión de la insuficiencia cardíaca |

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20058380 | ADENOSINA 6MG / 2 ML SOLUCION INYECTABLE | SOLUCION INYECTABLE | ADENOSINA | Vigente |
| 20139028 | ADENOSINA SOLUCION INYECTABLE 6MG/2ML | SOLUCION INYECTABLE | ADENOSINA | Vigente |
| 20148959 | ADENOTROY | SOLUCION INYECTABLE | ADENOSINA | Vigente |
| 20272824 | TAKIKARD® 6 MG/2 ML SOLUCIÓN INYECTABLE | SOLUCION INYECTABLE | ADENOSINA | Vigente |

Se muestran los 4 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-adenosine-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Adenosine los datos contienen 4 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION INYECTABLE | 4 |
| Titular del registro | KNOVEL PHARMA S.A.S | 1 |
| Titular del registro | SETAA PHARMA S.A.S. | 1 |
| Titular del registro | TROIKAA PHARMACEUTICALS LIMITED | 1 |
| Titular del registro | VESALIUS PHARMA S.A.S. | 1 |
| Descripción ATC | ADENOSINA | 4 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-adenosine-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones sugeridas por el grafo de conocimiento (no provienen del prospecto):** el grafo de conocimiento del modelo asocia la adenosina con las siguientes enfermedades como posibles contraindicaciones:
  - **Respiratorias:** enfermedad pulmonar obstructiva crónica (EPOC), asma (intrínseco y alérgico), enfisema pulmonar, insuficiencia respiratoria.
  - **Valvulares:** estenosis aórtica (incluida la supravalvular), enfermedad de la válvula aórtica, estenosis mitral, insuficiencia de la válvula pulmonar.
  - **Conducción y ritmo:** bloqueo auriculoventricular, síndrome del seno enfermo (incluida la forma familiar).
  - **Otras cardiovasculares:** síndrome coronario agudo, enfermedad arterial coronaria, pericarditis, trastornos hipotensivos.
  - **Neurológicas:** enfermedad del sistema nervioso autónomo, síndrome de Horner.
- **Interacciones farmacológicas / dianas:** se registraron 7 interacciones farmacológicas con dianas, todas de tipo farmacológico y sin nivel de severidad asignado: receptores A1, A2A, A2B y A3 de adenosina, TRPM4, PI4K2A y PI4K2B.

Para las advertencias y contraindicaciones oficiales, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La indicación principal predicha (bloqueo de rama del haz) se sostiene solo en el puntaje del modelo, sin ensayos ni literatura, y corresponde a un término obsoleto de la ontología. La TVPC es una línea de investigación más plausible (L4), pero la evidencia se limita a un reporte de caso, con un posible uso agudo o diagnóstico y no terapéutico crónico.

<!-- review:begin co-lic-20261105-adenosine-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Además, los cuatro registros sanitarios en Colombia están cancelados. La TVPC es una línea de investigación más plausible (L4), pero la evidencia se limita a un reporte de caso, con un posible uso agudo o diagnóstico y no terapéutico crónico." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-adenosine-1 -->

**Para avanzar se necesita:**
- Aclarar si el término "bloqueo de rama del haz" corresponde a una entidad clínica vigente o a un nodo duplicado en la ontología.
- Obtener el prospecto de INVIMA para completar la información de advertencias y contraindicaciones oficiales (brecha de datos bloqueante para el cribado de seguridad).
- Obtener los datos del mecanismo de acción desde DrugBank.
- Definir si la hipótesis de TVPC se orienta a uso diagnóstico/agudo, y explorarla con revisión sistemática o estudios de series de casos.
- Revisar con cuidado las contraindicaciones del grafo de conocimiento (en especial EPOC, asma, bloqueo AV y síndrome del seno enfermo) frente a cualquier uso propuesto.

<!-- review:begin co-lic-20261105-adenosine-2 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Evaluar la situación regulatoria: confirmar por qué los registros fueron cancelados y si existe alternativa de acceso al producto en Colombia. / Revisar con cuidado las contraindicaciones del grafo de conocimiento (en especial EPOC, asma, bloqueo AV y síndrome del seno enfermo) frente a cualquier uso propuesto." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-adenosine-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, los cuatro registros sanitarios en Colombia están cancelados" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-05 | Eliminado: "Evaluar la situación regulatoria: confirmar por qué los registros fueron cancelados y si existe alternativa de acceso al producto en Colombi" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: adenosine prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9508caf5-0e3a-4d32-909d-bff7ea40ec30) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

