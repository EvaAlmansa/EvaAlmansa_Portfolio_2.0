---
takeaway: "From one 360° photo, reconstruct the 3D shape of a room."
title: "[TOG 2021] Deep3DLayout: 3D reconstruction of an indoor layout from a spherical panoramic image"
date: "2021-12-10"
cover: "/images/deep3dlayout.png"
thumbnail: "/images/deep3dlayout.png"
tags: [3D Layout Estimation, Equirectangular Projection, 3D Reconstruction, Indoor Environment, Computer Vision]
subtitle: "We have introduced a novel technique, dubbed Deep3DLayout, that exploits a graph convolutional network (GCN) to directly infer a watertight 3D mesh representation of the room shape from a gravity-aligned panoramic image."
---

![deep3dlayout](/images/deep3dlayout.png)

# Abstract

Recovering the 3D shape of the bounding permanent surfaces of a room from a single image is a key component of indoor reconstruction pipelines. In this article, we introduce a novel deep learning technique capable to produce, at interactive rates, a tessellated bounding 3D surface from a single 360° image. Differently from prior solutions, we fully address the problem in 3D, significantly expanding the reconstruction space of prior solutions. A graph convolutional network directly infers the room structure as a 3D mesh by progressively deforming a graph-encoded tessellated sphere mapped to the spherical panorama, leveraging perceptual features extracted from the input image. Important 3D properties of indoor environments are exploited in our design. In particular, gravity-aligned features are actively incorporated in the graph in a projection layer that exploits the recent concept of multi head self-attention, and specialized losses guide towards plausible solutions even in presence of massive clutter and occlusions. Extensive experiments demonstrate that our approach outperforms current state of the art methods in terms of accuracy and capability to reconstruct more complex environments.

## Summary

Within EVOCATION, we have introduced a novel technique, dubbed Deep3DLayout, that exploits a graph convolutional network (GCN) to directly infer a watertight 3D mesh representation of the room shape from a gravity-aligned panoramic image. ESR03 (Eva Almansa) has contributed to the conceptualization, methodology, software, and validation of this approach, under the supervision of Giovanni Pintore and Enrico Gobbetti at CRS4.

The work has been presented at SIGGRAPH Asia 2021 and published in ACM Transactions on Graphics.

> DOI: <https://doi.org/10.1145/3478513.3480480>

> [CRS4 open access](https://publications.crs4.it/pubdocs/2021/PAAG21/)

## Dataset

In the original article, we analyzed results standard publicly available datasets, containing thousands of indoor scenes and commonly adopted for benchmarking 3D layout recovery in order to provide a comparison with state-of-the-art work.

However, due to the focus of prior works, these benchmarks mostly consist of Manhattan World model (MWM: horizontal floors and ceilings, vertical walls meeting at right angles) structures.
Since our method is more general, we extend the testing set with the publicly available *AtlantaLayout* dataset, which also contains rooms with curved walls or meeting at non-right angles. In addition, we prepared a specific dataset, called *Pano3DLayout*, containing 106 more complex environments, not included in previous benchmarks, such as, for example, scenes with sloped or stepped ceilings, domes, and interconnections of different rooms.

> Pano3DLayout: <https://github.com/EvaAlmansa/Pano3DLayout/tree/master>

## Poster

Almansa et al. **Indoor 3D Reconstruction from Omnidirectional Input**, ICVSS 2022 ([Poster](https://drive.google.com/file/d/1OjMn5MV9WcpvRoZSjImn3ACk3xBRmH_P/view?usp=drive_link)).

![ICVSS 2022 poster](/images/ICVSS_2022_Poster_AlmansaEva.png)

## Bibtex references

```
@Article{PAAG21,
  author       = {Pintore, G. and Almansa, E. and Agus, M. and Gobbetti, E.},
  title        = {Deep3DLayout: 3D Reconstruction of an Indoor Layout from a Spherical Panoramic Image},
  journal      = {ACM Transactions on Graphics},
  number       = {6},
  volume       = {40},
  pages        = {250:1--250:12},
  month        = {december},
  year         = {2021},
  note         = {Proc. SIGGRAPH Asia 2021},
  keywords     = {Indoor 3D Reconstruction, Spherical Panoramic Image},
  doi          = {10.1145/3478513.3480480},
  url          = {https://publications.crs4.it/pubdocs/2021/PAAG21},
}
```
