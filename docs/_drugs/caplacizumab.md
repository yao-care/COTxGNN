---
layout: default
title: Caplacizumab
parent: Solo Predicción del Modelo (L5)
nav_order: 133
evidence_level: L5
indication_count: 9
monitor_inn: "CAPLACIZUMAB"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "hemophilia", "platelet-type bleeding disorder"]
last_modified_at: 2026-11-24
description: "Caplacizumab: nueva indicación predicha, trastorno primario de liberación plaquetaria (primary release disorder of platelets) (nivel de evidencia L5). Indicación original: CAPLACIZUMAB"
---

# Caplacizumab
{: .fs-9 }

Nivel de evidencia: **L5** | Indicaciones predichas: **9** 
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

## Caplacizumab: anticuerpo nanobody anti-vWF (dominio A1) → trastorno primario de liberación plaquetaria (primary release disorder of platelets)
{: .text-alpha }

## Resumen en Una Frase

Caplacizumab es un nanocuerpo humanizado dirigido contra el factor de von Willebrand (vWF) que bloquea la interacción entre el vWF y las plaquetas.
El modelo TxGNN predice que podría ser efectivo para **trastorno primario de liberación plaquetaria (primary release disorder of platelets)**,
pero actualmente **no hay ensayos clínicos ni publicaciones** que estudien directamente esta enfermedad; la predicción se basa solo en el modelo.

## Resumen Rápido

| Item | Contenido |
|------|------|
| Indicación Original | CAPLACIZUMAB |
| Nueva Indicación Predicha | trastorno primario de liberación plaquetaria (primary release disorder of platelets) |
| Puntaje de Predicción TxGNN | 1,0000 |
| Nivel de Evidencia | L5 |
| Estado de Mercado en Colombia | Comercializado (registros vigentes: 1 de 1) |
| Número de Registros Sanitarios | 1 (vigentes: 1) |
| Decisión Recomendada | Hold |

## ¿Por qué es Razonable esta Predicción?

Según la sección «Mechanism of Action» de la información de prescripción aprobada por la FDA de EE. UU. (Prescribing Information) para Caplacizumab (traducción no oficial): «Caplacizumab-yhdp se dirige al dominio A1 del vWF e inhibe la interacción entre el vWF y las plaquetas, con lo que reduce tanto la adhesión plaquetaria mediada por el vWF como el consumo de plaquetas.» Texto original en inglés: "Caplacizumab-yhdp targets the A1-domain of vWF, and inhibits the interaction between vWF and platelets, thereby reducing both vWF-mediated platelet adhesion and platelet consumption." ([DailyMed: Cablivi (caplacizumab) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2348f06e-8004-4040-832e-e9e86a39f905), versión del 2026-04-24; consultado el 2026-11-19). Según la información conocida, caplacizumab es un nanocuerpo que se une al dominio A1 del vWF e impide su unión a la glicoproteína Ib (GPIb) plaquetaria, bloqueando así la adhesión plaquetaria mediada por vWF.

Los trastornos de liberación plaquetaria son defectos intrínsecos de los gránulos o de la secreción plaquetaria, que no dependen principalmente del dominio A1 del vWF. Por ello, el vínculo mecanístico es débil: la predicción proviene únicamente del modelo (puntaje 1,0000 con cuatro decimales, 0,9999983 en el valor original) y no tiene respaldo experimental o clínico.

Además, bloquear la interacción vWF-plaqueta podría empeorar el sangrado en pacientes que ya tienen una función plaquetaria alterada, lo que va en contra de un posible beneficio terapéutico.

## Evidencia de Ensayos Clínicos

Actualmente no hay ensayos clínicos relacionados registrados.

## Evidencia de Literatura

Actualmente no hay literatura relacionada disponible para esta indicación predicha.

## Información de Mercado en Colombia

<!-- licenses:begin -->

| Registro Sanitario | Nombre del Producto | Forma Farmacéutica | Descripción ATC | Estado |
|---------|------|------|------|------|
| 20176684 | CABLIVI® | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | CAPLACIZUMAB | Vigente |

Se muestra el único registro sanitario de este principio activo en los datos del INVIMA, Código Único de Medicamentos.

<!-- licenses:end -->

<!-- review:begin co-lf-20261225-caplacizumab-1 -->

