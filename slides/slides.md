---
theme: seriph
title: Coding Café — Document your code so others can use it (CodeRefinery version)
info: |
  ## Coding Café — November 2026, CodeRefinery-based version
  Documenting research code so a colleague (or you, a year from now) can understand and run it.
  Built on the CodeRefinery lesson "How to document your research software" (CC BY 4.0),
  with the Coding Café's own AI-drafting demos.
layout: center
class: text-center
transition: slide-left
duration: 90min
mdc: true
fonts:
  sans: 'Inter'
  serif: 'EB Garamond'
  mono: 'JetBrains Mono'
---

<div class="absolute inset-0 -z-10" style="background:#FFFDF9"></div>

<div class="h-full flex flex-col justify-center items-center" style="color:#1a1a1a">

<div class="text-xs tracking-[0.3em] opacity-60 mb-3">CODING CAFÉ · 17 NOVEMBER 2026 · J-01-128</div>

<h1 class="!text-6xl font-serif font-bold mb-4" style="color:#003C7D">Document your code so others can use it</h1>

<div class="text-2xl font-serif italic opacity-80">
README, docstrings and comments: what goes where
</div>

<div class="mt-10 text-xs opacity-60">
Built on the CodeRefinery lesson “How to document your research software” · CC BY 4.0
</div>

</div>

<!--
This deck is built on the CodeRefinery lesson "How to document your research software" (CC BY 4.0).
Running order (80 min): open + hook 0–5 · motivation 5–15 · in-code documentation 15–35 ·
README 35–55 · keep it with the code + next step 55–60 · open floor 60–80.
Welcome people as they walk in. Laptops out, a folder of their own code ready. Code only, never data.
-->

---
layout: default
---

<div class="h-full flex flex-col justify-center">

<div class="text-xs tracking-widest text-indigo-500 mb-2">OPEN RESEARCH SOFTWARE TRAINING · STEP 1 OF 7</div>

# Today your code gets documented

<div class="grid grid-cols-3 gap-8 mt-10">

<div>
<div class="font-semibold text-lg mb-1">In the code</div>
<div class="text-sm opacity-70 leading-relaxed">Names, comments and docstrings.</div>
</div>

<div>
<div class="font-semibold text-lg mb-1">Next to the code</div>
<div class="text-sm opacity-70 leading-relaxed">A README: what it does, how to install and run it, what goes in and comes out.</div>
</div>

<div>
<div class="font-semibold text-lg mb-1">With an AI assistant</div>
<div class="text-sm opacity-70 leading-relaxed">It drafts. We check every line.</div>
</div>

</div>

<div class="mt-14 text-sm opacity-70 border-l-4 border-amber-400 pl-4 py-1">
The Coding Café is part of the LUMC-DCC project on research software training, funded by NWO (500.030.2403).
</div>

</div>

<!--
~1 min. Code only today, never data.
TODO: today introduces docstrings, so align the January session ("The code you inherited").
-->

---
layout: default
---

<div class="text-xs tracking-widest text-fuchsia-500 mb-2">HOOK · 5 MIN</div>

# `analysis_final_v3`

<div class="mt-6 text-xl leading-relaxed max-w-3xl">

It works on one laptop. Nobody else can understand it or run it, including you, a year from now.

</div>

<div v-click class="mt-8 text-lg opacity-80 max-w-3xl">

Yet journals, funders and the NWO increasingly expect code to be shared alongside the paper, and shared code is only useful if people can run it.

</div>

<!--
Open demo/analysis_final_v3 in the editor: two scripts, no README, no data.
Ask: who has a folder like this? Who could hand it to a colleague today?
TODO: one real-world example (journal code policy / NWO open science requirement) with source.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-indigo-500 mb-2">1 · MOTIVATION · 10 MIN</div>

# Why document your code?

<div class="mt-6 text-lg max-w-3xl">

Is documentation important to you? What makes documentation useful? Shout it out first.

</div>

<div v-click class="grid grid-cols-2 gap-4 mt-6 text-base">

