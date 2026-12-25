---
layout: default
title: Dexpanthenol
parent: Solo Predicción del Modelo (L5)
nav_order: 214
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-01
description: "Dexpanthenol: nueva indicación predicha, Estenosis anorrectal (nivel de evidencia L5). En Colombia, registros sanitarios del INVIMA: 1 (vigentes: 1)"
monitor_inn: "dexpanthenol"
predicted_indications: ["anorectal stricture", "imperforate anus", "anal polyp", "vulvar inverted follicular keratosis", "proctitis", "exanthem (disease)", "punctate epithelial keratoconjunctivitis"]
---

# Dexpanthenol
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **7** 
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

## Dexpanthenol: De Multivitaminas y Elementos Traza a Estenosis Anorrectal
{: .text-alpha }

## Resumen en Una Frase

Dexpanthenol es un provitamina del ácido pantoténico (vitamina B5), registrado en Colombia como parte del producto CERNEVIT® para multivitaminas y elementos traza.
El modelo TxGNN predice que podría ser efectivo para **estenosis anorrectal**, pero actualmente hay **0 ensayos clínicos** y **0 publicaciones** que respalden esta dirección específica.

<!-- review:begin co-lic-20261201y-dexpanthenol-3 -->

> **Nota de revisión (2026-12-01)**: La indicación original citada aquí corresponde a un producto de varios componentes (CERNEVIT®), en el que Dexpanthenol es solo un componente; no es una indicación aprobada del propio fármaco (véase el Resumen rápido). Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201y-dexpanthenol-3 -->

---

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Estenosis anorrectal |
| Puntaje de Predicción TxGNN | 0.9972 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

<!-- review:begin co-lic-20261201y-dexpanthenol-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Indicación Original / Multivitaminas y elementos traza" El texto anterior era la indicación o el ATC de un producto de varios componentes (CERNEVIT®), en el que Dexpanthenol es solo uno de los componentes; los datos locales no tienen un producto propio de este fármaco con indicación. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201y-dexpanthenol-1 -->

---

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción. Según la información conocida, el dexpanthenol se convierte en ácido pantoténico y luego en coenzima A, y se considera que favorece la reparación epitelial y la cicatrización de heridas.

La relación con la indicación original (aporte de vitaminas) es indirecta: el producto aprobado en Colombia es un suplemento vitamínico parenteral, mientras que la predicción se refiere a una afección estructural del canal anorrectal. Mecanísticamente, el apoyo a la cicatrización de mucosas podría relacionarse con la fibrosis o curación de la mucosa, pero no existe evidencia mecanística ni clínica directa que vincule el fármaco con la estenosis anorrectal.

Por ello, la predicción debe considerarse una hipótesis generada por el modelo, no un hallazgo respaldado por estudios.

---

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados para estenosis anorrectal.

Como referencia, entre las otras indicaciones predichas existe un ensayo relacionado con exantema (rango 6 del modelo):

| Número de Ensayo | Fase | Estado | Inscripción | Hallazgos Principales |
|---------|------|------|------|---------|
| [NCT01136005](https://clinicaltrials.gov/study/NCT01136005) | Fase 3 | Completado | 160 | Crema Bepanthen® vs. crema de cetomacrogol para prevenir la erupción papulopustulosa en pacientes que reciben inhibidores del EGFR; aleatorizado y doble ciego. La relación con exantema es parcial. |

---

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

---

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 215439 | CERNEVIT® | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | MULTIVITAMINAS Y ELEMENTOS TRAZA | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

---

<!-- review:begin co-lf-20261225-dexpanthenol-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Dexpanthenol los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | CLINTEC PARENTERAL S.A. | 1 |
| Descripción ATC | MULTIVITAMINAS Y ELEMENTOS TRAZA | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-dexpanthenol-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento (no del prospecto)**: el grafo de conocimiento TxGNN (PrimeKG) asocia el fármaco con una contraindicación en **hemofilia**. Esta información no proviene del texto de la etiqueta y debe verificarse.
- **Interacciones Farmacológicas**: no se encontraron interacciones registradas en la consulta realizada.

Para el resto de la información de seguridad, consultar el prospecto.

---

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura para estenosis anorrectal. Además, el producto aprobado es un multivitamínico inyectable, cuya vía y formulación no se corresponden de forma evidente con la indicación predicha.

<!-- review:begin co-lic-20261105-dexpanthenol-1 -->

> **Corrección de revisión (2026-11-05)**: Texto original: "La predicción se basa únicamente en el modelo (nivel L5), sin ensayos clínicos ni literatura para estenosis anorrectal, y el único registro sanitario en Colombia está cancelado." Eliminado: afirmaba que el medicamento no tiene registro sanitario o que sus registros están cancelados o vencidos, lo que no coincide con los datos del INVIMA (Código Único de Medicamentos) reconstruidos por principio activo el 2026-11-05. Las cifras actuales de registros sanitarios están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261105-dexpanthenol-1 -->

**Para avanzar se necesita:**
- Obtener y revisar el prospecto de INVIMA (advertencias y contraindicaciones)
- Complementar los datos del mecanismo de acción desde DrugBank
- Realizar una búsqueda dirigida de literatura sobre dexpanthenol en estenosis anorrectal y cicatrización de mucosa
- Evaluar la compatibilidad de vía de administración y formulación (p. ej., tópica o rectal) frente a la presentación inyectable aprobada
- Verificar la señal de contraindicación en hemofilia
- Considerar, como alternativa, priorizar la indicación de exantema (nivel L4, con un ensayo de Fase 3 completado), cuya relevancia es parcial y requiere revisar el registro completo del ensayo

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-05 | Eliminado: "y el único registro sanitario en Colombia está cancelado" | Corregido (revisado el 2026-11-24; la versión anterior se guarda en el registro) | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Indicación Original: «Multivitaminas y elementos traza» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | description: «Multivitaminas y elementos traza» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | note: Dexpanthenol es un provitamina del ácido | Nota añadida | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

