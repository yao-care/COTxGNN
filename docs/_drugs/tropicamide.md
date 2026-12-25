---
layout: default
title: Tropicamide
parent: Solo Predicción del Modelo (L5)
nav_order: 648
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Tropicamide: nueva indicación predicha, Síndrome de la cola de caballo (nivel de evidencia L5). Indicación original: Tropicamida en combinaciones (solución oftálmica)"
monitor_inn: "Tropicamide"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome"]
---

# Tropicamide
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **3** 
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

## Tropicamida: De Combinaciones de Tropicamida (Oftalmología) a Síndrome de la Cola de Caballo
{: .text-alpha }

## Resumen en Una Frase

Tropicamida es un anticolinérgico de uso oftálmico tópico, registrado en Colombia en combinaciones de tropicamida y fenilefrina para dilatar la pupila (midriasis).
El modelo TxGNN predice que podría ser efectivo para el **síndrome de la cola de caballo**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección; se trata solo de una predicción computacional.

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | Tropicamida en combinaciones (solución oftálmica) |
| Nueva Indicación Predicha | Síndrome de la cola de caballo |
| Puntaje de Predicción TxGNN | 0.9953 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 4 de 5) |
| Número de Registros Sanitarios | 5 (vigentes: 4) |
| Decisión Recomendada | Hold |

---

## ¿Por qué es Razonable esta Predicción?

Según la sección «Clinical Pharmacology» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Tropicamide (traducción no oficial): «Esta preparación anticolinérgica bloquea las respuestas del músculo esfínter del iris y del músculo ciliar a la estimulación colinérgica, lo que dilata la pupila (midriasis). La preparación más concentrada (1%) también paraliza la acomodación.» Texto original en inglés: "This anticholinergic preparation blocks the responses of the sphincter muscle of the iris and the ciliary muscle to cholinergic stimulation, dilating the pupil (mydriasis). The stronger preparation (1%) also paralyzes accommodation." ([DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d), versión del 2023-02-15; consultado el 2026-11-19). Según la información conocida, la tropicamida es un antagonista muscarínico (anticolinérgico). Los datos farmacológicos la vinculan con los receptores muscarínicos M2, M3, M4 y M5, y se usa como midriático de acción corta para examinar el cristalino, el humor vítreo y la retina.

El síndrome de la cola de caballo se produce por la compresión de las raíces nerviosas y causa disfunción de vejiga, intestino y sensibilidad. Un anticolinérgico podría, en teoría, actuar sobre la hiperactividad del detrusor, pero no trata la causa de fondo, que requiere descompresión quirúrgica. El puntaje alto (0.9953) proviene del modelo TxGNN (aprendizaje profundo) y puede reflejar similitudes que el modelo aprendió entre enfermedades relacionadas, como los síntomas vesicales o intestinales neurogénicos compartidos, no evidencia biológica ni un efecto terapéutico demostrado.

Además, el fármaco solo está aprobado en forma oftálmica, con exposición sistémica mínima, por lo que no existe una vía de administración plausible para esta indicación.

### Otras predicciones del modelo (todas con evidencia L5 y decisión Hold)

| Posición | Indicación Predicha | Puntaje TxGNN | Comentario |
|------|------|------|------|
| 2 | Vejiga neurogénica (término obsoleto en la ontología) | 0.9913 | El antagonismo muscarínico es un mecanismo establecido (como oxibutinina o tolterodina), pero la tropicamida no tiene estudios para este uso y existen alternativas aprobadas y mejor estudiadas. |
| 3 | Síndrome del intestino irritable | 0.9912 | Los antiespasmódicos antimuscarínicos se usan en este síndrome, pero los efectos anticolinérgicos (estreñimiento, boca seca, taquicardia) podrían empeorar los síntomas. |

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

