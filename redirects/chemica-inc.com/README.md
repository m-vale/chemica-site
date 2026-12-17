# Legacy domain redirects: chemica-inc.com → chemicainc.com

Server-side 301 rules so the paths the OLD site (chemica-inc.com) served land
on the right place on the NEW site (chemicainc.com). Nothing is deleted on the
old host — it stays up as a redirector, preserving old links, bookmarks, and
search-engine equity.

## Why the rules live here (in the Hugo repo)

The new site runs on GitHub Pages, which is static-only and cannot emit 301s.
The old domain is served by a legacy Turbify (formerly Yahoo small business)
cPanel host — LiteSpeed, `cpanel235.turbify.biz`, IP 20.102.43.0 — which is
Apache-compatible and honors `.htaccess`. So the 301 rules are kept version-
controlled in this repo and deployed to the OLD host's document root.

## Old-path inventory (crawl results)

Source: complete Wayback Machine index of chemica-inc.com (captures
2008-12-03 through 2021-12-26), with each page's content verified against the
archived snapshots, plus live probes of the old host (2026-12-17).

25 HTML pages, in two site generations:

| Old path (chemica-inc.com)              | Old page title (verified)          | New target (chemicainc.com) |
|-----------------------------------------|------------------------------------|-----------------------------|
| `/` , `/index.html`                     | Home                               | `/`                         |
| `/aboutus.html`                         | About Us                           | `/about/`                   |
| `/contactus.html`                       | Contact Us                         | `/contact/`                 |
| `/page_contact.html`                    | Contact (2009 gen)                 | `/contact/`                 |
| `/services.html`                        | Services                           | `/services/`                |
| `/page_services.html`                   | Services (2009 gen)                | `/services/`                |
| `/page_capabilities.html`               | Capabilities                       | `/services/`                |
| `/page_process_development.html`        | Process Development                | `/services/`                |
| `/page_lit_searches.html`               | Literature Searches                | `/services/`                |
| `/products.html`                        | Products                           | `/` (deferred)              |
| `/page_product_catagories.html`         | Product Categories (2009 gen)      | `/` (deferred)              |
| `/page_specialtylist.html`              | Specialty List                     | `/` (deferred)              |
| `/specchems.html`                       | Specialty Chemicals                | `/` (deferred)              |
| `/Indchems.html`                        | Industrial Fine Chemicals          | `/` (deferred)              |
| `/dietings.html`                        | Dietary Ingredients                | `/` (deferred)              |
| `/parmaapis.html`                       | Active Pharmaceutical Ingredients  | `/` (deferred)              |
| `/page_pharmaapi.html`                  | Pharma API (2009 gen)              | `/` (deferred)              |
| `/pharmaints.html`                      | Pharmaceutical Intermediates       | `/` (deferred)              |
| `/page_pharmaintermediates.html`        | Pharma Intermediates (2009 gen)    | `/` (deferred)              |
| `/pheroms.html`                         | Pheromones                         | `/` (deferred)              |
| `/page_pheromones.html`                 | Pheromones (2009 gen)              | `/` (deferred)              |
| `/uvabs.html`                           | UV Absorbers                       | `/` (deferred)              |
| `/page_uvabsorbers.html`                | UV Absorbers (2009 gen)            | `/` (deferred)              |
| `/jobs.html`                            | Job Opportunities (Feb 2015)       | `/` (deferred)              |

"Deferred" = no explicit rule; the path falls through to the homepage
catch-all. Non-page paths (old static assets `/clipart/**`, `/sitebuilder/**`,
`/LogoChemica_files/**`, `/images/*.jpg`, `/chemica_styles.css`) also hit the
catch-all. `/robots.txt` and `/sitemap.xml` (both 404 on the old site) and
`/favicon.ico` get explicit rules to the new site's equivalents.

`www.chemica-inc.com` resolves to the same host/docroot (verified 2026-12-17),
so it is covered by the same rules. `cpanel.`, `webdisk.`, `webmail.` are
service subdomains, out of scope.

