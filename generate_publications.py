
import os
import re
import json
import hashlib
import bibtexparser
from datetime import date

INPUT = "publications.bib"
OUTPUT = "_publications"

os.makedirs(OUTPUT, exist_ok=True)

with open(INPUT, encoding="utf-8") as f:
    database = bibtexparser.load(f)

def clean(value):
    if not value:
        return ""
    value = re.sub(r"[{}]", "", str(value))
    return re.sub(r"\s+", " ", value).strip()

def is_hongmei(author):
    name = clean(author).lower()
    return (
        "hu, hongmei" in name
        or name == "hongmei hu"
        or name == "hu, h"
        or name == "h. hu"
    )

def category(entry):
    kind = entry.get("ENTRYTYPE", "").lower()

    if kind == "article":
        return "Journal articles"
    if kind in ("inproceedings", "conference"):
        return "Conference papers"
    if kind in ("incollection", "inbook", "book"):
        return "Book chapters"
    if kind in ("misc", "software"):
        return "Datasets and software"
    return "Other publications"

def get_doi(entry):
    text = " ".join(
        str(entry.get(k, "")) for k in ("doi", "url", "publisher")
    )
    match = re.search(
        r"10\.\d{4,9}/[-._;()/:A-Z0-9]+",
        text,
        re.I
    )
    return "https://doi.org/" + match.group(0).rstrip(".,") if match else ""

def make_slug(title):
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower())
    return slug.strip("-")[:65]

seen = set()
created = 0
excluded = 0

for entry in database.entries:
    authors = [
        clean(a) for a in entry.get("author", "").split(" and ")
    ]

    # Include only records listing Hongmei Hu as an author
    if not any(is_hongmei(a) for a in authors):
        excluded += 1
        continue

    title = clean(entry.get("title"))
    year = clean(entry.get("year"))

    if not title or not year.isdigit():
        print("Skipped incomplete record:", title)
        excluded += 1
        continue

    year = int(year)

    # Remove duplicate title/year combinations
    signature = (
        re.sub(r"[^a-z0-9]", "", title.lower()),
        year
    )

    if signature in seen:
        print("Duplicate skipped:", title)
        continue

    seen.add(signature)

    venue = clean(
        entry.get("journal")
        or entry.get("booktitle")
        or entry.get("school")
        or entry.get("publisher")
    )

    doi = get_doi(entry)

    # Highlight Hongmei Hu in the author list
    formatted_authors = []
    for author in authors:
        if is_hongmei(author):
            formatted_authors.append(
                "<strong>" + author + "</strong>"
            )
        else:
            formatted_authors.append(author)

    author_text = ", ".join(formatted_authors)

    citation = author_text + ". " + title + "."
    if venue:
        citation += " <em>" + venue + "</em>."
    citation += " " + str(year) + "."

    if doi:
        citation += ' <a href="' + doi + '">DOI</a>.'

    filename = (
        str(year) + "-" + make_slug(title) + ".md"
    )

    permalink = (
        "/publication/" + str(year) + "-" + make_slug(title)
    )

    fields = {
        "title": title,
        "collection": "publications",
        "category": category(entry),
        "date": date(year, 1, 1).isoformat(),
        "venue": venue,
        "authors": authors,
        "citation": citation,
        "permalink": permalink,
        "paperurl": doi
    }

    filepath = os.path.join(OUTPUT, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write("---\n")
        for key, value in fields.items():
            f.write(key + ": " + json.dumps(
                value, ensure_ascii=False
            ) + "\n")
        f.write("---\n\n")
        f.write(citation + "\n")

    created += 1

print("\nPublication generation complete.")
print("Publication files created:", created)
print("Records excluded:", excluded)
print("Output directory:", OUTPUT)
