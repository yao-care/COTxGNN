---
layout: default
title: Aspartic Acid
parent: Solo Predicción del Modelo (L5)
nav_order: 69
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-01
description: "Aspartic Acid: nueva indicación predicha, Acidosis tubular renal (nivel de evidencia L5). En Colombia, registros sanitarios del INVIMA: 15 (vigentes: 12; además, temporalmente no comercializados: 2)"
monitor_inn: "aspartic acid"
predicted_indications: ["renal tubular acidosis"]
---

# Aspartic Acid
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

## Ácido aspártico: De Aminoácidos (nutrición parenteral) a Acidosis Tubular Renal
{: .text-alpha }

## Resumen en Una Frase

El ácido aspártico se comercializó en Colombia como componente de una solución inyectable de aminoácidos (AMINOPLASMAL® 10% E), utilizada como aporte nutricional parenteral.
El modelo TxGNN predice que podría ser efectivo para **Acidosis Tubular Renal**, pero **no hay ensayos clínicos** y solo **4 publicaciones** de relevancia limitada (genética, fisiología básica y un reporte de caso) que se relacionan con esta dirección, sin respaldo mecanístico creíble.

<!-- review:begin co-lic-20261201y-aspartic_acid-3 -->

> **Nota de revisión (2026-12-01)**: La indicación original citada aquí corresponde a un producto de varios componentes (TRAVASOL PLUS 15% LIBRE DE BISULFITO), en el que Aspartic Acid es solo un componente; no es una indicación aprobada del propio fármaco (véase el Resumen rápido). Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201y-aspartic_acid-3 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Acidosis tubular renal |
| Puntaje de Predicción TxGNN | 0.9947 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 12 de 15) |
| Número de Registros Sanitarios | 15 (vigentes: 12) |
| Decisión Recomendada | Hold |

<!-- review:begin co-lic-20261201y-aspartic_acid-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Indicación Original / Aminoácidos" El texto anterior era la indicación o el ATC de un producto de varios componentes (TRAVASOL PLUS 15% LIBRE DE BISULFITO), en el que Aspartic Acid es solo uno de los componentes; los datos locales no tienen un producto propio de este fármaco con indicación. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201y-aspartic_acid-1 -->

---

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción. Según la información conocida, el ácido aspártico es un aminoácido no esencial que participa en el ciclo de la urea, la gluconeogénesis y la lanzadera malato-aspartato. En Colombia se registró como parte de una mezcla de aminoácidos para nutrición parenteral.

**En este caso, la predicción no resulta razonable desde el punto de vista mecanístico.** La acidosis tubular renal se debe principalmente a defectos en transportadores tubulares (por ejemplo SLC4A1/AE1, ATP6V1B1, ATP6V0A4) que alteran la secreción de protones o la reabsorción de bicarbonato. El tratamiento estándar es la terapia alcalina (bicarbonato o citrato), con un mecanismo distinto al del ácido aspártico. Además, al ser un aminoácido ácido, no cabría esperar que corrija la acidosis metabólica; incluso podría aumentar la carga ácida.

El puntaje alto de TxGNN (0.9947) parece reflejar una predicción basada en la estructura de la red de conocimiento, sin respaldo mecanístico ni clínico. La ausencia de datos de mecanismo de acción impide contrastar la predicción con un mecanismo conocido.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

---

## Evidencia de Literatura

