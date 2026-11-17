---
theme: default
title: Coding Café — Document your code so others can use it
info: |
  ## Coding Café — November 2026
  Documenting research code so a colleague (or you, a year from now) can understand and run it.
  Built on the CodeRefinery lesson "How to document your research software" (CC BY 4.0),
  with the Coding Café's own AI-drafting demos.
layout: cover
transition: slide-left
duration: 90min
mdc: true
colorSchema: light
fonts:
  sans: 'IBM Plex Sans'
  serif: 'DM Serif Display'
  mono: 'IBM Plex Mono'
---

# Document your code so others can use it

README, docstrings and comments: what goes where

<div class="meta">
<strong>Coding Café</strong> · Tuesday 17 November 2026 · 13:00–14:30 · J-01-128<br/>
LUMC Research Software Training · built on CodeRefinery’s lesson “How to document your research software” (CC BY 4.0)
</div>

::bottom::

The Coding Café is part of the LUMC-DCC project on research software training, funded by NWO (500.030.2403).

<!--
This deck is built on the CodeRefinery lesson "How to document your research software" (CC BY 4.0).
Running order (80 min): open + hook 0–5 · motivation 5–15 · in-code documentation 15–35 ·
README 35–55 · keep it with the code + next step 55–60 · open floor 60–80.
Welcome people as they walk in. Laptops out, a folder of their own code ready. Code only, never data.
-->

---
layout: default
---

# New here? This is the Coding Café

<div class="grid grid-cols-[4fr_5fr] gap-10 mt-4 items-start">

<div>

<div class="text-lg leading-relaxed">

The monthly meetup for everyone at LUMC who writes code for research: a short talk, then time to discuss questions and solve problems together.

</div>

<p class="mt-4" style="color: var(--cc-muted)">By and for the LUMC research community. Suggest a topic, or lead a session yourself.</p>

<div class="flex items-center gap-5 mt-6">
<img src="/img/cafe/newsletter-qr.svg" alt="QR code: sign up for the newsletter" style="width: 9.5rem; height: 9.5rem" />
<div>
<h3 style="font-family: 'DM Serif Display', Georgia, serif; font-weight: 400; font-size: 1.4rem; color: var(--cc-blue); margin: 0 0 0.3rem">Join the newsletter</h3>
<p class="text-sm m-0" style="color: var(--cc-muted)">Scan to hear about the next sessions and trainings.</p>
</div>
</div>

</div>

<div>
<img src="/img/cafe/website-cafe.png" alt="The Coding Café page on the LUMC Research Software Training website" style="border-radius: 8px; box-shadow: 0 1px 4px rgba(22,32,46,0.15)" />
<p class="text-sm mt-3" style="color: var(--cc-muted)"><a href="https://lumc-dcc.github.io/research_software_training/cafe">lumc-dcc.github.io/research_software_training</a> · sessions, slides, training calendar</p>
</div>

</div>

<!--
~1 min, for newcomers. Ask: who is here for the first time? Welcome them.
The website has the agenda, slides from earlier sessions, the training catalogue and calendar.
Leave the QR code up for a moment so people can scan it; it opens the newsletter sign-up form.
-->

---
layout: statement
color: sky
---

# Quick poll: who's here?

<div class="flex items-center gap-14 mt-2">
<div>
<div style="font-size: 2rem; line-height: 1.2; color: var(--cc-muted)">menti.com</div>
<div style="font-size: 3.6rem; line-height: 1.1; font-weight: 600; color: var(--cc-ink); letter-spacing: 0.02em">7718 8187</div>
<p class="mt-4">Anonymous, five quick questions.</p>
</div>
<img src="/img/menti-qr.png" alt="QR code for the Mentimeter poll, code 7718 8187" style="width: 14rem; height: 14rem; border-radius: 8px" />
</div>

<!--
~3 min. Poll 1: first Coding Café? how did you hear about it? which language? how often do you document? word cloud.
Questions: handout/mentimeter-questions.md (outside the repo). Mentimeter code 7718 8187.
-->

---
layout: default
---

# Today your code gets documented

<div class="cc-points" style="--n:3">

<div class="cc-point">
<span class="n">①</span>
<h3>In the code</h3>
<p>Names, comments and docstrings.</p>
</div>

<div class="cc-point">
<span class="n">②</span>
<h3>Next to the code</h3>
<p>A README: what it does, how to install and run it, what goes in and comes out.</p>
</div>

<div class="cc-point">
<span class="n">③</span>
<h3>With an AI assistant</h3>
<p>It drafts. We check every line.</p>
</div>

