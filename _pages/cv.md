---
layout: archive
title: ""
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
---

{% include base_path %} 

# Education

- 2004–2008: PhD, Signal and Information Processing, Southeast University
- 2000–2003: MSc, Measurement and Control, Jiangsu University
- 1996–2000: BSc, Mechanical Design and Theory, Jiangsu University

# Work experience

- **2013–Present:** Senior Research Fellow, University of Oldenburg
- **2012–2013:** Associate Professor, Jiangsu University
- **2010–2012:** Marie Curie Senior Research Fellow, University of Southampton
- **2008–2009:** Lecturer, Jiangsu University
- **2004–2008:** PhD Researcher, Southeast University
- **2000–2004:** Teaching Assistant, Jiangsu University


# Publications

My publications are listed below in reverse chronological order.

For citation information and additional publications, visit my
[Google Scholar profile](https://scholar.google.com/citations?user=nltzqZkAAAAJ&hl=en).
  
{% assign journal_pubs = site.publications | where: "category", "Journal articles" | sort: "date" | reverse %}
{% assign conference_pubs = site.publications | where: "category", "Conference papers" | sort: "date" | reverse %}
{% assign book_pubs = site.publications | where: "category", "Book chapters" | sort: "date" | reverse %}
{% assign dataset_pubs = site.publications | where: "category", "Datasets and software" | sort: "date" | reverse %}
{% assign other_pubs = site.publications | where: "category", "Other publications" | sort: "date" | reverse %}

## Journal Articles

{% for post in journal_pubs %}
- **{{ post.date | date: "%Y" }}.** {{ post.title }}. *{{ post.venue }}*{% if post.paperurl %} ([DOI / paper]({{ post.paperurl }})){% endif %}
{% endfor %}

## Conference Papers

{% for post in conference_pubs %}
- **{{ post.date | date: "%Y" }}.** {{ post.title }}. *{{ post.venue }}*{% if post.paperurl %} ([DOI / paper]({{ post.paperurl }})){% endif %}
{% endfor %}


## Book Chapters

{% for post in book_pubs %}
- **{{ post.date | date: "%Y" }}.** {{ post.title }}. *{{ post.venue }}*{% if post.paperurl %} ([DOI / paper]({{ post.paperurl }})){% endif %}
{% endfor %}

## Datasets and Software

{% for post in dataset_pubs %}
- **{{ post.date | date: "%Y" }}.** {{ post.title }}. *{{ post.venue }}*{% if post.paperurl %} ([DOI / paper]({{ post.paperurl }})){% endif %}
{% endfor %}

## Other Publications

{% for post in other_pubs %}
- **{{ post.date | date: "%Y" }}.** {{ post.title }}. *{{ post.venue }}*{% if post.paperurl %} ([DOI / paper]({{ post.paperurl }})){% endif %}
{% endfor %}


More
====== 
* CV in pdf could be download [here](https://hongmeihu.github.io/files/Hu_CV_2023.pdf)
<embed src="https://hongmeihu.github.io/files/Hu_CV_2023.pdf" type="application/pdf" width="600px" height="500px" /> 