<div class="rounded-lg border p-4">You will use your code again, and forget the details.</div>
<div class="rounded-lg border p-4">Others can hardly use your code without it.</div>
<div class="rounded-lg border p-4">Others may want to contribute.</div>
<div class="rounded-lg border p-4">It answers the FAQs so you don't have to.</div>

</div>

<Credit src="coderefinery" />

<!--
~4 min. CodeRefinery's "Motivation-1" discussion: brainstorm first, then click to show their list.
Their instructor guide adds: it helps collaboration and improves the design of your code.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-indigo-500 mb-2">1 · MOTIVATION</div>

# Four kinds of documentation

<div class="grid grid-cols-4 gap-4 mt-8 text-sm">

<div class="rounded-lg border border-indigo-200 bg-indigo-50/40 p-4"><div class="font-semibold mb-1">Tutorials</div><span class="opacity-70">learning-oriented: get a newcomer started</span></div>
<div class="rounded-lg border border-emerald-200 bg-emerald-50/40 p-4"><div class="font-semibold mb-1">How-to guides</div><span class="opacity-70">goal-oriented: solve one specific problem</span></div>
<div class="rounded-lg border border-amber-200 bg-amber-50/40 p-4"><div class="font-semibold mb-1">Explanation</div><span class="opacity-70">understanding-oriented: explain a concept</span></div>
<div class="rounded-lg border border-fuchsia-200 bg-fuchsia-50/40 p-4"><div class="font-semibold mb-1">Reference</div><span class="opacity-70">information-oriented: describe the machinery</span></div>

</div>

<div v-click class="mt-8 text-base opacity-80">

No one size fits all. For a research script, a README plus good in-code documentation is usually enough. That is today.

</div>

<Credit src="coderefinery" />

<!--
~2 min. Diátaxis framework (diataxis.fr), as used in the CodeRefinery lesson. Don't dwell: name them, then narrow down.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-emerald-600 mb-2">1 · MOTIVATION</div>

# Three layers, three readers

<div class="grid grid-cols-3 gap-6 mt-8">

<div class="rounded-lg border border-emerald-200 bg-emerald-50/40 p-5">
<div class="font-semibold text-lg mb-1">Comments</div>
<div class="text-sm opacity-70">Why a line is the way it is.</div>
<div class="text-xs mt-3 opacity-60">For the person changing it</div>
</div>

<div class="rounded-lg border border-emerald-200 bg-emerald-50/40 p-5">
<div class="font-semibold text-lg mb-1">Docstrings</div>
<div class="text-sm opacity-70">What each function does: what goes in, what comes out.</div>
<div class="text-xs mt-3 opacity-60">For the person calling it</div>
</div>

<div class="rounded-lg border border-indigo-200 bg-indigo-50/40 p-5">
<div class="font-semibold text-lg mb-1">README</div>
<div class="text-sm opacity-70">How to use the project.</div>
<div class="text-xs mt-3 opacity-60">For the person running it</div>
</div>

</div>

<!--
~2 min. Our framing. We go inside-out, like the CodeRefinery lesson: in-code first, then the README.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-amber-600 mb-2">2 · IN-CODE DOCUMENTATION · 20 MIN</div>

# Which comment is more useful?

<div class="grid grid-cols-2 gap-6 mt-6 text-sm">

<div>

**Comment A**

```python
# now we check if temperature is below -50
if temperature < -50:
    print("ERROR: temperature is too low")
```

</div>

<div>

**Comment B**

```python
# we regard temperatures below -50 degrees
# as measurement errors
if temperature < -50:
    print("ERROR: temperature is too low")
```

</div>

</div>

<div v-click class="mt-8 text-base opacity-80">

**B.** A describes what happens. B describes why the code is there: its purpose.

</div>

<Credit src="coderefinery" />

<!--
~3 min. CodeRefinery exercise In-code-1. Vote, then reveal.
A can help someone who has never seen Python, but feels redundant to anyone who has.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-amber-600 mb-2">2 · IN-CODE · IN OUR DEMO</div>

# The same idea in `helpers.py`

<div class="mt-6 max-w-3xl text-sm">