## Decisions (2026-12-17)

1. **No careers page on the new site.** The stale Feb 2015 job posting must
   not be perpetuated. `/jobs.html` has no explicit rule → homepage.
2. **Product pages deferred.** Product content work is coming (new
   collaborator). Until real product pages exist on the new site, all 14 old
   product-list pages have no explicit rule → homepage. When product pages
   ship, add explicit rules for these paths pointing at their new targets
   (the list is in the `.htaccess` comment block).

## Current state of the old host (verified 2026-12-17)

The old host runs a **path-preserving wildcard catch-all 301** (implemented
by the site owner): every request goes to `https://chemicainc.com/<same-path>`.
That 404s on the new site for most legacy paths (`/aboutus.html`, `/products`,
`/clipart/**`, …). This `.htaccess` replaces that behavior with per-path 301s
plus a homepage catch-all for everything else.

## Deploy on Turbify (user-side steps)

Where the current wildcard redirect was implemented determines the step:

**Case A — the wildcard lives in a `.htaccess` file (docroot):**
1. Download/backup the existing `.htaccess`.
2. Replace its contents with this file (`redirects/chemica-inc.com/.htaccess`).
   In cPanel File Manager: enable "Show Hidden Files (dotfiles)", open the
   chemica-inc.com docroot, edit/replace `.htaccess`.

**Case B — the wildcard was configured via cPanel → Redirects (Domains) or
host-level config:**
1. DELETE that redirect entry first. Vhost-level rules execute BEFORE
   `.htaccess`, so the wildcard would swallow every request and this file
   would never run.
2. Upload this file as `.htaccess` into the chemica-inc.com document root
   (if the account hosts multiple domains, confirm you are in the right
   docroot — cPanel shows it under the domain's document root path).

**If requests still follow the old wildcard behavior after upload**, the host
is ignoring `.htaccess` (`AllowOverride None`): ask Turbify support to enable
overrides for the domain, or to place the rules in the vhost config — in that
case add a leading `/` to each RewriteRule pattern.

Nothing else is needed on Turbify: no sitemap/robots changes (the new site
serves clean ones, and the explicit robots/sitemap rules on the old host keep
crawlers pointed at the new site's files). When the old site is eventually
deprecated, this file is self-contained — keep the domain pointed at this
host for as long as old links should keep working.

## Verify after deploy

    curl -sI https://chemica-inc.com/                        -> 301  https://chemicainc.com/
    curl -sI https://chemica-inc.com/index.html              -> 301  https://chemicainc.com/
    curl -sI https://chemica-inc.com/aboutus.html            -> 301  https://chemicainc.com/about/
    curl -sI https://chemica-inc.com/contactus.html          -> 301  https://chemicainc.com/contact/
    curl -sI https://chemica-inc.com/page_uvabsorbers.html   -> 301  https://chemicainc.com/services/
    curl -sI https://chemica-inc.com/INDCHEMS.HTML           -> 301  https://chemicainc.com/services/   (case-insensitive)
    curl -sI https://chemica-inc.com/jobs.html               -> 301  https://chemicainc.com/            (deferred -> homepage)
    curl -sI https://chemica-inc.com/dietings.html           -> 301  https://chemicainc.com/            (deferred -> homepage)
    curl -sI https://chemica-inc.com/robots.txt              -> 301  https://chemicainc.com/robots.txt
    curl -sI https://chemica-inc.com/whatever-unknown        -> 301  https://chemicainc.com/
    curl -sI https://www.chemica-inc.com/products.html       -> 301  https://chemicainc.com/

## Sitemap / robots status

- New site `sitemap.xml`: lists only `https://chemicainc.com/`, `/about/`,
  `/services/`, `/contact/` — no old paths.
- New site `robots.txt`: `Allow: /` for all user agents — blocks nothing,
  lists nothing.
- Old host `robots.txt` / `sitemap.xml`: currently 301 to the new site's
  files (wildcard catch-all); after deploy the explicit rules keep that.
