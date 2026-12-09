---
title: "Reading Notes"
permalink: /reading-notes/
---

# Reading Notes

{% assign notes = site.readingnotes | sort: "title" %}

{% for note in site.readingnotes %}
- [{{ note.title }}]({{ note.url }})
{% endfor %}
