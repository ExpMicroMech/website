---
title: "Student Q&A"
permalink: /teaching/questions/
description: "Answers to student questions on engineering alloys, titanium, zirconium, dislocations and microscopy."
related: ["/teaching/", "/research/"]
---

The '**Question**' is as posed by a student in the cohort (with some minor editing by me). The '**Answer**' is my response. I've tried to include links to further (web) resources where I can. I will also respond to comments if you'd like!

{::options toc_levels="2" /}

* TOC
{:toc}

## MSE 307 Questions:

From MSE 307, Engineering Alloys, at Imperial College London.

**Question:** In the Kroll processing of titanium. How is the chlorine managed, with respect to disposal and reuse?

**Answer:** A full description of the Kroll process can be found in the paper by [Nakamura et al. (2017)](https://www.jim.or.jp/journal/e/pdf3/58/03/319.pdf). Chlorine and magnesium are continually re-used in this process, as they can be decomposed back to chlorine gas and magnesium metal through electrolysis.

**Question:** For jet engine parts, why is the lifetime of the parts different? Would it be more cost effective to have parts that have a similar lifetime (like how automobiles are engineered)?

**Answer:** The jet engine industry tends to operate with a significant investment in the maintenance and continued running of the jet engine. The air frame and jet engine are routinely inspected, and parts, as needed, are replaced. In this service contract model, it is in the interest of manufacturers to increase the duration between inspections and to maximize the life between part rotations. For an idea of the inspection cycles, please see the Wikipedia article on [Aircraft inspections](https://en.m.wikipedia.org/wiki/Aircraft_maintenance_checks), as with any Wikipedia article it is important that you follow up to the primary sources to assess the quality of the article, such as the FAA and the [skybrary](https://www.skybrary.aero/index.php/Airworthiness_-_The_System). In contrast, automobiles are sold to have an estimated lifecycle of c.10-15 years (depending on fleet), even with annual inspections and services (which do represent a direct financial return for the manufacturers).

**Question:** On slide 32 of L1&2 you mention that titanium is weight saving, in terms of primary and secondary, what does this mean?

**Answer:** There is primary weight saving of the part, secondary weight saving is that less weight is required to support the part, to contain the part (in accident scenarios), and to carry the part (fuel).

**Question:** What do you mean about phase stabilizing elements for titanium?

**Answer:** The alpha phase stabilizers [O,N,C,Al] enhance the fraction of alpha phase in the alloy and (often) raise the alpha transus temperature. The beta phase stabilizers increase the volume fraction of the beta phase, reduce the beta transus temperature. These elements also often preferentially segregate to their respective phases.

**Question:** Please can you explain the Burgers orientation (BOR) relationship?

**Answer:** The BOR indicates that the basal plane of the HCP can be parallel to the {101} plane of the BCC phase, and one &lt;a> direction can overlap with a a/2&lt;111> Burgers vector in the BCC phase. This restricts the number of orientational variants observed in the HCP phase when sampling through the solid state phase transformation. For more examples, see section 4a of [Britton et al.](http://rspa.royalsocietypublishing.org/content/471/2178/20140881) and crystallographic analysis in [Tong et al.](https://dx.doi.org/10.1111/jmi.12569) for more examples (and follow-on references).

## MSE 104 Questions:

From MSE 104, Deformation and Strength, at Imperial College London.

**Question:** In the pile-up model, why does a larger grain size lead to a larger stress?

**Answer:** If we deform a metal to a fixed strain, then the total number of dislocations used to accommodate that strain is larger when we have a larger grain size, the number of dislocations is larger to accommodate the strain, as strain is "change in length over original length", change in length is related to the number of dislocations & the length of the Burgers vector, and the grain size is larger. The strain ahead of a dislocation pile up is proportional to square root of the number of dislocations.

**Question:** Please can you explain the field plots around the dislocations (page 181-184 of the notes)?

**Answer:** These are plots of the magnitude of the stress field with respect to position around a dislocation. The 'take home' messages from these stress fields are given in the following slides.

**Question:** What is the difference between a coherent and incoherent interface/boundary?

**Answer:** A coherent interface is where the two grains/phases match at the interface perfectly. An incoherent interface is where they do not match. In the context of precipitate hardening, this interface is between the parent matrix and the precipitate.

If you are interested - there is much more detail, for example, here: [http://www.eng.utah.edu/~lzang/images/lecture-21.pdf](http://www.eng.utah.edu/~lzang/images/lecture-21.pdf)

**Question:** Can you please share more information on the dislocation model presented in the lecture?

**Answer:** Yes - you can find it here. <https://www-03.ibm.com/press/us/en/pressrelease/22038.wss>

Note that I made a mistake in the lecture and incorrectly said this was a dislocation dynamics simulation. It is in fact a molecular dynamics simulation, sorry!

**Question:** For the Single Arm Frank-Read Source, is the mobile segment the slip plane?

**Answer:** This cannot be the case, as the dislocation is a line defect. The slip plane is a planar defect.

The mobile dislocation segment is a dislocation segment that is contained on a glissile slip plane. This compares with the pinned, i.e. sessile, segment that is holding the single armed source in position.

**Question:** I have found several mistakes in the lecture notes and slides, please can you correct them?

**Answer:** Please can you direct me to where these mistakes are and I can assess where they are? There are a few minus sign errors that I have mentioned in the lectures themselves.

**Follow-up question:** There are many blank equations in the notes, such as the inter-atomic potential section.

**Answer:** These sections are intentionally blank in the lecture notes. The derivations were provided in the lectures themselves for you to include and annotate by hand. The blank spaces were provided for you to complete this activity.

**Question:** Why does the presence of a characteristic Burgers' vector for each dislocation mean that a dislocation must terminate on another defect?

**Answer:** The Burgers’ vector is the characteristic feature of a dislocation and it is the ‘translation’ defect that is characteristic of the dislocation. At the ‘end’ of this dislocation, this defect must be ‘put’ somewhere (to sort of ‘cancel’ out). This can only be done on: (1) itself; (2) another dislocation; (3) or another defect like a grain boundary, surface, or phase boundary.

**Follow-up question:** Could you explain this another way?

**Answer:** Not that easily without invoking some other fields of study I am afraid. It is a geometrical requirement. Perhaps this may help: <https://physics.stackexchange.com/questions/106679/why-cant-a-dislocation-terminate-in-the-bulk>

**Follow up answer #2 (following help from some Tweeps, answer courtesy of @egg\_daddy):** "The dislocation is the boundary between slipped and unslipped crystal. Boundaries can't just stop, cf coastlines."

**Question:** Please can you supply more information about grain boundary characterization?

**Answer:** You can find out more on this within Hull & Bacon. There are a few interesting resources on this:

<https://en.wikipedia.org/wiki/Grain_boundary> --> this is remarkably well written.

[http://www.eng.fsu.edu/~kalu/ema4225/lec\_notes/W16.ppt](http://www.eng.fsu.edu/~kalu/ema4225/lec_notes/W16.ppt)

**Question:** What is the misorientation for a dislocation?

**Answer:** There is no ‘misorientation’ on a dislocation. A low angle grain boundary can be described in terms of an array of dislocations. More detail of this is discussed in Hull & Bacon.

There are some good pictures here - but the details are a bit beyond the MSE104 course - [http://www.tf.uni-kiel.de/matwis/amat/def\_en/kap\_7/backbone/r7\_2\_1.html](http://www.tf.uni-kiel.de/matwis/amat/def_en/kap_7/backbone/r7_2_1.html)

**Question:** What is the difference between simple shear and pure shear?

**Answer:** Consider the strain ellipse. In order for the simple shear to match the pure shear ellipse, there is a small rotation required.

These two websites may help:

[http://www.geosci.usyd.edu.au/users/prey/Teaching/Geol-3101/Strain/STRAINd.htm](http://www.geosci.usyd.edu.au/users/prey/Teaching/Geol-3101/Strain/STRAINd.htm)

<https://www.uwgb.edu/dutchs/structge/shear.htm>

**Question:** For shear strain, why do we care about the directions the original length and the displacement?

**Answer:** By definition the shear strain is given as a change in angle, which therefore gives you the formulation as I show. This is evident in the recent derivation of the energy of the screw dislocation (see the relationship of gamma, b and the circumference of the roll).

**Question:** Could you explain the shear directions for pure vs simple shear (ref slides 33-34)?

In simple shear, imagine sliding a deck of cards. The object changes shape due to the deck shearing sideways.

In pure shear, imagine pulling across the diagonal of the rectangle. The object changes shape via shear (there's a change in angle involved). However these two different strain states are rotated by an angle with respect to each other.

You can find pictures of these states here: <https://www.uwgb.edu/dutchs/structge/shear.htm>

**Question:** Could you provide some examples of Mohr's circle?

**Answer:** A good question - there are examples in most engineering books. You can find some online here:

[http://users.ox.ac.uk/~kneabz/Stress6\_ht08.pdf](http://users.ox.ac.uk/~kneabz/Stress6_ht08.pdf) (stop at slide 15 for first year!)

<https://web.iit.edu/sites/web/files/departments/academic-affairs/Academic%20Resource%20Center/pdfs/Mohr_Circle.pdf>

[http://www.dummies.com/education/science/using-mohrs-circle-to-find-principal-stresses-and-angles/](http://www.dummies.com/education/science/using-mohrs-circle-to-find-principal-stresses-and-angles/)

(Sorry about the link – it’s a good explanation though!)

There are some good examples here:

[http://www.tech.plym.ac.uk/sme/mfrg315/mohrc1.htm](http://www.tech.plym.ac.uk/sme/mfrg315/mohrc1.htm)

The Wikipedia article is useful (but a bit more detailed than you might want...): <https://en.wikipedia.org/wiki/Mohr's_circle>
