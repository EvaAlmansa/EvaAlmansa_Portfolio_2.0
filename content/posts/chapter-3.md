---
title: "[IEEE TVCG 2022] Instant Automatic Emptying of Panoramic Indoor Scenes"
date: "2022-11-06"
cover: "/images/emptying.png"
thumbnail: "/images/emptying.png"
tags: [Room Emptying, Equirectangular Projection, 3D Reconstruction, Indoor Environment, Computer Vision]
subtitle: "We have developed a novel light-weight end-to-end deep network that, from an input 360º image of a furnished indoor space automatically returns, with very low latency, an omnidirectional photorealistic view and architecturally plausible depth of the same scene emptied of all clutter."
---

![emptying](/images/emptying.png)

# Abstract

Nowadays 360° cameras, capable to capture full environments in a single shot, are increasingly being used in a variety of Extended Reality (XR) applications that require specific Diminished Reality (DR) techniques to conceal selected classes of objects. In this work, we present a new data-driven approach that, from an input 360° image of a furnished indoor space automatically returns, with very low latency, an omnidirectional photorealistic view and architecturally plausible depth of the same scene emptied of all clutter. Contrary to recent data-driven inpainting methods that remove single user-defined objects based on their semantics, our approach is holistically applied to the entire scene, and is capable to separate the clutter from the architectural structure in a single step. By exploiting peculiar geometric features of the indoor environment, we shift the major computational load on the training phase and having an extremely lightweight network at prediction time. Our end-to-end approach starts by calculating an attention mask of the clutter in the image based on the geometric difference between full and empty scene. This mask is then propagated through gated convolutions that drive the generation of the output image and its depth. Returning the depth of the resulting structure allows us to exploit, during supervised training, geometric losses of different orders, including robust pixel-wise geometric losses and high-order 3D constraints typical of indoor structures. The experimental results demonstrate that our method provides interactive performance and outperforms current state-of-the-art solutions in prediction accuracy on available commonly used indoor panoramic benchmarks. In addition, our method presents consistent quality results even for scenes captured in the wild and for data for which there is no ground truth to support supervised training.

## Summary

Within EVOCATION, we have developed a novel light-weight end-to-end deep network that, from an input 360º image of a furnished indoor space automatically returns, with very low latency, an omnidirectional photorealistic view and architecturally plausible depth of the same scene emptied of all clutter.
In this case, ESR03 (Eva Almansa) has contributed to the validation of the approach by performing tests on standard benchmarks and user-captured data.

The work has been presented at ISMAR 2022 and is published in [IEEE Transactions on Visualization and Computer Graphics](https://ieeexplore.ieee.org/xpl/RecentIssue.jsp?punumber=2945)

> DOI: [10.1109/TVCG.2022.3202999](https://doi.org/10.1109/TVCG.2022.3202999)

> [CRS4 open access](https://www.crs4.it/vic/cgi-bin/bib-page.cgi?id=%27Pintore:2022:IAE%27)

## Bibtex references

```
@Article{Pintore:2022:IAE,
    author = {Giovanni Pintore and Marco Agus and Eva Almansa and Enrico Gobbetti},
    title = {Instant Automatic Emptying of Panoramic Indoor Scenes},
    journal = {IEEE Transactions on Visualization and Computer Graphics},
    volume = {28},
    number = {11},
    pages = {3629--3639},
    month = {November},
    year = {2022},
    note = {Proc. ISMAR.},
    url = {http://vic.crs4.it/vic/cgi-bin/bib-page.cgi?id='Pintore:2022:IAE'},
}
```
