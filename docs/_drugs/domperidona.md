---
layout: default
title: Domperidona
parent: Solo Predicción del Modelo (L5)
nav_order: 295
evidence_level: L5
indication_count: 1
drugbank_id: DB01184
monitor_inn: "Domperidone"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-12-22
description: "Domperidona: nueva indicación predicha, Síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis) (nivel de evidencia L5). Indicación original: DOMPERIDONA"
---

# Domperidona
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

## Domperidona: Síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis)
{: .text-alpha }

## Resumen en Una Frase

Domperidona es un fármaco comercializado en Colombia en tabletas y suspensión oral por varios laboratorios.
El modelo TxGNN predice que podría ser efectivo para el **síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que respalden esta dirección; se trata solo de una predicción del modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | DOMPERIDONA |
| Nueva Indicación Predicha | Síndrome nefrogénico de antidiuresis inapropiada (nephrogenic syndrome of inappropriate antidiuresis) |
| Puntaje de Predicción TxGNN | 0.9908 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 8 de 8) |
| Número de Registros Sanitarios | 8 (vigentes: 8) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Los datos compilados para este informe no incluyen el mecanismo de acción detallado del fármaco. Según la información conocida, la domperidona es un antagonista periférico del receptor de dopamina D2. Un vínculo posible sería una modulación dopaminérgica del manejo renal del agua o de la liberación de vasopresina, pero esta hipótesis es especulativa.

El síndrome nefrogénico de antidiuresis inapropiada se debe a mutaciones con ganancia de función del receptor V2 de vasopresina (AVPR2) o, en algunos casos, a cambios en la señalización relacionada con GNAS, lo que produce antidiuresis independiente de la vasopresina. Como el defecto primario es la actividad constitutiva del receptor V2, situada por debajo de la secreción de vasopresina, no se espera que un antagonista D2 lo corrija.

Por ello, cualquier beneficio tendría que demostrarse primero con trabajo mecanístico y preclínico. El puntaje alto del modelo (0,9908) es solo una predicción computacional y no sustituye la evidencia experimental o clínica.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 19965794 | MOPERID TABLETAS | TABLETA | DOMPERIDONA | Vigente |
| 19967544 | MOPERID® | SUSPENSION ORAL | DOMPERIDONA | Vigente |
| 19987925 | DOMPERIDONA 10 MG TABLETAS | TABLETA | DOMPERIDONA | Vigente |
| 20037590 | DOMPERIDONA SUSPENSION 1 MG/ML | SUSPENSION ORAL | DOMPERIDONA | Vigente |
| 20063705 | DOMPERIX® | SUSPENSION ORAL | DOMPERIDONA | Vigente |

Se muestran 5 de 8 registros sanitarios de este principio activo en los datos del INVIMA, Código Único de Medicamentos; primero los vigentes.

<!-- licenses:end -->

Se muestran 5 de los 8 registros vigentes de productos de un solo principio activo.

<!-- review:begin co-lf-20261225-domperidona-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Domperidona los datos contienen 8 registro(s): 8 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | TABLETA | 5 |
| Forma farmacéutica | SUSPENSION ORAL | 3 |
| Titular del registro | LABORATORIOS SIEGFRIED S.A.S. | 2 |
| Titular del registro | GENFAR S.A. | 2 |
| Titular del registro | EUROFARMA COLOMBIA S.A.S. | 2 |
| Titular del registro | JOINPHARM S.A.S. | 1 |
| Titular del registro | MOMENTA FARMACEUTICA S.A.S. | 1 |
| Descripción ATC | DOMPERIDONA | 8 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 8 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-domperidona-1 -->

## Consideraciones de Seguridad

- **Riesgo cardíaco**: la domperidona se asocia con prolongación del intervalo QT y riesgo de arritmias. Esto debe considerarse con especial cuidado en poblaciones con alteraciones electrolíticas, como la hiponatremia.

No se dispone de datos de interacciones farmacológicas. Consultar el prospecto para información de seguridad adicional.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
No existe ningún ensayo clínico ni publicación que estudie esta enfermedad, por lo que la predicción se mantiene en nivel L5. Además, el mecanismo propuesto es poco plausible, dado que el defecto de la enfermedad está en el receptor V2 y no en la vía dopaminérgica.

**Para avanzar se necesita:**
- Datos detallados del mecanismo de acción
- Estudios mecanísticos y preclínicos que demuestren un efecto de la domperidona sobre el manejo renal del agua
- Revisión del prospecto aprobado en Colombia para completar la información de advertencias y contraindicaciones
- Evaluación del riesgo de prolongación del QT en pacientes con alteraciones electrolíticas

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron.

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 8 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

