title: "Reading Notes" permalink: /reading-notes/ author_profile: true
Reading Notes
{% for note in site.readingnotes %}

[{{ note.title }}]({{ note.url }}) {% endfor %}
