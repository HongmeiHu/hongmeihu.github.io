---
title: "Reading Notes"
permalink: /reading-notes/
---

# Reading Notes

{% assign notes = site.readingnotes | sort: "date" | reverse %}

{% for note in site.readingnotes %}
- {{ note.date | date: "%Y-%m-%d" }}:
  [{{ note.title }}]({{ note.url }})
{% endfor %}
