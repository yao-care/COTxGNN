---
layout: default
title: Noticias de salud
nav_order: 30
permalink: /news/
has_children: true
description: "Noticias de salud recopiladas automáticamente sobre los medicamentos y las indicaciones predichas de COTxGNN"
---

# Noticias de salud

<div class="key-takeaway">
Noticias de salud recopiladas automáticamente sobre los medicamentos y las indicaciones predichas de COTxGNN. Cada página enlaza al informe del medicamento y muestra por qué se relacionó cada noticia.
</div>

---

## Todas las noticias

{% assign items = site.news | where_exp: "n", "n.layout != 'id_redirect'" | sort: 'title' %}
{% if items.size == 0 %}
Todavía no hay noticias relacionadas.
{% else %}
{% for item in items %}- [{{ item.title }}]({{ item.url | relative_url }})
{% endfor %}
{% endif %}

---

<div class="disclaimer">
<strong>Descargo de responsabilidad</strong><br>
Las noticias de esta página se recopilan automáticamente y son solo de referencia para investigación; no constituyen asesoramiento médico.
</div>
