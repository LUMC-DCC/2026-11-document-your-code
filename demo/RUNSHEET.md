# Run sheet: 17 Nov 2026

The demo folder is `analysis_final_v3/`: two scripts, no README, **no data**.
Nothing in this repo is data, and nothing should become data during the demo.

| Min | Step | Do |
| --- | --- | --- |
| 0–5 | Hook | Open `analysis_final_v3/`. Ask: could you hand this to a colleague today? |
| 5–15 | 1 · Motivation | "Why document?": the room brainstorms, then reveal. Four kinds of documentation; three layers. |
| 15–35 | 2 · In-code | Comment quiz, the "why" comment in `helpers.py`, comments that belong in Git, comment vs docstring (Python and R), what a docstring describes. Then ask the assistant to add docstrings to `helpers.py` (prompt below) and read each one next to its function. |
| 35–55 | 3 · README | README checklist. Ask the assistant to draft a README (prompt below). Check every command it lists against the code. Then the "where would you put it?" quiz. |
| 55–60 | 4 · Keep it with the code | One slide on keeping docs next to the code; one slide on licence, CITATION.cff and DOI. No demo; point to the handout. |
| 60–80 | Open floor | Participants on their own code: draft or improve a README, or review the README of a tool they use. |

There is no CSV, on purpose. When a README command needs input, use it: the README has to describe the input
format because the reader doesn't have your file. Don't create a data file to make the command run.

## Prompt: README

> Write a README.md for this folder. Cover what the code does, requirements, how to install and run it
> with exact commands, the expected input format, and how to cite it. Don't invent anything you can't
> see in the code; write TODO instead.

## Prompt: docstrings

> Add NumPy-style docstrings to every function in helpers.py. Describe the parameters, the return value,
> and any errors the code can raise. Only describe behaviour you can see in the code; don't change the code.

## Before the session

- [ ] Dry run of both prompts; write what the AI got wrong on the two "Checked live" slides
- [ ] Answer from Anna on LUMC rules for publishing code (only needed for the "next step" slide)
- [ ] Optional, only if questions go deeper: sandbox Zenodo account, throwaway demo repo, `pip install cffconvert`
