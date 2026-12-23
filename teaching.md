---
title: "Teaching"
permalink: /teaching/
---

<p class="lead">Teaching spans advanced manufacturing, clean energy and sustainability, and materials characterization, combining hands-on learning with real-world case studies.</p>

{::options toc_levels="2" /}

* TOC
{:toc}

## Current Teaching

### Undergraduate

**MANU 480: Advanced Manufacturing Processes II**, University of British Columbia.

**MECH 222**: guest lectures on equity, diversity and inclusion (2023 to present), University of British Columbia.

### Graduate

Informal teaching through the **Characterization @ UBC** Fall and Summer Schools and Clinics. This includes co-organizing a three-day fall school that trained 80 delegates in materials characterization.

## Past Teaching

### University of British Columbia

| Course | Level | Years |
|---|---|---|
| MANU 458: Manufacturing for Clean Energy | Undergraduate | 2023 to 2025 |
| MANU 400A: Special Topics, Manufacturing for Clean Energy | Undergraduate | 2022 |
| MANU 481: Advanced Manufacturing Processes III | Undergraduate | 2021 |
{: .stack}

### Imperial College London

| Course or role | Level | Years |
|---|---|---|
| MSE 104: Deformation and Strength (lectures and tutorials) | Undergraduate, first year | 2012 to 2017 |
| MSE 307: Engineering Alloys (module leader) | Undergraduate, third year | 2017 to 2021 |
| MSE 414: Zirconium | Fourth year, MSc and MRes | 2014 to 2021 |
| MATE97049: Fusion and Advanced Reactors (module development and lectures) | | |
| Electron microscopy: SEM, EBSD, FIB and EDS | PhD | From 2015 |
| Introduction for PhD students: writing and conferences (two years) | PhD | |
| Director, MSc in Advanced Nuclear Engineering (including journal club) | Master’s | 2013 to 2019 |
{: .stack}

- As director of the MSc in Advanced Nuclear Engineering, Dr Britton was course director and tutor for 91 students.
- Dr Britton developed MSE 307 around case-based learning, with coursework using MATLAB to solve applied engineering problems.
- Dr Britton was nominated for Student Academic Choice Awards in 2015, 2016 and 2017.

### University of Oxford

| Role | Level | Years |
|---|---|---|
| Senior Demonstrator, third-year Materials Characterisation module | Undergraduate | 2011 to 2012 |
| College Lecturer (tutorials in microplasticity and macroplasticity), St Catherine’s College | Undergraduate | 2010 to 2011 |
{: .stack}

## Workshops

### Getting started with MTEX

A tutorial set for analyzing EBSD data with MTEX, routinely offered at UBC. It includes example data, loading scripts and worked examples to run section by section in MATLAB. [Get the workshop materials on GitHub](https://github.com/ExpMicroMech/MTEX_Workshop).

## Online Lectures

{% assign yt = site.data.youtube %}{% assign thousands = yt.total | divided_by: 1000 %}
Our free online lectures explain how modern electron microscopes work and how to get reliable data from them. They have had more than **{{ thousands }},000 views** across {{ yt.videos }} videos (updated {{ yt.updated | date: "%B %Y" }}), and are used as core resources at institutions including Microscopy Australia and McGill. Watch them in order, or jump to the topic you need.

<div class="cards">
<article>
<h3><a href="https://www.youtube.com/playlist?list=PLo_ZiAxtCLkqaujdC4pnAF7_rmQ0bPiqT">Electron backscatter diffraction (EBSD)</a></h3>
<p>Recorded in 2021. Starts with what EBSD can tell you and basic crystallography, then covers pattern formation, indexing, orientation conventions, data analysis, running an experiment and future directions, plus a seminar on discovering materials with EBSD.</p>
{% assign s = yt.series["PLo_ZiAxtCLkqaujdC4pnAF7_rmQ0bPiqT"] %}<p class="caption">{{ s.videos }} videos · about {{ s.views | divided_by: 1000.0 | round }},000 views</p>
</article>
<article>
<h3><a href="https://www.youtube.com/playlist?list=PLo_ZiAxtCLkq8aTrEu622S82UmWSDJpEX">Focused ion beams (FIB)</a></h3>
<p>Recorded in 2026. Seven lectures on how a FIB works, milling and polishing, deposition and etching, machining, tomography, and future directions, including capabilities at UBC.</p>
{% assign s = yt.series["PLo_ZiAxtCLkq8aTrEu622S82UmWSDJpEX"] %}<p class="caption">{{ s.videos }} videos · about {{ s.views | divided_by: 1000.0 | round }},000 views</p>
</article>
<article>
<h3><a href="https://www.youtube.com/playlist?list=PLo_ZiAxtCLkr1Voqk27Xb_LuJicH1vUjQ">Electron microscopy foundations</a></h3>
<p>Single-lecture introductions to <a href="https://youtu.be/h3Z2RTAlZSU">scanning electron microscopy (SEM)</a>, <a href="https://youtu.be/vBu9Xzc1TgE">energy dispersive X-ray spectroscopy (EDS)</a> and <a href="https://youtu.be/X-XG5RHlC-E">focused ion beams</a>. A good place to start.</p>
{% assign s = yt.series["PLo_ZiAxtCLkr1Voqk27Xb_LuJicH1vUjQ"] %}<p class="caption">{{ s.videos }} videos · about {{ s.views | divided_by: 1000.0 | round }},000 views</p>
</article>
</div>

All series are on [Ben’s YouTube playlists](https://www.youtube.com/@benbritton1389/playlists).

Lecture notes are on the [techniques page]({{ "/research/resources/" | relative_url }}#learn-with-us), and answers to past course questions are in the [student Q&A]({{ "/teaching/questions/" | relative_url }}).
