#!/usr/bin/env python3
"""Generate legacy-path redirect stubs into the Hugo static/ directory.

Background
----------
chemica-inc.com (old domain) is served by a legacy Turbify/LiteSpeed host
whose cPanel wildcard redirect 301s every request to
https://chemicainc.com/<same-path> (path-preserving). We cannot easily add
files to that old host's document root, so the old-path -> new-page mapping
lives HERE, on the new site: each stub below is served by GitHub Pages at the
old path and forwards to the correct new page via meta refresh (+ JS and a
clickable fallback).

Chain: chemica-inc.com/<old> --301 (old host, server-side)-->
       chemicainc.com/<old> --stub (meta refresh)--> chemicainc.com/<new>

Google treats meta-refresh redirects like 301s; the stubs are noindex so only
the target pages get indexed. Stubs are static files, so they never appear in
sitemap.xml.

Decisions (2026-12-17)
----------------------
- No careers page: jobs.html -> homepage. Stale Feb 2015 posting not migrated.
- Product content deferred (new collaborator): the 14 old product-list pages
  -> homepage. When real product pages ship, update TARGETS here and re-run.

Usage: python3 redirects/chemica-inc.com/make-stubs.py
Writes static/<name>.html for every entry in TARGETS.
"""
import os

STATIC_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "static")

# old path (as served on chemica-inc.com) -> new target on chemicainc.com
TARGETS = {
    # mapped pages
    "aboutus.html": "/about/",
    "contactus.html": "/contact/",
    "page_contact.html": "/contact/",
    "services.html": "/services/",
    "page_services.html": "/services/",
    "page_capabilities.html": "/services/",
    "page_process_development.html": "/services/",
    "page_lit_searches.html": "/services/",
    # deferred -> homepage (no careers/product content on the new site yet)
    "jobs.html": "/",
    "products.html": "/",
    "page_product_catagories.html": "/",
    "page_specialtylist.html": "/",
    "specchems.html": "/",
    "Indchems.html": "/",
    "dietings.html": "/",
    "parmaapis.html": "/",
    "page_pharmaapi.html": "/",
    "pharmaints.html": "/",
    "page_pharmaintermediates.html": "/",
    "pheroms.html": "/",
    "page_pheromones.html": "/",
    "uvabs.html": "/",
    "page_uvabsorbers.html": "/",
}

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,follow">
<meta http-equiv="refresh" content="0; url={target}">
<link rel="canonical" href="https://chemicainc.com{target}">
<title>Page Moved — Chemica Inc.</title>
<script>location.replace("{target}");</script>
</head>
<body>
<p>This page has moved. If you are not redirected automatically, <a href="{target}">continue to Chemica Inc.</a></p>
</body>
</html>
"""


def main():
    static_dir = os.path.normpath(STATIC_DIR)
    for name, target in sorted(TARGETS.items()):
        path = os.path.join(static_dir, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEMPLATE.format(target=target))
        print(f"wrote static/{name} -> {target}")
    print(f"\n{len(TARGETS)} stubs written. Rebuild with: hugo")


if __name__ == "__main__":
    main()