</div>

<!--
~1 min. Code only today, never data.
TODO: today introduces docstrings, so align the January session ("The code you inherited").
-->

---
layout: agenda
---

# Today

::right::

1. Why document? <em>5–15</em>
2. In the code: names, comments, docstrings <em>15–35</em>
3. The README <em>35–55</em>
4. Keep it with the code <em>55–60</em>
5. Going further with AI <em>optional</em>
6. Your own code <em>60–80</em>

<!--
~30 s. The running order. Sections 2 and 3 each end with an AI assistant drafting, and the room checking.
-->

---
layout: default
---

# `analysis_final_v3`

<div class="mt-6 text-2xl leading-relaxed max-w-3xl">

It works on one laptop. Nobody else can understand it or run it, including you, a year from now.

</div>

<div v-click class="mt-8 text-lg max-w-3xl" style="color: var(--cc-muted)">

Yet journals, funders and the NWO increasingly expect code to be shared alongside the paper, and shared code is only useful if people can run it.

</div>

<!--
Hook, 5 min. Open demo/analysis_final_v3 in the editor: two scripts, no README, no data.
Ask: who has a folder like this? Who could hand it to a colleague today?
TODO: one real-world example (journal code policy / NWO open science requirement) with source.
-->

---
layout: section
color: blue
number: "01"
---

# Why document?

What documentation is for, and what kinds exist.

---
layout: default
---

# Why document your code?

<div class="mt-2 text-lg max-w-3xl">

Is documentation important to you? What makes documentation useful? Shout it out first.

</div>

<div v-click class="cc-points" style="--n:2">

<div class="cc-point"><span class="n">①</span><p class="lead">You will use your code again, and forget the details.</p></div>
<div class="cc-point"><span class="n">②</span><p class="lead">Others can hardly use your code without it.</p></div>
<div class="cc-point"><span class="n">③</span><p class="lead">Others may want to contribute.</p></div>
<div class="cc-point"><span class="n">④</span><p class="lead">It answers the FAQs so you don't have to.</p></div>

</div>

<Credit src="coderefinery" />

<!--
~4 min. CodeRefinery's "Motivation-1" discussion: brainstorm first, then click to show their list.
Their instructor guide adds: it helps collaboration and improves the design of your code.
-->

---
layout: default
---

# Four kinds of documentation

<div class="cc-points" style="--n:4">

<div class="cc-point"><span class="n">①</span><h3>Tutorials</h3><p>Learning-oriented: get a newcomer started.</p></div>
<div class="cc-point"><span class="n">②</span><h3>How-to guides</h3><p>Goal-oriented: solve one specific problem.</p></div>
<div class="cc-point"><span class="n">③</span><h3>Explanation</h3><p>Understanding-oriented: explain a concept.</p></div>
<div class="cc-point"><span class="n">④</span><h3>Reference</h3><p>Information-oriented: describe the machinery.</p></div>

</div>

<div v-click class="cc-foot text-base" style="font-size: 1rem; color: var(--cc-ink)">

No one size fits all. For a research script, a README plus good in-code documentation is usually enough. That is today.

</div>

<Credit src="coderefinery" />

<!--
~2 min. Diátaxis framework (diataxis.fr), as used in the CodeRefinery lesson. Don't dwell: name them, then narrow down.
-->

---
layout: default
---

# Three layers, three readers

<div class="cc-points" style="--n:3">

<div class="cc-point">
<span class="n">①</span>
<h3>Comments</h3>
<p class="lead">Why a line is the way it is.</p>
<p class="mt-2">For the person changing it</p>
</div>

<div class="cc-point">
<span class="n">②</span>
<h3>Docstrings</h3>
<p class="lead">What each function does: what goes in, what comes out.</p>
<p class="mt-2">For the person calling it</p>
</div>

<div class="cc-point">
<span class="n">③</span>
<h3>README</h3>
<p class="lead">How to use the project.</p>
<p class="mt-2">For the person running it</p>
</div>

</div>

<!--
~2 min. Our framing. We go inside-out, like the CodeRefinery lesson: in-code first, then the README.
-->

---
layout: section
color: green
number: "02"
---

# In the code

Names, comments and docstrings.

---
layout: default
class: green
---

# Which comment is more useful?

<div class="cc-cols mt-6">

<div>
<div class="cc-label">Comment A</div>

```python
# now we check if temperature is below -50
if temperature < -50:
    print("ERROR: temperature is too low")
```

</div>

<div>
<div class="cc-label"><span v-mark.circle.red="1">Comment B</span></div>