## Resumen de Hechos del Registro Sanitario en Colombia

Esta tabla la genera un programa a partir de los registros sanitarios del INVIMA que se usan en este informe. Para Caplacizumab los datos contienen 1 registro(s): 1 vigente(s) y 0 cancelado(s). Las cifras de la tabla cuentan solo los registros vigentes y los valores de la columna «Valor» se copian del texto original del INVIMA, sin traducir.

| Categoría | Valor (texto original del INVIMA) | Registros vigentes |
|------|------|------|
| Forma farmacéutica | POLVO LIOFILIZADO PARA RECONSTITUIR A SOLUCION INYECTABLE | 1 |
| Titular del registro | SANOFI-AVENTIS DE COLOMBIA S.A. | 1 |
| Descripción ATC | CAPLACIZUMAB | 1 |

Fuente: registros sanitarios del INVIMA según los datos usados en este informe; recuento sobre 1 registro(s) vigente(s) en Colombia. El programa recalcula la tabla cada vez que cambian los datos de registro. Consultado el 2026-12-25

<!-- review:end co-lf-20261225-caplacizumab-1 -->

## Consideraciones de Seguridad

- **Interacciones Farmacológicas**: se identificaron 100 interacciones en total. Entre las principales de nivel mayor figuran: ácido acetilsalicílico, deferasirox, ibritumomab tiuxetán, tositumomab (incluido I-131), abciximab, acalabrutinib, trastuzumab emtansina, fondaparinux, alteplasa y anagrelida. Entre las de nivel moderado: ibuprofeno, ketorolaco, celecoxib, fluvoxamina, fenfluramina, dexfenfluramina y sibutramina. En general, se trata de fármacos que afectan la hemostasia o aumentan el riesgo de sangrado.

Por su mecanismo, caplacizumab puede aumentar el riesgo hemorrágico, lo que es especialmente preocupante en trastornos con sangrado preexistente. Para el resto de la información de seguridad, consultar el prospecto.

## Conclusión y Próximos Pasos

**Decisión: Hold**

**Justificación:**
La predicción carece de ensayos clínicos y de literatura que estudien esta enfermedad, por lo que el nivel de evidencia es L5. Además, el mecanismo antiadhesivo del fármaco podría agravar el sangrado, lo que plantea una preocupación de seguridad importante.

**Para avanzar se necesita:**
- Datos del mecanismo de acción y análisis mecanístico específico para trastornos de liberación plaquetaria
- Estudios preclínicos que evalúen el efecto del bloqueo vWF-GPIb en modelos de disfunción plaquetaria
- Revisión del prospecto del INVIMA (advertencias y contraindicaciones) para evaluar la seguridad
- Evaluación del riesgo hemorrágico antes de considerar cualquier estudio clínico

<!-- review:begin log -->

## Registro de revisión

A continuación figura el registro de revisión de esta página: afirmaciones contrastadas con los datos oficiales que usa este sitio (INVIMA, Código Único de Medicamentos). Las correcciones se limitan a afirmaciones factuales básicas; las predicciones del modelo, los niveles de evidencia y las conclusiones no se reescribieron. La frase que indicaba que no había datos sobre el mecanismo de acción se sustituyó por un extracto de la información de prescripción oficial o de la base de datos citada (con traducción no oficial).

| Fecha de revisión | Elemento | Acción | Fuente |
|------|------|------|------|
| 2026-11-19 | Frase «no se dispone de datos del mecanismo de acción» sustituida por un extracto de la ficha técnica de EE. UU. | Frase sobre la falta de datos del mecanismo de acción sustituida por un extracto con fuente | [DailyMed: Cablivi (caplacizumab) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2348f06e-8004-4040-832e-e9e86a39f905) |
| 2026-12-25 | Resumen de hechos del registro sanitario en Colombia (recuento sobre 1 registro(s) vigente(s)) | Sección con fuente añadida | [INVIMA — Consulta de Registros Sanitarios (CUM)](https://www.invima.gov.co/consultas-registros-y-documentos-asociados) |

<!-- review:end log -->

## Descargo de responsabilidad

Este contenido es solo con fines de investigación y no constituye asesoramiento médico.
Se requiere validación clínica antes de cualquier aplicación clínica.

---