<!-- review:begin co-lic-20261105-tropicamide-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "Los tres registros sanitarios están cancelados; no hay productos vigentes." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-tropicamide-1 -->

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19978455 | TROPIFEN® | SOLUCION OFTALMICA | TROPICAMIDA COMBINACIONES | Vigente |
| 20069775 | T-P OFTENO | SOLUCION OFTALMICA | TROPICAMIDA COMBINACIONES | Vigente |
| 20140008 | BIOGLOZYL® SOLUCIONOFTALMICA | SOLUCION OFTALMICA | TROPICAMIDA COMBINACIONES | Vigente |
| 20215215 | FOTORRETIN® SOLUCIÓN OFTÁLMICA ESTÉRIL | SOLUCION OFTALMICA | FENILEFRINA COMBINACIONES | Vigente |
| 19950677 | FOTORRETIN ® SOLUCIÓN OFTÁLMICA | SOLUCION OFTALMICA | FENILEFRINA COMBINACIONES | Temp. no comerc - Vigente |

Se muestran los 5 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-tropicamide-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Tropicamide los datos contienen 5 registro(s): 4 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | SOLUCION OFTALMICA | 4 |
| Titular del registro | PHARMA MEDICS S.A.S | 1 |
| Titular del registro | LABORATORIOS SOPHIA S.A. DE C.V. | 1 |
| Titular del registro | SOFAR PRODUCTOS LTDA | 1 |
| Titular del registro | MEGALABS COLOMBIA S.A.S | 1 |
| Descripción ATC | TROPICAMIDA COMBINACIONES | 3 |
| Descripción ATC | FENILEFRINA COMBINACIONES | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 4 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-tropicamide-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no provienen del prospecto):** el grafo de conocimiento TxGNN (PrimeKG) asocia la tropicamida con las siguientes enfermedades:
  - Glaucoma de ángulo abierto, glaucoma de ángulo cerrado e hipertensión ocular
  - Hipertensión y trastorno hipertensivo
  - Diabetes mellitus y cetoacidosis diabética
  - Paro cardíaco súbito, enfermedad de la conducción cardíaca, isquemia miocárdica y enfermedad arterial coronaria
  - Hipertiroidismo, enfermedad de Graves y tirotoxicosis
- **Interacciones farmacológicas:** la consulta se completó y reportó 4 registros, todos de farmacología de receptores (no interacciones con otros fármacos): unión a los receptores muscarínicos M2, M3, M4 y M5. No se identificaron interacciones con otros medicamentos.
- **Consideración adicional:** el uso sistémico implicaría los efectos adversos anticolinérgicos típicos (boca seca, estreñimiento, taquicardia), relevantes para varias de las condiciones listadas.

Para advertencias y contraindicaciones oficiales, consultar el prospecto aprobado.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo computacional (L5), sin ensayos clínicos ni literatura. Además, el fármaco figura en los datos del INVIMA en Colombia solo en forma oftálmica, y no hay una vía de administración plausible para la indicación predicha, que requiere descompresión quirúrgica y no tratamiento anticolinérgico.

<!-- review:begin co-lic-20261201s-tropicamide-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "está comercializado en Colombia con 4 registros vigentes, pero solo existe en forma oftálmica" Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-tropicamide-1 -->

**Para avanzar se necesita:**
- Datos del mecanismo de acción (consulta a la API de DrugBank).
- Advertencias y contraindicaciones del prospecto en INVIMA (descargar y analizar el PDF).
- Evidencia preclínica o clínica que respalde un efecto sobre la función vesical o intestinal neurogénica.
- Una formulación sistémica con estudios farmacocinéticos y de seguridad, si se decidiera continuar.
- Comparación con alternativas ya aprobadas (oxibutinina, tolterodina) para las indicaciones de vejiga neurogénica y síndrome del intestino irritable.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Los tres registros sanitarios están cancelados; no hay productos vigentes" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-12 | Número de registros vigentes: 3 → 4 | Ya no aparece tras una corrección del programa (2026-11-24: el número de registros sanitarios de esta frase lo actualiza ahora un programa según los datos del INVIMA (scripts/rewrite_license_counts.py), por lo que esta corrección puntual ya no se muestra; antes: Corregido) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d) |
| 2026-12-01 | „comercializado con 4 registros vigentes“ → figura en los datos del INVIMA en forma oftálmica | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 4 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

