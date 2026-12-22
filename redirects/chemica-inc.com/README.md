# Legacy domain redirects: chemica-inc.com → chemicainc.com

Goal: every path the OLD site (chemica-inc.com) served lands on the right
place on the NEW site (chemicainc.com). Nothing is deleted on the old host —
it stays up as a redirector, preserving old links, bookmarks, and
search-engine equity.

## Chosen implementation: mapping lives on the NEW site (no old-host files)

The old host (legacy Turbify/Yahoo cPanel, LiteSpeed, cpanel235.turbify.biz,
IP 20.102.43.0) runs a **path-preserving wildcard 301** configured in the
Turbify/cPanel UI: every request goes to `https://chemicainc.com/<same-path>`.
Its document root is not easily accessible (inherited Yahoo site), so no
`.htaccess` is deployed there — and none is needed:

    chemica-inc.com/<old-path>
        --301 (old host cPanel wildcard, server-side)-->
        chemicainc.com/<old-path>
        --redirect stub page (served by GitHub Pages from static/)-->
        chemicainc.com/<correct new page>

The new site serves 23 tiny stub pages at the old paths. Each stub does a
meta-refresh (+ JS `location.replace` + clickable fallback) to its target,
carries `noindex,follow` and a `canonical` to the target. Google treats
meta-refresh redirects like 301s; the first hop is a true server-side 301.
Stubs are static files, so they never appear in sitemap.xml.

- Generator: `make-stubs.py` (this folder) — edit TARGETS, re-run, `hugo`.
- Output: `static/<old-path>.html` (23 files, committed).
- When product content ships (new collaborator), update the deferred entries
  in TARGETS to their real new pages and regenerate.

## Optional upgrade path: `.htaccess` (true 301 on every hop)

If root/vhost access to the old host is ever obtained (or Turbify support
will add vhost rules), `.htaccess` in this folder replaces the whole chain
with single-hop server-side 301s: deploy to the old docroot AFTER removing
the cPanel wildcard redirect (vhost-level rules run before .htaccess). Not
required for the current setup.

## Old-path inventory (crawl results)

Source: complete Wayback Machine index of chemica-inc.com (captures
2008-12-03 through 2021-12-26), with each page's content verified against the
archived snapshots, plus live probes of both hosts (2026-12-17).

25 HTML pages, in two site generations:

| Old path (chemica-inc.com)              | Old page title (verified)          | Stub target (chemicainc.com) |
|-----------------------------------------|------------------------------------|------------------------------|
| `/` , `/index.html`                     | Home                               | (no stub — served natively)  |
| `/aboutus.html`                         | About Us                           | `/about/`                    |
| `/contactus.html`                       | Contact Us                         | `/contact/`                  |
| `/page_contact.html`                    | Contact (2009 gen)                 | `/contact/`                  |
| `/services.html`                        | Services                           | `/services/`                 |
| `/page_services.html`                   | Services (2009 gen)                | `/services/`                 |
| `/page_capabilities.html`               | Capabilities                       | `/services/`                 |
| `/page_process_development.html`        | Process Development                | `/services/`                 |
| `/page_lit_searches.html`               | Literature Searches                | `/services/`                 |
| `/products.html`                        | Products                           | `/` (deferred)               |
| `/page_product_catagories.html`         | Product Categories (2009 gen)      | `/` (deferred)               |
| `/page_specialtylist.html`              | Specialty List                     | `/` (deferred)               |
| `/specchems.html`                       | Specialty Chemicals                | `/` (deferred)               |
| `/Indchems.html`                        | Industrial Fine Chemicals          | `/` (deferred)               |
| `/dietings.html`                        | Dietary Ingredients                | `/` (deferred)               |
| `/parmaapis.html`                       | Active Pharmaceutical Ingredients  | `/` (deferred)               |
| `/page_pharmaapi.html`                  | Pharma API (2009 gen)              | `/` (deferred)               |
| `/pharmaints.html`                      | Pharmaceutical Intermediates       | `/` (deferred)               |
| `/page_pharmaintermediates.html`        | Pharma Intermediates (2009 gen)    | `/` (deferred)               |
| `/pheroms.html`                         | Pheromones                         | `/` (deferred)               |
| `/page_pheromones.html`                 | Pheromones (2009 gen)              | `/` (deferred)               |
| `/uvabs.html`                           | UV Absorbers                       | `/` (deferred)               |
| `/page_uvabsorbers.html`                | UV Absorbers (2009 gen)            | `/` (deferred)               |
| `/jobs.html`                            | Job Opportunities (Feb 2015)       | `/` (deferred)               |

Non-page paths (old static assets `/clipart/**`, `/sitebuilder/**`,
`/LogoChemica_files/**`, `/images/*.jpg`, `/chemica_styles.css`) pass through
the wildcard to the new site and 404 there — they have no meaningful
counterparts and were deliberately left unmapped. `/robots.txt`,
`/sitemap.xml`, `/favicon.ico` were 404 on the old site; the wildcard sends
them to the new site's equivalents (robots/sitemap exist there; favicon.ico
does not — minor, browsers tolerate it).

`www.chemica-inc.com` resolves to the same host (verified 2026-12-17), so it
is covered by the same wildcard. `cpanel.`, `webdisk.`, `webmail.` are service
subdomains, out of scope.

## Decisions (2026-12-17)

1. **No careers page on the new site.** The stale Feb 2015 job posting must
   not be perpetuated. `/jobs.html` stub → homepage.
2. **Product pages deferred.** Product content work is coming (new
   collaborator). Until real product pages exist, the 14 old product-list
   page stubs → homepage. Update TARGETS in make-stubs.py when they ship.

## Turbify actions required

**None.** Leave the existing cPanel wildcard redirect exactly as it is
(path-preserving). It is the first hop of the chain. The only remaining step
is deploying this repo (commit + push → GitHub Pages rebuild).

## Verify after deploy

Old domain (first hop — works today):

    curl -sI https://chemica-inc.com/aboutus.html    -> 301  https://chemicainc.com/aboutus.html
    curl -sI https://www.chemica-inc.com/products.html -> 301  https://chemicainc.com/products.html

New domain (second hop — works after Pages deploys this repo):

    curl -s  https://chemicainc.com/aboutus.html     -> 200, meta refresh to /about/
    curl -s  https://chemicainc.com/jobs.html        -> 200, meta refresh to /
    curl -s  https://chemicainc.com/sitemap.xml      -> still only /, /about/, /services/, /contact/
    curl -s  https://chemicainc.com/robots.txt       -> Allow: / (no Disallow lines)

## Sitemap / robots status

- New site `sitemap.xml`: lists only `https://chemicainc.com/`, `/about/`,
  `/services/`, `/contact/` — no old paths, no stubs.
- New site `robots.txt`: `Allow: /` for all user agents — blocks nothing,
  lists nothing.