```python
def summarise(values):
    """Return n, mean and standard deviation of a list of numbers."""
    # stdev needs at least two values; report None rather than crash
    sd = statistics.stdev(values) if len(values) > 1 else None
    return {"n": len(values), "mean": statistics.mean(values), "sd": sd}
```

</div>

<div class="mt-6 text-base opacity-80">

The comment records a decision. Without it, someone might "fix" the <code>None</code>.

</div>

<!--
~2 min. Open demo/analysis_final_v3/helpers.py. Ask: where in your own code did you make a choice like this?
-->

---
layout: default
---

<div class="text-xs tracking-widest text-amber-600 mb-2">2 · IN-CODE DOCUMENTATION</div>

# Sometimes version control is better than a comment

<div class="grid grid-cols-2 gap-6 mt-6 text-sm">

<div>

**Keeping zombie code "just in case"**

```python
# do not run this code!
# if temperature > 0:
#     print("It is warm")
```

<div class="mt-2 opacity-70">Remove it. Git keeps the old version.</div>

</div>

<div>

**Emulating version control**

```python
# John Doe: threshold changed from 0 to 15
# on August 5, 2013
if temperature > 15:
    print("It is warm")
```

<div class="mt-2 opacity-70"><code>git log</code> already tells you who changed what, and when.</div>

</div>

</div>

<Credit src="coderefinery" />

<!--
~2 min. If the room doesn't use Git yet, one sentence and move on: no Git experience needed today.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-emerald-600 mb-2">2 · IN-CODE · DOCSTRINGS</div>

# A comment, or a docstring?

<div class="grid grid-cols-2 gap-6 mt-4 text-sm">

<div>

**Regular comment**

```python
# This function converts a temperature
# in Fahrenheit to Celsius.
def fahrenheit_to_celsius(temp_f: float) -> float:
    temp_c = (temp_f - 32.0) * (5.0/9.0)
    return temp_c
```

</div>

<div>

**Docstring** (NumPy style)

```python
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

</div>

</div>

<Credit src="coderefinery" />

<!--
~3 min. Docstrings can do more than comments: help() shows them, and tools build documentation pages from them.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-emerald-600 mb-2">2 · IN-CODE · DOCSTRINGS IN R</div>

# The same in R, with roxygen2

<div class="grid grid-cols-2 gap-6 mt-6 text-sm">

<div>

**Regular comment**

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

**roxygen2**

```r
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
---

<div class="text-xs tracking-widest text-emerald-600 mb-2">2 · IN-CODE · DOCSTRINGS</div>

# What a good docstring describes

<div class="grid grid-cols-2 gap-8 mt-6 text-base">

<div>

- what the function does
- what goes in, with types
- what comes out, with the return type

</div>

<div v-click class="rounded-lg border border-emerald-200 bg-emerald-50/40 p-5">

**Naming is documentation**

Good names for functions and variables already document a lot. A simple function with clear names may not need a docstring.

</div>

</div>

<Credit src="coderefinery" />

<!--
~2 min. It is common to write docstrings for functions, classes and modules.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-emerald-600 mb-2">2 · IN-CODE · LIVE</div>

# The AI drafts docstrings, we check them

<div class="grid grid-cols-2 gap-8 mt-6 text-base">

<div>

**Check every line against the code**

- do the types match what the code does?
- are edge cases real (empty cells, one value)?
- did it describe errors the code never raises?

</div>

<div class="rounded-lg border border-emerald-200 bg-emerald-50/40 p-5">

**Live**

The assistant adds docstrings to `helpers.py`. We read each one next to the function it describes.

</div>

</div>

<!--
~5 min. Our own part: none of the usual lessons cover AI-drafted documentation.
Prompt: demo/RUNSHEET.md, "Prompt: docstrings".
-->

---
layout: default
---

<div class="text-xs tracking-widest text-emerald-600 mb-2">2 · DOCSTRINGS · WHAT THE AI GOT WRONG</div>

# Checked live: TODO

<div class="mt-6 text-base opacity-80">

TODO: fill in during or after the dry run — the list of errors the assistant actually made in the docstrings.

</div>

<!--
Keep this slide honest: only errors seen in the dry run. If it got nothing wrong, say so and show why checking still matters.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-indigo-500 mb-2">3 · README · 20 MIN</div>