```python
# we regard temperatures below -50 degrees
# as measurement errors
if temperature < -50:
    print("ERROR: temperature is too low")
```

</div>

</div>

<div v-click="1" class="mt-8">

**B.** A describes what happens. B describes why the code is there: its purpose.

</div>

<Credit src="coderefinery" />

<!--
~3 min. CodeRefinery exercise In-code-1. Vote first, then click: the circle and the answer appear together.
A can help someone who has never seen Python, but feels redundant to anyone who has.
-->

---
layout: statement
color: mint
---

# Comments say *why*. The code already says *what*.

CodeRefinery’s key point for in-code documentation

<!--
~15 s. Let it land, then go to our own demo code.
-->

---
layout: default
class: green
---

# The same idea in `helpers.py`

<div class="mt-6 max-w-3xl">

```python {3}
def summarise(values):
    """Return n, mean and standard deviation of a list of numbers."""
    # stdev needs at least two values; report None rather than crash
    sd = statistics.stdev(values) if len(values) > 1 else None
    return {"n": len(values), "mean": statistics.mean(values), "sd": sd}
```

</div>

<div class="mt-6 text-lg">

The comment records a decision. Without it, someone might "fix" the <code>None</code>.

</div>

<!--
~2 min. Open demo/analysis_final_v3/helpers.py. Ask: where in your own code did you make a choice like this?
-->

---
layout: default
class: green
---

# Sometimes version control is better than a comment

<div class="cc-cols mt-6">

<div>
<div class="cc-label">Keeping zombie code "just in case"</div>

```python
# do not run this code!
# if temperature > 0:
#     print("It is warm")
```

<p class="mt-3" style="color: var(--cc-muted)">Remove it. Git keeps the old version.</p>

</div>

<div>
<div class="cc-label">Emulating version control</div>

```python
# John Doe: threshold changed from 0 to 15
# on August 5, 2013
if temperature > 15:
    print("It is warm")
```

<p class="mt-3" style="color: var(--cc-muted)"><code>git log</code> already tells you who changed what, and when.</p>

</div>

</div>

<Credit src="coderefinery" />

<!--
~2 min. If the room doesn't use Git yet, one sentence and move on: no Git experience needed today.
-->

---
layout: default
class: green
---

# From a comment to a docstring

<div class="grid grid-cols-[3fr_2fr] gap-10 mt-2">

<div class="cc-code-sm">

````md magic-move
```python
# This function converts a temperature
# in Fahrenheit to Celsius.
def fahrenheit_to_celsius(temp_f: float) -> float:
    temp_c = (temp_f - 32.0) * (5.0/9.0)
    return temp_c
```

```python {*|3|5-8|10-13|*}
def fahrenheit_to_celsius(temp_f: float) -> float:
    """
    Converts a temperature in Fahrenheit to Celsius.

    Parameters
    ----------
    temp_f : float
        The temperature in Fahrenheit.

    Returns
    -------
    float
        The temperature in Celsius.
    """
    temp_c = (temp_f - 32.0) * (5.0/9.0)
    return temp_c
```
````

</div>

<div class="text-base pt-2">

A docstring says
- **what** the function does
- **what goes in**, with types
- **what comes out**

<div v-click class="mt-6 text-sm" style="color: var(--cc-muted)">

<code>help(fahrenheit_to_celsius)</code> shows it, and tools build documentation pages from it.

</div>

</div>

</div>

<Credit src="coderefinery" />

<!--
~3 min. Click 1: the comment turns into a docstring (NumPy style). Next clicks highlight the summary line,
the parameters and the return value. Then the help() line.
-->

---
layout: default
class: green
---

# The same in R, with roxygen2

<div class="cc-cols mt-6">

<div>
<div class="cc-label">Regular comment</div>

```r
# Convert Fahrenheit to Celsius
fahrenheit_to_celsius <- function(temp_f)
{
  temp_c <- (temp_f - 32.0) * (5.0/9.0)
  temp_c
}
```

</div>

<div>
<div class="cc-label">roxygen2</div>

```r {1-6}
#' Convert Fahrenheit to Celsius
#'
#' @param temp_f A numeric vector of
#'   temperatures in Fahrenheit.
#' @return A numeric vector of
#'   temperatures in Celsius.
fahrenheit_to_celsius <- function(temp_f)
{
  temp_c <- (temp_f - 32.0) * (5.0/9.0)
  temp_c
}
```

</div>

</div>

<Credit src="coderefinery" />

