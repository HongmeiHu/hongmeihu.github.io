---
title: "Reading Notes"
permalink: /reading-notes/
---

# Reading Notes

{% for note in site.readingnotes %}
- [{{ note.title }}]({{ note.url }})
{% endfor %}