# The README is the first thing people see

<div class="mt-6 text-lg max-w-3xl">

For many smaller or mid-size projects, a README is enough documentation. A basic one is not hard to write, and easy to grow.

</div>

<div v-click class="mt-8 text-base opacity-80 max-w-3xl">

Think about the user, who can be a future you: what do they need to know to use the code?

</div>

<Credit src="coderefinery" />

<!--
~2 min. Good guide: makeareadme.com.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-indigo-500 mb-2">3 · README · CHECKLIST</div>

# What goes in depends on who uses it

<div class="grid grid-cols-2 gap-8 mt-6 text-sm">

<div class="rounded-lg border border-indigo-200 bg-indigo-50/40 p-5">

**You and a colleague**

purpose · authors · licence · how to cite · a copy-paste example to get started · dependencies and versions · installation

</div>

<div class="rounded-lg border p-5">

**As more people use it, add**

tutorials · reference documentation · where to ask questions · FAQ · contribution guide

</div>

</div>

<div class="mt-6 text-sm opacity-80">

For a research script, add what you see on the left plus the **input format**: columns and types, not the data.

</div>

<Credit src="coderefinery" />

<!--
~3 min. CodeRefinery's checklist; the two-column split and the input-format line are ours.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-indigo-500 mb-2">3 · README · LIVE</div>

# The AI drafts a README, we run every command

<div class="grid grid-cols-2 gap-8 mt-6 text-base">

<div>

**Check it like a newcomer**

- does every command run as written?
- are the versions real, or guessed?
- does it assume files that aren't there?

</div>

<div class="rounded-lg border border-indigo-200 bg-indigo-50/40 p-5">

**Live**

The assistant writes a first README for `analysis_final_v3` from the code. Then we try it.

</div>

</div>

<!--
~7 min. Prompt: demo/RUNSHEET.md, "Prompt: README".
There is no CSV in the repo, on purpose. When a command needs input, use that moment: the README has to describe
the input format because the reader doesn't have your file. Don't create a data file.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-indigo-500 mb-2">3 · README · WHAT THE AI GOT WRONG</div>

# Checked live: TODO

<div class="mt-6 text-base opacity-80">

TODO: fill in during or after the dry run — the list of errors the assistant actually made.

</div>

<!--
Keep this slide honest: only errors seen in the dry run. If it got nothing wrong, say so and show why checking still matters.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-emerald-600 mb-2">3 · WHAT BELONGS WHERE</div>

# Where would you put it?

<div class="mt-6 text-base">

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
---

<div class="text-xs tracking-widest text-fuchsia-500 mb-2">4 · KEEP IT WITH THE CODE · 5 MIN</div>

# Documentation lives next to the code

<div class="grid grid-cols-3 gap-6 mt-6 text-sm">

<div class="rounded-lg border p-4"><div class="font-semibold mb-1">In-code</div><span class="opacity-70">For programmers, versioned with the code.</span></div>
<div class="rounded-lg border p-4"><div class="font-semibold mb-1">README</div><span class="opacity-70">Markdown, versioned with the code. Often good enough.</span></div>
<div class="rounded-lg border p-4"><div class="font-semibold mb-1">A docs site</div><span class="opacity-70">Sphinx or MkDocs, when a README is no longer enough.</span></div>

</div>

<div class="mt-8 text-base opacity-80">

If the documentation sits in the same folder as the code, it changes with the code.

</div>

<Credit src="coderefinery" />

<!--
~2 min. The CodeRefinery instructor guide calls "track documentation with the source code" the most important
take-home message, and connects it to reproducibility.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-fuchsia-500 mb-2">NEXT STEP</div>

# Documented code is ready to share

<div class="grid grid-cols-3 gap-6 mt-8 text-sm">

<div class="rounded-lg border p-4">
<div class="font-semibold mb-1"><code>LICENSE</code></div>
<span class="opacity-70">No licence means nobody may reuse the code, even if it is public.</span>
</div>

<div class="rounded-lg border p-4">
<div class="font-semibold mb-1"><code>CITATION.cff</code></div>
<span class="opacity-70">Tells people how to credit you.</span>
</div>

