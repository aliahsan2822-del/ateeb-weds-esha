# Ateeb & Esha: Wedding Invitation

An interactive, phone and laptop friendly wedding invitation. It is a **static site with no dependencies**.

**Experience:** carved white double door (tap to open, soft generated music starts) → floral pavilion with the couple and the names behind the cupola → welcome and family names → Mehndi / Barat / Reception cards → live countdown → 3D gallery → closing scene.

## Deploy: the only file the site needs is `index.html`

The root `index.html` is **self-contained**: all styles, scripts and pictures are inside that one file (about 1.9 MB). It looks and works exactly the same whether you:

- open it directly in a browser,
- deploy it on Vercel, GitHub Pages, Netlify or Cloudflare Pages,
- or view it in any file previewer.

That means no folders can be misplaced and the page can never show up as bare, unstyled text.

### Vercel
1. Push this repository to GitHub.
2. Vercel → Add New → Project → import the repo.
3. Framework Preset: **Other**. Build Command: empty. Output Directory: empty. Root Directory: the folder that contains `index.html`.
4. Deploy. Hard refresh the site (Ctrl+F5, or clear the site's cache on your phone) after each new deployment.

### GitHub Pages
**Settings → Pages → Source: GitHub Actions.** Each push to `main` deploys through `.github/workflows/pages.yml`.

### Netlify / Cloudflare Pages
Connect the repo (or drag the folder in), no build command, publish directory `/` (or `.`).

## Edit the invitation

The readable, editable code lives in `source/`. After editing, rebuild the single file:

```bash
python3 build.py        # Python 3, standard library only
```

This rewrites the root `index.html`. Commit both `source/` and `index.html`.

| What | Where |
| --- | --- |
| Names and countdown date | `source/js/config.js` |
| Mehndi / Barat / Reception details, parents' names, messages | `source/index.html` |
| Styling and colours | `source/css/style.css` |
| Behaviour (door, parallax, gallery, rose frames, music) | `source/js/main.js` |
| Pictures | `source/assets/img/` |
| Link preview (WhatsApp, Facebook) | `<meta>` tags at the top of `source/index.html`; use a full `https://` address for `og:image` once you have a domain, and keep `assets/img/og-image.jpg` in the deployed repo |

If you ever edit only the root `index.html` by hand, remember that `build.py` will overwrite it. Make changes in `source/`.

## Folder layout

```
.
├── index.html            Built, self-contained page: deploy this
├── build.py              Builds index.html from source/
├── source/               Editable version (index.html, css/, js/, assets/)
├── assets/               favicon.svg and og-image.jpg (link preview picture)
├── .github/workflows/pages.yml   GitHub Pages deployment
├── vercel.json  netlify.toml  _headers   Hosting settings
└── README.md  package.json  robots.txt  .gitignore  .editorconfig  .nojekyll
```

## Screen support

- The door scene is sized in pure CSS from the real screen size, so it stays centred on any phone, in portrait or landscape.
- No sideways scrolling or accidental zoom: viewport tag plus overflow guards in the stylesheet.
- The rose frame on the Barat card scales down on narrow cards.
- After each change, test a small phone (about 360 px wide), a large phone (about 430 px), a tablet, a laptop and a phone in landscape.

## Notes

- Music starts on the first tap on the door (browsers block sound before a tap). The ♪ button mutes it.
- Fonts (Cormorant Garamond, Jost) load from Google Fonts. Without internet the page falls back to a serif font.
- Door, pavilion, couple and gallery pictures are the artwork supplied for this invitation.