<!--
~1 min, for the R users. The CodeRefinery lesson has the same function in Julia, Fortran, C++ and Rust too.
The roxygen @param and @return lines are wrapped onto two lines to fit the slide.
-->

---
layout: default
class: green
---

# What a good docstring describes

<div class="grid grid-cols-2 gap-10 mt-6 items-start">

<div class="text-lg">

- what the function does
- what goes in, with types
- what comes out, with the return type

</div>

<div v-click class="cc-panel">
<h3>Naming is documentation</h3>
<p>Good names for functions and variables already document a lot. A simple function with clear names may not need a docstring.</p>
</div>

</div>

<Credit src="coderefinery" />

<!--
~2 min. It is common to write docstrings for functions, classes and modules.
-->

---
layout: default
class: green
---

# The AI drafts docstrings, we check them

<div class="grid grid-cols-2 gap-10 mt-6 items-start">

<div>
<div class="cc-label">Check every line against the code</div>

- do the types match what the code does?
- are edge cases real (empty cells, one value)?
- did it describe errors the code never raises?

</div>

<div class="cc-panel">
<h3>Live</h3>
<p>The assistant adds docstrings to <code>helpers.py</code>. We read each one next to the function it describes.</p>
</div>

</div>

<!--
~5 min. Our own part: none of the usual lessons cover AI-drafted documentation.
Prompt: demo/RUNSHEET.md, "Prompt: docstrings".
-->

---
layout: default
class: green
---

# Checked live: TODO

<div class="mt-6 text-lg" style="color: var(--cc-muted)">

TODO: fill in during or after the dry run — the list of errors the assistant actually made in the docstrings.

</div>

<!--
What the AI got wrong in the docstrings.
Keep this slide honest: only errors seen in the dry run. If it got nothing wrong, say so and show why checking still matters.
-->

---
layout: statement
color: sky
---

# Quick poll: README and AI

<div class="flex items-center gap-14 mt-2">
<div>
<div style="font-size: 2rem; line-height: 1.2; color: var(--cc-muted)">menti.com</div>
<div style="font-size: 3.6rem; line-height: 1.1; font-weight: 600; color: var(--cc-ink); letter-spacing: 0.02em">7718 8187</div>
<p class="mt-4">Two questions.</p>
</div>
<img src="/img/menti-qr.png" alt="QR code for the Mentimeter poll, code 7718 8187" style="width: 14rem; height: 14rem; border-radius: 8px" />
</div>

<!--
~2 min. Poll 2: how many of your projects have a README? have you used AI to write documentation?
Questions: handout/mentimeter-questions.md (outside the repo). Mentimeter code 7718 8187.
-->

---
layout: section
color: teal
number: "03"
---

# The README

What goes in, and an AI draft we test.

---
layout: figure
class: teal
image: img/lego/42145-p001.jpg
source: "LEGO® Technic 42145 building instructions, page 1 · © The LEGO Group · shown for teaching"
---

# Start with the box

What it is, and an exact identifier: set 42145. Your README: what the code does, and which version.

<!--
~1 min. Who has built LEGO from a manual and got stuck? Almost nobody, and there is hardly a word in it.
The cover shows the finished model and the set number: you know what you'll get and exactly which one it is.
-->

---
layout: figure
class: teal
image: img/lego/42145-p011.jpg
source: "LEGO® Technic 42145 building instructions, page 11 · © The LEGO Group · shown for teaching"
---

# Before you start: how to check

The manual first shows how to read it, like matching a part's length 1:1. Your README: conventions, and how to check your setup works.

<!--
~30 s. In a README: a test command or a small example run, and what "it worked" looks like.
-->

---
layout: figure
class: teal
image: img/lego/42145-p012.jpg
source: "LEGO® Technic 42145 building instructions, page 12 · © The LEGO Group · shown for teaching"
---

# The build in stages

Numbered bags, each ending in something you can check. Your README: the stages of your pipeline, and what each one produces.

<!--
~30 s. Bag 1 → a finished section you can look at before opening bag 2.
-->

---
layout: figure
class: teal
image: img/lego/42145-p397.jpg
source: "LEGO® Technic 42145 building instructions, page 397 · © The LEGO Group · shown for teaching"
---

# Everything you need, counted

Every part, with its count and element number. Your README: requirements, with exact versions.

<!--
~30 s. "pandas" is not enough, just like "a grey beam" isn't: say which one (pandas 2.2, R 4.4).
-->

---
layout: figure
class: teal
image: img/lego/42145-p027.jpg
source: "LEGO® Technic 42145 building instructions, page 27 · © The LEGO Group · shown for teaching"
---

# One step at a time