<div class="rounded-lg border p-4">
<div class="font-semibold mb-1">DOI</div>
<span class="opacity-70">GitHub release, archived by Zenodo.</span>
</div>

</div>

<div class="mt-10 text-sm opacity-70 border-l-4 border-amber-400 pl-4 py-1">
Every step is on the checklist handout.
</div>

<!--
~2 min, no demo. Point to the handout and move on.
TODO: LUMC rule on licences / publishing code (from Anna). Don't tell the room to publish until this is clear.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-emerald-600 mb-2">YOUR TURN · 20 MIN</div>

# Now your own code

<div class="grid grid-cols-2 gap-8 mt-6 text-base">

<div class="rounded-lg border border-indigo-200 bg-indigo-50/40 p-5">

**Draft or improve your README**

Use the checklist. Let the AI draft it if you like, then check every line.

</div>

<div class="rounded-lg border p-5">

**Or: learn from a README you use**

What helped you? What did you look for and not find?

</div>

</div>

<div class="mt-6 text-sm opacity-80">

Then: docstrings for your main functions, and one "why" comment. Code only, no data, no secrets.

</div>

<Credit src="coderefinery" />

<!--
Based on CodeRefinery exercises README-2 and README-3. For README-3: be respectful and constructive.
Walk the room. Ask neighbours to read each other's README: can they tell how to run it?
-->

---
layout: default
---

<div class="text-xs tracking-widest text-indigo-500 mb-2">SUMMARY</div>

# There is no one right way: it is a balance

<div class="grid grid-cols-2 gap-6 mt-6 text-sm">

<div class="rounded-lg border p-4">For smaller projects, a README can be absolutely enough.</div>
<div class="rounded-lg border p-4">Comments say why. Docstrings say what goes in and out.</div>
<div class="rounded-lg border p-4">Make documentation part of reviewing code.</div>
<div class="rounded-lg border p-4">An AI can draft it. You are responsible for checking it.</div>

</div>

<Credit src="coderefinery" />

<!--
The last box is ours; the rest follows the CodeRefinery summary and key points.
-->

---
layout: default
---

<div class="text-xs tracking-widest text-indigo-500 mb-2">SOURCES & FURTHER READING</div>

# To keep going

<div class="mt-3 text-sm">

| Resource | For |
|---|---|
| **CodeRefinery** · coderefinery.github.io/documentation | the lesson this session is built on |
| **eScience Center** · Good practices lesson (Carpentries Incubator) | the same topics, with MkDocs |
| **Better Research Software** · Carpentries Incubator | readability and documentation |
| **PEP 257** · **numpydoc** · **roxygen2** | docstring conventions |
| **diataxis.fr** · **makeareadme.com** | kinds of documentation, README guide |
| TODO: LUMC guidance on publishing code | the rules here |

</div>

<!--
CodeRefinery: CC BY 4.0, cite doi.org/10.5281/zenodo.8280234. This deck adapts and rearranges their lesson; CodeRefinery does not endorse it.
The eScience Center lesson is itself based on CodeRefinery's materials.
-->

---
layout: center
class: text-center
---

<div class="absolute inset-0 -z-10" style="background:#FFFDF9"></div>

<div class="text-xs tracking-[0.3em] opacity-60 mb-4">TODAY'S OPEN STEP</div>

<h1 class="!text-5xl font-serif font-bold mb-8" style="color:#003C7D">Your code can be understood and run</h1>

<div class="flex justify-center gap-4 text-lg font-mono">
<span class="rounded border px-3 py-1">README.md ✓</span>
<span class="rounded border px-3 py-1">docstrings ✓</span>
<span class="rounded border px-3 py-1">"why" comments ✓</span>
</div>

<div class="mt-10 text-base opacity-80">
Next: show and tell, December · TODO date
</div>

<div class="mt-8 text-xs opacity-60">
The Coding Café is part of the LUMC-DCC project on research software training, funded by NWO (500.030.2403).
</div>

<!--
Leave this up while people pack. Ask who wrote a README today; note numbers for the NWO report.
-->
