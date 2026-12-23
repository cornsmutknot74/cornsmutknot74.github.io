# smallvalleysoftware.com

The home page of Small Valley Software, made by Chris Vallis.

The sources are in `src/`. After editing them:

```
cd src
npm install --no-save @fontsource/cormorant @fontsource/alegreya-sans @fontsource/noto-serif-sc
pip install fonttools brotli
python3 build.py
```

That writes `index.html`, `apps/*/index.html`, `privacy/index.html`, `fonts/`, `js/` and `icon.svg`. Don't edit those by hand.

- `apps.py`: the words, pictures and downloads on each app's More page. The home page has its own words, in `index.html`. No counts of quotes, levels or recipes anywhere: they change.
- `index.html`, `home.js`: the home page, its sliding panels, the rotating free apps and the goat
- `scene.py`: draws the valley
- `app.html`: the More page layout, at /apps/name/
- `toys.js`: the cat and the snow
- `base.css`, `site.css`: shared styles

`get/` holds the downloads for the free apps, copied from the `builds` branch of each app's repository. Yubao's APK is signed with a debug key for now. Cloudflare's limit is 25 MB a file.

[Mingyan](https://github.com/cvallis/mingyan) and [Tuisong](https://github.com/cvallis/tuisong) are served from their own repositories at /mingyan/ and /tuisong/.

Hosted on Cloudflare. A push to `main` publishes the site; `wrangler.jsonc` holds the setup and `.assetsignore` the files that stay private. GitHub Pages stays on only so that old cvallis.github.io links keep forwarding.

Fonts: Cormorant, Alegreya Sans and Noto Serif SC, SIL Open Font License. The cat and dog are the public-domain oneko sprites.
