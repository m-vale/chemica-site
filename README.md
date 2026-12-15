# Chemica Inc. Website

Static marketing site for [Chemica Inc.](https://chemicainc.com/) — fine chemical
manufacturing and organic chemistry R&D. Built with [Hugo](https://gohugo.io/)
(no theme dependency; all layouts and CSS live in this repo).

## Pages

| Page | Path | Notes |
|------|------|-------|
| Home | `/` | Hero, stats, industries, capabilities, CTA |
| About | `/about/` | History, leadership, industries, facility |
| Services | `/services/` | R&D, synthesis, process development, manufacturing, analytics |
| Contact | `/contact/` | Form + contact details |

## Local development

Requires Hugo **extended** v0.172+ (any recent release works):

```sh
hugo server -D        # dev server with live reload at http://localhost:1313
hugo --minify         # production build into public/
```

## Deployment

Two supported targets:

### 1. GitHub Pages (automated)

Pushing to `main` triggers `.github/workflows/deploy.yml`, which builds the
site with Hugo and deploys `public/` to GitHub Pages. No extra setup beyond
enabling Pages (Settings → Pages → Source: GitHub Actions) on the repo.

### 2. Shared hosting (chemica-inc.com)

The production domain runs on LiteSpeed/cPanel shared hosting. Build locally
and upload the contents of `public/` to the web root. The contact form works
as-is: `static/contact.php` is copied into `public/` by Hugo and handles form
submissions via PHP `mail()`.

## Contact form

The form provider is configured in `config.toml` under `[params]`:

- `form_provider = "php"` (default) — posts to `/contact.php`; needs PHP +
  `mail()` on the host. Keep `RECIPIENT` in `static/contact.php` in sync with
  `params.email`.
- `form_provider = "formspree"` — set `formspree_endpoint` to your Formspree
  form URL.
- `form_provider = "web3forms"` — set `web3forms_key` to your Web3Forms access
  key.

The form includes a honeypot field (`website`) and server-side validation;
submissions redirect to `/contact/?status=success|error`.

## Content

All page copy lives in `content/**/_index.md`. Home-page sections (hero,
stats, industries, capabilities, CTA) are data-driven from the front matter of
`content/_index.md` — edit there, not in `layouts/index.html`.

Site-wide settings (contact details, SEO description, form provider) are in
`config.toml` under `[params]`.