Only what changes, with the parts for this step and a 1:1 check. Your README: install and run, one exact command at a time.

<!--
~1 min. Step 16: the small box is a sub-assembly built first, the parts for the step are shown on top,
and the 1:1 line lets you check a length. Nothing is left to guess.
-->

---
layout: default
class: teal
---

# A README can work the same way

<div class="mt-6">

| In the LEGO manual | In your README |
|---|---|
| The box: the model and the set number | <span v-click>What the code does, and which version</span> |
| How to read and check the steps | <span v-click>Conventions, and how to check your setup works</span> |
| Numbered bags, each ending in a sub-assembly | <span v-click>The stages, and what each one produces</span> |
| The parts list, with element numbers | <span v-click>Requirements, with exact versions</span> |
| One step at a time | <span v-click>Install and run, with exact commands</span> |

</div>

<!--
~2 min. Let the room fill in the right column before each click.
-->

---
layout: default
class: teal
---

# The README is the first thing people see

<div class="mt-6 text-2xl leading-relaxed max-w-3xl">

For many smaller or mid-size projects, a README is enough documentation. A basic one is not hard to write, and easy to grow.

</div>

<div v-click class="mt-8 text-lg max-w-3xl" style="color: var(--cc-muted)">

Think about the user, who can be a future you: what do they need to know to use the code?

</div>

<Credit src="coderefinery" />

<!--
~2 min. Good guide: makeareadme.com.
-->

---
layout: default
class: teal
---

# What goes in depends on who uses it

<div class="cc-points" style="--n:2">

<div class="cc-point">
<span class="n">①</span>
<h3>You and a colleague</h3>
<p class="lead">purpose · authors · licence · how to cite · a copy-paste example to get started · dependencies and versions · installation</p>
</div>

<div class="cc-point">
<span class="n">②</span>
<h3>As more people use it, add</h3>
<p class="lead">tutorials · reference documentation · where to ask questions · FAQ · contribution guide</p>
</div>

</div>

<div class="cc-foot">

For a research script, add what you see on the left plus the **input format**: columns and types, not the data.

</div>

<Credit src="coderefinery" />

<!--
~3 min. CodeRefinery's checklist; the two-column split and the input-format line are ours.
-->

---
layout: default
class: teal
---

# The AI drafts a README, we run every command

<div class="grid grid-cols-2 gap-10 mt-6 items-start">

<div>
<div class="cc-label">Check it like a newcomer</div>

- does every command run as written?
- are the versions real, or guessed?
- does it assume files that aren't there?

</div>

<div class="cc-panel">
<h3>Live</h3>
<p>The assistant writes a first README for <code>analysis_final_v3</code> from the code. Then we try it.</p>
</div>

</div>

<!--
~7 min. Prompt: demo/RUNSHEET.md, "Prompt: README".
There is no CSV in the repo, on purpose. When a command needs input, use that moment: the README has to describe
the input format because the reader doesn't have your file. Don't create a data file.
-->

---
layout: default
class: teal
---

# Checked live: TODO

<div class="mt-6 text-lg" style="color: var(--cc-muted)">

TODO: fill in during or after the dry run — the list of errors the assistant actually made.

</div>

<!--
What the AI got wrong in the README.
Keep this slide honest: only errors seen in the dry run. If it got nothing wrong, say so and show why checking still matters.
-->

---
layout: default
class: teal
---

# Where would you put it?

<div class="mt-6">

| Information | Layer |
|---|---|
| How to run the script from the command line | <span v-click>README</span> |
| What `summarise()` returns | <span v-click>docstring</span> |
| Why `sd` can be `None` | <span v-click>comment</span> |
| Which columns the input CSV must have | <span v-click>README, and the docstring that reads it</span> |

</div>

<!--
~3 min. Let the room answer each row before clicking.
Then open analysis.py: its "# usage: python analysis.py <file.csv> <column>" comment is README content hiding in a comment.
-->

---
layout: default
class: plum
---

# Documentation lives next to the code

<div class="cc-points" style="--n:3">

<div class="cc-point"><span class="n">①</span><h3>In-code</h3><p>For programmers, versioned with the code.</p></div>
<div class="cc-point"><span class="n">②</span><h3>README</h3><p>Markdown, versioned with the code. Often good enough.</p></div>
<div class="cc-point"><span class="n">③</span><h3>A docs site</h3><p>Sphinx or MkDocs, when a README is no longer enough.</p></div>

</div>

<div class="cc-foot" style="font-size: 1rem; color: var(--cc-ink)">

