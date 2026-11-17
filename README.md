# Coding Café — 17 November 2026

**Document your code so others can understand and run it.**
Tuesday 17 Nov, 13:00–14:30, J-01-128. Drop in, no registration.

The Coding Café is part of the LUMC-DCC project on research software training, funded by NWO (500.030.2403).

## What's here

| Folder | Contents |
| --- | --- |
| `slides/` | The slide deck (Slidev). Entry: `slides/slides.md` |
| `demo/analysis_final_v3/` | The demo code: two Python scripts with no README. Code only, no data. |
| `demo/RUNSHEET.md` | Demo steps and the prompts used to let an AI assistant draft documentation |

## Running order (80 min)

| Min | Section |
| --- | --- |
| 0–5 | Hook: `analysis_final_v3` |
| 5–15 | Why document, and what kinds of documentation exist |
| 15–35 | In-code documentation: names, comments, docstrings; an AI drafts docstrings and we check them |
| 35–55 | README: an AI drafts one and we run every command; what belongs where |
| 55–60 | Keep documentation with the code; next step: licence, citation, DOI |
| 60–80 | Open floor on your own code |

## Credits

The deck is built on the CodeRefinery lesson
[How to document your research software](https://coderefinery.github.io/documentation/)
([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), doi:10.5281/zenodo.8280234).
Slides adapted from it are marked on the slide. CodeRefinery does not endorse this deck.

The visual style is inspired by [Casual yet professional](https://www.figma.com/community/file/1387156853970267522)
by Noah Levin (Figma Community, CC BY 4.0).

## Run it

```bash
npm install
npm run dev
```

Pushing to `main` deploys the deck to GitHub Pages via `.github/workflows/deploy.yml`.
