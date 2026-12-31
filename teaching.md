---
permalink: /teaching/
title: "Teaching and microscopy training"
heading: "Teaching and training"
description: "One-to-one electron microscopy training at the UBC EM Lab, custom EBSD courses for companies, university courses and free online lectures on SEM, FIB, EBSD and EDS."
related: ["/research/resources/", "/collaborations/"]
---

<nav class="page-index" aria-label="On this page">
<a href="#electron-microscopy-training">EM training</a>
<a href="#current-teaching">Current</a>
<a href="#past-teaching">Past</a>
<a href="#workshops">Workshops</a>
<a href="#online-lectures">Online lectures</a>
</nav>

<p class="lead">Teaching spans advanced manufacturing, clean energy and sustainability, and materials characterization, combining hands-on learning with real-world case studies.</p>

## Electron microscopy training

### One-to-one training in the EM Lab

We provide one-to-one teaching for the [UBC Electron Microscopy (EM) Laboratory](https://emlab.mtrl.ubc.ca/), combining our Canvas course with in-person, hands-on teaching. Many members of the team deliver it, including Dr Ben Britton, Dr Ruth Birch, Dr Simon Tsianikas, Dr Allison Mis, Haroon Qaiser and Graeme Francolini.

To take this training, send an access request to the EM Lab. Start at the [EM Lab website](https://emlab.mtrl.ubc.ca/), or see [who to contact](https://emlab.mtrl.ubc.ca/contact-us/).

### Custom courses for companies

We also deliver custom courses for corporate clients, with hands-on sessions where appropriate. For example, we have a two-day [EBSD]({{ '/research/ebsd/' | relative_url }}) course that we can customize to help people understand the technique, how to prepare samples, how to conduct experiments and how to analyze data.

Get in touch to find out what a course would look like for your team, and what it would cost to develop and deliver.

{% include email.html who="ubc" label="Ask about a course for your team" %}

## Current Teaching

### Undergraduate

**MANU 480: Advanced Manufacturing Processes II**, University of British Columbia.

This 3-credit course has three modules: additive manufacturing (3D printing), bulk metal forming, and winter sports goods manufacturing (skis and other hardgoods).

**MANU equity, diversity and inclusion (EDI) seminar**: a two-hour seminar created and delivered for all second-year MANU students (yearly, 2022–2025), University of British Columbia.

**MECH 222**: guest lectures on equity, diversity and inclusion (2023 to present), University of British Columbia.

### Graduate

Informal teaching through the **Characterization@UBC** Fall and Summer Schools and Clinics, including:

- **Fall Schools:** co-organizing and lecturing at two three-day schools in materials characterization, with 80 delegates in 2025 and 100 in 2026.
- **MTEX and EBSD clinic:** December 2026, with 55 attendees, including 15 online.

## Past Teaching

### University of British Columbia

| Course | Level | Years |
|---|---|---|
| MANU 458: Manufacturing for Clean Energy | Undergraduate | 2023 to 2025 |
| MANU 400A: Special Topics, Manufacturing for Clean Energy | Undergraduate | 2022 |
| MANU 481: Advanced Manufacturing Processes III | Undergraduate | 2021 |
{: .courses}

### Imperial College London

| Course or role | Level | Years |
|---|---|---|
| MSE 104: Deformation and Strength (lectures and tutorials) | Undergraduate, first year | 2012 to 2017 |
| MSE 307: Engineering Alloys (module leader) | Undergraduate, third year | 2017 to 2021 |
| MSE 414: Zirconium | Fourth year, MSc and MRes | 2014 to 2021 |
| MATE97049: Fusion and Advanced Reactors (module development and lectures) | | |
| Electron microscopy: SEM, EBSD, FIB and EDS | PhD | 2015 to 2021 |
| Introduction for PhD students: writing and conferences (two years) | PhD | |
| Director, MSc in Advanced Nuclear Engineering (including journal club) | Master’s | 2013 to 2019 |
{: .courses}

- As director of the MSc in Advanced Nuclear Engineering, Dr Britton was course director and tutor for 91 students.
- Dr Britton developed MSE 307 around case-based learning, with coursework using MATLAB to solve applied engineering problems.
- Dr Britton was nominated for Student Academic Choice Awards in 2015, 2016 and 2017.

### University of Oxford

| Role | Level | Years |
|---|---|---|
| Senior Demonstrator, third-year Materials Characterisation module | Undergraduate | 2011 to 2012 |
| College Lecturer (tutorials in microplasticity and macroplasticity), St Catherine’s College | Undergraduate | 2010 to 2011 |
{: .courses}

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

Lecture notes are on the [equipment and resources page]({{ "/research/resources/" | relative_url }}#learn-with-us).