If the documentation sits in the same folder as the code, it changes with the code.

</div>

<Credit src="coderefinery" />

<!--
Keep it with the code, 5 min in total with the next slide.
~2 min. The CodeRefinery instructor guide calls "track documentation with the source code" the most important
take-home message, and connects it to reproducibility.
-->

---
layout: default
class: plum
---

# Documented code is ready to share

<div class="cc-points" style="--n:3">

<div class="cc-point"><span class="n">①</span><h3>LICENSE</h3><p>No licence means nobody may reuse the code, even if it is public.</p></div>
<div class="cc-point"><span class="n">②</span><h3>CITATION.cff</h3><p>Tells people how to credit you.</p></div>
<div class="cc-point"><span class="n">③</span><h3>DOI</h3><p>GitHub release, archived by Zenodo.</p></div>

</div>

<div class="cc-foot">
Every step is on the checklist handout.
</div>

<!--
~2 min, no demo. Point to the handout and move on.
TODO: LUMC rule on licences / publishing code (from Anna). Don't tell the room to publish until this is clear.
-->

---
layout: default
---

# There is no one right way: it is a balance

<div class="cc-points" style="--n:2">

<div class="cc-point"><span class="n">①</span><p class="lead">For smaller projects, a README can be absolutely enough.</p></div>
<div class="cc-point"><span class="n">②</span><p class="lead">Comments say why. Docstrings say what goes in and out.</p></div>
<div class="cc-point"><span class="n">③</span><p class="lead">Make documentation part of reviewing code.</p></div>
<div class="cc-point"><span class="n">④</span><p class="lead">An AI can draft it. You are responsible for checking it.</p></div>

</div>

<Credit src="coderefinery" />

<!--
Summary. The last point is ours; the rest follows the CodeRefinery summary and key points.
-->

---
layout: default
---

# To keep going

<div class="mt-3">

