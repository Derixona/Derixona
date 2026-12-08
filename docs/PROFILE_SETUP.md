# Profile README setup

This is for **Derixona/Derixona**, the special public repository displayed on
[the Derixona GitHub profile](https://github.com/Derixona), not the Richsteve
school repository. Keep `README.md` at the repository root.

## What is included

- `README.md` — the profile content and links.
- `assets/` — local SVG banners, numbered section headings, toolbox, four
  project cards, contact buttons, direction panel, stats and contribution graph.
- `scripts/build_brand_assets.py` — rebuilds the static artwork.
- `scripts/build_code_rain.py` — rebuilds the decorative blue terminal animation.
- `scripts/update_activity.py` — refreshes the two data-driven SVGs from GitHub.
- `.github/workflows/update-profile.yml` — refreshes activity daily and on demand.

All artwork uses native SVG text and shapes: no external fonts, trackers, badge
services, JavaScript inside images or paid services. Upload the assets with the
README; copying only the Markdown will leave broken images.

## Brand

The colours come from the portfolio stylesheet at
https://ogaba-gabriel-eko.onrender.com/style.css:

| Use | Colour |
| --- | --- |
| Primary blue | `#0758E8` |
| Dark ink | `#101A2D` |
| Page tint | `#F7FAFF` |
| Soft blue | `#EDF4FF` |
| Blue wash | `#E3EFFF` |
| Supporting text | `#34445F` |
| Muted text | `#62718A` |
| Borders | `#DCE6F4` |

GitHub strips arbitrary README CSS and scripts. The SVG artwork preserves the
white-and-blue brand in both GitHub themes; GitHub controls the surrounding
page colour and Markdown typography. This is intentional, not a live-site theme
switcher. Native SVG text uses system fonts for portability.

## Apply the patch to an existing local clone

First commit any unrelated local changes. Do not reset or overwrite your work.
Download `Derixona-Profile-README.patch` to Downloads, then:

```bash
cd ~/Derixona
git status
git pull --rebase origin main
git apply --check ~/Downloads/Derixona-Profile-README.patch &&
git apply --index ~/Downloads/Derixona-Profile-README.patch &&
git commit -m "Redesign profile README with portfolio branding" &&
git push origin main
```

If you do not yet have a local clone:

```bash
cd ~
git clone https://github.com/Derixona/Derixona.git
cd Derixona
```

Then run the apply/commit/push steps above. Stop and inspect any error. Do not
force-push. The patch is based on the public `main` read during preparation;
it may need updating if that README changes before you apply it.

## Alternative: upload the ZIP contents

Extract `Derixona-Profile-README.zip`. Upload the **contents** of its `Derixona/`
folder to the repository root. Keep the `assets`, `scripts`, `docs` and `.github`
folders intact. `.github` is a hidden folder on some systems. Do not nest the
whole package under another `Derixona/` folder in the repository.

Use either the patch OR the ZIP, not both. The original README is backed up in
the separately delivered `Derixona-README-before.md`; Git history also preserves it.

## Enable the live activity refresh

The delivered SVGs already contain a real snapshot, so the README works without
running Actions. After pushing:

1. Open **Actions → Refresh profile activity → Run workflow**.
2. If GitHub asks you to enable Actions for this repository, enable it.
3. The workflow uses the built-in `GITHUB_TOKEN`; no personal token is needed.
4. It requests `contents: write` solely to commit the two refreshed SVGs.
5. Repository or organisation policies may prevent bot pushes. A blocked push
   leaves the last good images in place; inspect the Actions log.

GitHub schedules are best-effort, can be delayed, and can be disabled on an
inactive public repository. The on-demand button remains useful. The public
calendar parser may need maintenance if GitHub changes its calendar markup.
Source failures cause the generator to exit before replacing the assets; it
never fabricates counts. The artwork is a snapshot, not a real-time dashboard.
Automated refresh commits can themselves contribute to GitHub's activity graph.

## Edit content later

Plain-text biography, contact details and project notes are in `README.md`.
The banner, section headings, toolbox and direction panel have responsive SVG
variants; project cards use fixed natural widths plus GitHub’s max-width rule
so they stack on narrow screens.

Card copy, banner text and visual labels are in `scripts/build_brand_assets.py`.
After changing those:

```bash
python3 scripts/build_brand_assets.py
python3 scripts/build_code_rain.py
python3 scripts/update_activity.py
```

Both scripts use only Python's standard library. The activity updater makes
public HTTPS requests. An optional local `GITHUB_TOKEN` raises the API rate limit;
never put a token in the README, command history or a committed file.

CampusFlow is explicitly described as collaborative; no certifications,
employment history or unverified security-lab accomplishments have been added.

## Blue code-rain animation

`assets/code-rain.svg` is a self-contained, CSS-animated SVG. It uses no
JavaScript, external fonts or network requests. Streams fall from top to bottom
in portfolio blues on a dark ink background. Reduced-motion preferences show a
static arrangement through the `code-rain-static.svg` picture source (also
covered by a media query inside the animated file). GitHub renders it as an image; clients that suppress SVG
animation may show a still frame. It is decorative, not contribution activity.

The real calendar remains in the expandable section below the animation. The
activity workflow updates only the real stats/calendar files and cannot replace
the animation. Run `python3 scripts/build_code_rain.py` after changing its design.
