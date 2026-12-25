---
layout: default
title: Rutin
parent: Solo Predicción del Modelo (L5)
nav_order: 574
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-23
description: "Rutin: nueva indicación predicha, Enfermedad fibroquística de la mama (nivel de evidencia L5). En Colombia, registros sanitarios del INVIMA: 2 (vigentes: 2)"
monitor_inn: "rutin"
predicted_indications: ["breast fibrocystic disease", "apocrine adenosis of breast", "blunt duct adenosis of breast", "benign mammary dysplasia", "vulvovaginal candidiasis", "breast abscess", "fat necrosis of breast", "vaginitis (disease)"]
---

# Rutin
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

## Rutina: De Multivitamínicos a Enfermedad Fibroquística de la Mama
{: .text-alpha }

## Resumen en Una Frase

La rutina es un flavonoide que en Colombia se registró como componente de productos multivitamínicos (SUPRAVITAL), con y sin hierro.
El modelo TxGNN predice que podría ser efectiva para **enfermedad fibroquística de la mama**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta predicción; se trata únicamente de una predicción computacional.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | No consta en los datos locales |
| Nueva Indicación Predicha | Enfermedad fibroquística de la mama |
| Puntaje de Predicción TxGNN | 0.9974 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 2 de 2) |
| Número de Registros Sanitarios | 2 (vigentes: 2) |
| Decisión Recomendada | Hold |

<!-- review:begin co-lic-20261201y-rutin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Indicación Original / Multivitaminas y otros minerales, incluidas combinaciones" El texto anterior era la indicación o el ATC de un producto de varios componentes (SUPRAVITAL), en el que Rutin es solo uno de los componentes; los datos locales no tienen un producto propio de este fármaco con indicación. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201y-rutin-1 -->

## ¿Por qué es Razonable esta Predicción?

Actualmente no se dispone de datos detallados sobre el mecanismo de acción. Según la información conocida, la rutina es un flavonoide con propiedades antioxidantes, antiinflamatorias y de protección capilar/venosa. Su uso registrado en Colombia fue como componente de multivitamínicos, no como tratamiento de una enfermedad específica.

La relación entre la indicación original (suplementación nutricional) y la nueva (cambios benignos del tejido mamario) es débil. Teóricamente, las propiedades antioxidantes y antiinflamatorias podrían relacionarse con cambios benignos de la mama, pero este vínculo no está verificado con los datos compilados.

Cabe señalar que varias de las predicciones siguientes del modelo (adenosis apocrina de la mama, adenosis de conductos romos, displasia mamaria benigna) son variantes o sinónimos cercanos de la enfermedad fibroquística, por lo que probablemente no constituyen señales independientes. Otras predicciones incluyen candidiasis vulvovaginal, absceso mamario, necrosis grasa de la mama y vaginitis, todas con puntajes de 0.9909 a 0.9922 y también sin respaldo clínico.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para la indicación principal (enfermedad fibroquística de la mama).

Para la predicción de vaginitis (una indicación secundaria) se recuperaron dos publicaciones, pero no son relevantes: tratan sobre extractos de plantas en modelos de ovario poliquístico en ratas y no estudian la rutina ni la vaginitis.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19908281 | SUPRAVITAL | CAPSULA BLANDA | MULTIVITAMINAS Y OTROS MINERALES INCL COMBINACIONES | Vigente |
| 19942493 | SUPRAVITAL PLUS | CAPSULA BLANDA | MULTIVITAMINAS MAS HIERRO | Vigente |

Se muestran los 2 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-rutin-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Rutin los datos contienen 2 registro(s): 2 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | CAPSULA BLANDA | 2 |
| Titular del registro | PROCAPS S.A. | 2 |
| Descripción ATC | MULTIVITAMINAS Y OTROS MINERALES INCL COMBINACIONES | 1 |
| Descripción ATC | MULTIVITAMINAS MAS HIERRO | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 2 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-rutin-1 -->

## Consideraciones de Seguridad

- **Contraindicaciones según el grafo de conocimiento** (relaciones fármaco-enfermedad, no texto de prospecto): anemia de células falciformes, persistencia hereditaria de hemoglobina fetal, hiperoxaluria primaria, hemocromatosis hereditaria, hemosiderosis, enfermedad del metabolismo del hierro y enfermedad de Wilson. Es probable que parte de estas señales se deba a los productos combinados con hierro.

No se encontraron interacciones farmacológicas registradas en los datos compilados.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
Todas las indicaciones predichas están en nivel L5: son solo predicciones del modelo, sin ensayos clínicos ni literatura que las respalden.

<!-- review:begin co-lic-20261201s-rutin-1 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Además, el producto no tiene registros vigentes en Colombia." Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-rutin-1 -->

**Para avanzar se necesita:**
- Obtener el prospecto de INVIMA para completar el análisis de advertencias y contraindicaciones (brecha bloqueante para el tamizaje de seguridad)
- Consultar el mecanismo de acción en DrugBank
- Realizar una búsqueda dirigida de literatura sobre rutina y enfermedad fibroquística de la mama (estudios preclínicos y clínicos)
- Evaluar la compatibilidad de vía de administración y formulación
- Decidir si se justifica un estudio preclínico o un piloto antes de reconsiderar la decisión

<!-- review:begin co-lic-20261201s-rutin-2 -->

> **Corrección de revisión (2026-12-01)**: Texto original: "Evaluar la compatibilidad de vía de administración y formulación, dado que no hay registros vigentes" Se eliminaron cifras o estados fijos de los registros sanitarios (revisión 2026-12-01), porque cambian con los datos semanales del INVIMA; las cifras y el estado actuales están en el Resumen rápido y en la tabla de Información de Mercado en Colombia. Fuente: [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json).

<!-- review:end co-lic-20261201s-rutin-2 -->

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-01 | „no tiene registros vigentes“ → eliminado | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | „dado que no hay registros vigentes“ → eliminado del pendiente | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | Indicación Original: «Multivitaminas y otros minerales, inclui» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-01 | description: «Multivitaminas y otros minerales, inclui» → «No consta en los datos locales» | Corregido | [INVIMA: Código Único de Medicamentos (datos.gov.co)](https://www.datos.gov.co/resource/i7cb-raxc.json) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 2 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