| Resource | For |
|---|---|
| **CodeRefinery** · [coderefinery.github.io/documentation](https://coderefinery.github.io/documentation/) | the lesson this session is built on |
| **eScience Center** · [Good practices lesson](https://carpentries-incubator.github.io/good-practices-lesson/) | the same topics, with MkDocs |
| **Better Research Software** · [Carpentries Incubator](https://carpentries-incubator.github.io/better-research-software/) | readability and documentation |
| [PEP 257](https://peps.python.org/pep-0257/) · [numpydoc](https://numpydoc.readthedocs.io/en/latest/format.html) · [roxygen2](https://roxygen2.r-lib.org/) | docstring conventions |
| [diataxis.fr](https://diataxis.fr/) · [makeareadme.com](https://www.makeareadme.com/) | kinds of documentation, README guide |
| TODO: LUMC guidance on publishing code | the rules here |

</div>

<!--
Sources and further reading.
CodeRefinery: CC BY 4.0, cite doi.org/10.5281/zenodo.8280234. This deck adapts and rearranges their lesson; CodeRefinery does not endorse it.
The eScience Center lesson is itself based on CodeRefinery's materials.
Visual style inspired by "Casual yet professional" by Noah Levin (Figma Community, CC BY 4.0).
-->

---
layout: cover
---

# Your code can be understood and run

README.md · docstrings · “why” comments

<div class="meta">
<strong>Next:</strong> show and tell, December · TODO date<br/>
The Coding Café is part of the LUMC-DCC project on research software training, funded by NWO (500.030.2403).
</div>

<!--
End of the talk. Next: the optional AI section if there's time, then the open floor on their own code. Poll 3 closes the session.
-->

---
layout: section
color: blue
number: "05"
---

# Going further with AI

Optional: for when there's time, or to read later.

---
layout: figure
image: img/rht/rht-docs.png
source: "Resilient Hydro Twin documentation · 145.38.184.85/docs"
---

# A real example: the RHT documentation

Documentation for a flood digital twin, developed with AI assistance: plain Markdown next to the code, built into a site with MyST.

<!--
Your own example. Tell the room what the AI did and what you did: drafting, structure, checking.
Point out it also documents its API endpoints (/api/scenarios/<s>/flooded-buildings, the SPARQL endpoint).
Link: http://145.38.184.85/docs/
-->

---
layout: default
---

# Three levels of checking documentation

<div class="cc-points" style="--n:3">

<div class="cc-point"><span class="n">①</span><h3>The computer compares</h3><p>Docstrings against the signature: <code>pydoclint</code> or Ruff, numpydoc validation; <code>R CMD check</code> in R.</p></div>
<div class="cc-point"><span class="n">②</span><h3>Run the documentation</h3><p>Docstring examples as tests (<code>doctest</code>, R <code>@examples</code>); README code blocks run in CI.</p></div>
<div class="cc-point"><span class="n">③</span><h3>The newcomer test</h3><p>A clean environment, a colleague, or an AI agent following the README literally.</p></div>

</div>

<!--
Level 1 catches the most common AI mistake: an argument that is described but doesn't exist, or the reverse.
Level 2 links to the February session on tests: pytest --doctest-modules, pytest-codeblocks or mktestdocs for README blocks.
-->

---
layout: default
---

# AI as reviewer, not author

<div class="grid grid-cols-2 gap-10 mt-4 items-start">

<div class="cc-panel">
<h3>Prompt</h3>
<p style="font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem">List every claim this docstring makes. For each one, quote the line of code that supports it, or say “not supported”.</p>
</div>

<div>

- Use a **fresh session**, ideally another model: not the one that wrote it.
- Turn each claim into a **small test**. If it fails, the docs or the code is wrong.

</div>

</div>

<!--
Tracing claims to code catches made-up behaviour much better than asking "is this correct?".
-->

---
layout: default
---

# An AI agent as the newcomer

<div class="grid grid-cols-2 gap-10 mt-4 items-start">

<div class="cc-panel">
<h3>Prompt</h3>
<p style="font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem">Follow this README literally in a fresh sandbox. Report every step where you had to guess.</p>
</div>

<div class="text-lg">

An agent doesn't know what you know, so it notices the steps you left out.

</div>

</div>

<!--
Coding agents can run commands in a sandbox or container. Same idea as the swap-and-test exercise, automated.
-->

---
layout: default
---

# Let the AI interview you

<div class="grid grid-cols-2 gap-10 mt-4 items-start">

<div class="cc-panel">
<h3>Prompt</h3>
<p style="font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem">Ask me the questions you need answered to write a README for this project, one at a time.</p>
</div>

<div class="text-lg">

You supply what only you know: the data format, units, the paper, and why you made each choice.

</div>

</div>

<!--
Of all the ways to use AI for documentation, this one gives the most accurate result, and it keeps the researcher thinking.
-->

---
layout: default
---

# Where AI helps, and where it misleads

<div class="cc-points" style="--n:2">

<div class="cc-point">
<h3>Helps</h3>
<p class="lead">Explaining inherited code · getting past the blank page · finding gaps · plain language · examples and tiny test data</p>
</div>

<div class="cc-point">
<h3>Misleads</h3>
<p class="lead">Made-up arguments, flags and versions · guessing <em>why</em> · documenting every line · privacy · skills fading</p>
</div>

</div>

<div class="cc-foot">
An AI can draft documentation. You are responsible for checking it. Follow LUMC's rules for AI tools.
</div>

<!--
The "why" must come from the researcher. Over-documenting brings back the "what" comments we delete in exercise 3.
-->

---
layout: default
---

# And APIs?

<div class="cc-points" style="--n:3">

<div class="cc-point"><span class="n">①</span><h3>Your code is an API</h3><p>Docstrings and type hints are its reference. Sphinx, MkDocs or pkgdown build a site from them.</p></div>
<div class="cc-point"><span class="n">②</span><h3>Calling a web API</h3><p>Document which API and version, how to get a key, limits, and the response format. Never the key itself.</p></div>
<div class="cc-point"><span class="n">③</span><h3>AI through an API</h3><p>Review changed docstrings automatically in CI. Only with providers LUMC allows.</p></div>

</div>

<!--
The RHT docs are an example of ①: they list the API endpoints the platform offers.
For ②: keep keys in environment variables or a config file outside Git; save one example response so others can test without credentials.
-->

---
layout: section
color: plum
number: "06"
---

# Your own code

With the checklist handout.

---
layout: default
class: plum
---

# Now your own code

<div class="cc-points" style="--n:2">

<div class="cc-point">
<span class="n">①</span>
<h3>Draft or improve your README</h3>
<p class="lead">Use the checklist. Let the AI draft it if you like, then check every line.</p>
</div>

<div class="cc-point">
<span class="n">②</span>
<h3>Or: learn from a README you use</h3>
<p class="lead">What helped you? What did you look for and not find?</p>
</div>

</div>

<div class="cc-foot">

Then: docstrings for your main functions, and one "why" comment. Code only, no data, no secrets.

</div>

<Credit src="coderefinery" />

<!--
Based on CodeRefinery exercises README-2 and README-3. For README-3: be respectful and constructive.
Walk the room. Ask neighbours to read each other's README: can they tell how to run it?
-->

---
layout: default
class: plum
---

# Exercise: write the README of your project

<div class="grid grid-cols-2 gap-10 mt-4 items-start">

<div>

1. **What it does**, in two or three sentences
2. **Requirements**: language, version, packages
3. **Install and run**: exact commands
4. **Input**: format and columns, never the data
5. **Output**: what comes out, and where
6. **Author, licence, how to cite**

</div>

<div class="cc-panel">
<h3>Start here</h3>
<p>Your answers to exercise 1 are your first draft. Template: handout Appendix A. Write <code>TODO</code> where you don't know yet.</p>
</div>

</div>

<!--
Handout exercise 8. Leave this up during the open floor if most people work on their README.
-->

---
layout: default
class: plum
---

# Exercise: docstrings for your main functions

<div class="grid grid-cols-2 gap-10 mt-4 items-start">

<div>

For the function others would call first:

- **What** does it do? One line.
- **What goes in?** Types, units, allowed values.
- **What comes out?** Value and type.
- **What can go wrong?** Errors, empty input.

</div>

<div class="cc-panel">
<h3>Templates</h3>
<p>Handout Appendix B: NumPy and Google style for Python, roxygen2 for R. Pick one style per project.</p>
</div>

</div>

<!--
Handout exercise 5. Most people forget the return value and the units of arguments.
-->

---
layout: default
class: plum
---

# Exercise: clean up your comments

<div class="cc-points" style="--n:2">

<div class="cc-point"><span class="n">①</span><h3>Repeats the code?</h3><p class="lead">Delete it, or rename the code so it explains itself.</p></div>
<div class="cc-point"><span class="n">②</span><h3>A hidden decision?</h3><p class="lead">Add a short comment that says why.</p></div>
<div class="cc-point"><span class="n">③</span><h3>Code kept “just in case”?</h3><p class="lead">Delete it. Git keeps the old version.</p></div>
<div class="cc-point"><span class="n">④</span><h3>An unclear name?</h3><p class="lead">Rename one: <code>read_speed</code>, not <code>s</code>.</p></div>

</div>

<!--
Handout exercises 3 and 4.
-->

---
layout: default
class: plum
---

# Exercise: let an AI draft, then check

<div class="grid grid-cols-2 gap-10 mt-4 items-start">

<div class="cc-panel">
<h3>Prompt</h3>
<p style="font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem">Add NumPy-style docstrings to every function in &lt;file&gt;. Only describe behaviour you can see in the code; don't change the code.</p>
</div>

<div>
<div class="cc-label">Then check every line</div>

- types and units match the code
- edge cases are real
- no errors the code never raises
- no arguments that don't exist

</div>

</div>

<div class="cc-foot">
Code only: no data, keys or confidential code in AI tools. Follow LUMC's rules for AI tools.
</div>

<!--
Handout exercises 6 and 9. The README prompt is in the handout too.
-->

---
layout: default
class: plum
---

# Exercise: swap and test

<div class="cc-points" style="--n:3">

<div class="cc-point"><span class="n">①</span><h3>Swap</h3><p class="lead">Give your README to your neighbour.</p></div>
<div class="cc-point"><span class="n">②</span><h3>Run</h3><p class="lead">They try to run your code from the README alone. No questions allowed.</p></div>
<div class="cc-point"><span class="n">③</span><h3>Fix</h3><p class="lead">You take notes on where they got stuck, then fix the README.</p></div>

</div>

<div class="cc-foot">
No partner? Review the README of a tool you use: what helped, what was missing?
</div>

<!--
Handout exercise 10, last 10 minutes of the open floor. After CodeRefinery exercises README-2 and README-3.
-->

---
layout: statement
color: sky
---

# Quick poll: how did it go?

<div class="flex items-center gap-14 mt-2">
<div>
<div style="font-size: 2rem; line-height: 1.2; color: var(--cc-muted)">menti.com</div>
<div style="font-size: 3.6rem; line-height: 1.1; font-weight: 600; color: var(--cc-ink); letter-spacing: 0.02em">7718 8187</div>
<p class="mt-4">Four questions, then we're done.</p>
</div>
<img src="/img/menti-qr.png" alt="QR code for the Mentimeter poll, code 7718 8187" style="width: 14rem; height: 14rem; border-radius: 8px" />
</div>

<!--
~3 min. Poll 3: confidence now (1–5), what you did today, Teams community, topics for next time. Export results for the NWO report.
Questions: handout/mentimeter-questions.md (outside the repo). Mentimeter code 7718 8187.
-->