| PMID | Año | Tipo | Revista | Hallazgos Principales |
|------|-----|------|------|---------|
| [26208211](https://pubmed.ncbi.nlm.nih.gov/26208211/) | 2015 | Estudio genético diagnóstico | Jornal de Pediatria | Secuenciación del exoma completo para el diagnóstico genético de cuatro niños con acidosis tubular renal distal |
| [20068363](https://pubmed.ncbi.nlm.nih.gov/20068363/) | 2010 | Serie de casos genética | Nephron Physiology | Mutaciones del gen SLC4A1 (AE1, Banda 3) como causa de acidosis tubular renal distal en niños filipinos |
| [6422151](https://pubmed.ncbi.nlm.nih.gov/6422151/) | 1983 | Reporte de caso | J Inherit Metab Dis | Neonato con deficiencia de piruvato carboxilasa, acidosis tubular renal proximal y cistinuria; mejoró al suplementar la dieta con ácido aspártico, asparagina y otros aminoácidos (resumen incompleto) |
| [14301365](https://pubmed.ncbi.nlm.nih.gov/14301365/) | 1965 | Estudio de fisiología básica | Am J Physiol | Relación entre el pH de las células tubulares y la producción renal de amoníaco (sin resumen disponible) |

Ninguna de estas publicaciones evalúa el ácido aspártico como tratamiento de la acidosis tubular renal. El reporte de caso de 1983 es la única mención de una suplementación con este aminoácido, en un contexto de enfermedad metabólica congénita compleja.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19908160 | TRAVASOL PLUS 15% LIBRE DE BISULFITO | SOLUCION INYECTABLE | AMINOACIDOS | Vigente |
| 20022622 | NUTRIFLEXLIPID SPECIAL | EMULSION INYECTABLE | COMBINACIONES | Vigente |
| 20033258 | OLIMEL N9 E | EMULSION INYECTABLE | COMBINACIONES | Vigente |
| 20033290 | PERIOLIMEL N 4 E | EMULSION INYECTABLE | COMBINACIONES | Vigente |
| 20057807 | NUMETA® G 19% E | EMULSION INYECTABLE | COMBINACIONES | Vigente |

Se muestran 5 de 15 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-aspartic_acid-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Aspartic Acid los datos contienen 15 registro(s): 12 vigente(s) y 1 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | EMULSION INYECTABLE | 8 |
| Forma farmacéutica | SOLUCION INYECTABLE | 2 |
| Forma farmacéutica | SOLUCIÓN CONCENTRADA PARA INFUSIÓN | 2 |
| Titular del registro | LABORATORIOS BAXTER S.A. | 6 |
| Titular del registro | B. BRAUN MELSUNGEN A.G. | 2 |
| Titular del registro | B. BRAUN MELSUNGEN AG | 2 |
| Titular del registro | B BRAUN MELSUNGEN AG | 1 |
| Titular del registro | B. BRAUN MEDICAL S.A. | 1 |
| Descripción ATC | COMBINACIONES | 6 |
| Descripción ATC | AMINOACIDOS | 4 |
| Descripción ATC | ACETILCISTEINA | 1 |
| Descripción ATC | EMULSIONES LIPIDAS | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 12 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-aspartic_acid-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones señaladas en el grafo de conocimiento (no provienen del prospecto):** enfermedad renal, piouréter, enfermedad diarreica (incluida la diarrea crónica), bloqueo auriculoventricular, parálisis periódica hiperpotasémica, parálisis periódica, hipoaldosteronismo, miotonía congénita y gastroparesia.
- **Interacciones farmacológicas:** no se encontraron interacciones registradas en la consulta realizada.

Consultar el prospecto para información de advertencias y contraindicaciones oficiales; la información del prospecto de INVIMA no pudo obtenerse.

La presencia de enfermedad renal entre las contraindicaciones del grafo es especialmente relevante, dado que la acidosis tubular renal es un trastorno renal.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se apoya únicamente en el puntaje del modelo (L5): no hay ensayos clínicos, la literatura disponible no evalúa el fármaco como tratamiento, y el mecanismo propuesto es contrario a lo esperado (un aminoácido ácido en una enfermedad de acidosis).

<!-- review:begin co-lic-20261105-aspartic_acid-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se apoya únicamente en el puntaje del modelo (L5): no hay ensayos clínicos, la literatura disponible no evalúa el fármaco como tratamiento, y el mecanismo propuesto es contrario a lo esperado (un aminoácido ácido en una enfermedad de acidosis). Además, el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-aspartic_acid-1 -->

**Para avanzar se necesita:**
- Una hipótesis mecanística creíble que justifique el uso en acidosis tubular renal, ya que actualmente no existe.
- Datos del mecanismo de acción desde DrugBank.
- El prospecto de INVIMA con advertencias y contraindicaciones, para completar la evaluación de seguridad.
- Evaluar la contraindicación en enfermedad renal indicada por el grafo de conocimiento.
- Estudios preclínicos que respalden cualquier efecto sobre la excreción ácida o la reabsorción de bicarbonato antes de considerar estudios clínicos.

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "Además, el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Indicación Original: «Aminoácidos» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | description: «Aminoácidos» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | note: El ácido aspártico se comercializó en Co | Nota añadida | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 12 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

