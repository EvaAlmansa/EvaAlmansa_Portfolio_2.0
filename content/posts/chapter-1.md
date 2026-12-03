---
takeaway: "From one 360° photo of a room, estimate how far away everything is."
title: "[CVPR 2021] SliceNet: Deep Dense Depth Estimation From a Single Indoor Panorama Using a Slice-Based Representation"
date: "2021-11-02"
cover: "/images/slicenet.png"
thumbnail: "/images/slicenet.png"
tags: [Depth Estimation, Equirectangular Projection, 3D Reconstruction, Indoor Environment, Computer Vision]
subtitle: "We have introduced a novel method for deep neural network solution, dubbed SliceNet, which predicts the depth map starting from a single indoor 360º image."
---

![slicenet](/images/slicenet.png)

# Abstract

We introduce a novel deep neural network to estimate a depth map from a single monocular indoor panorama. The network directly works on the equirectangular projection, exploiting the properties of indoor 360 images. Starting from the fact that gravity plays an important role in the design and construction of man-made indoor scenes, we propose a compact representation of the scene into vertical slices of the sphere, and we exploit long- and short-term relationships among slices to recover the equirectangular depth map. Our design makes it possible to maintain high-resolution information in the extracted features even with a deep network. The experimental results demonstrate that our method outperforms current state-of-the-art solutions in prediction accuracy, particularly for real-world data.

## Summary

Within EVOCATION, we have introduced a novel method for deep neural network solution, dubbed SliceNet, which predicts the depth map starting from a single indoor 360º image. Since gravity plays an important role in the design and construction of interior environments, world-space vertical and horizontal features have different characteristics in most, if not all, man-made environments. We therefore leverage the peculiar characteristics of gravity-aligned images of indoor environments in our network design. ESR03 (Eva Almansa) has contributed to the conceptualization, methodology, software, and validation of this approach, under the supervision of Giovanni Pintore and Enrico Gobbetti at CRS4.

The method has been presented at CVPR 2021.

> [CVPR 2021 open access](https://openaccess.thecvf.com/content/CVPR2021/html/Pintore_SliceNet_Deep_Dense_Depth_Estimation_From_a_Single_Indoor_Panorama_CVPR_2021_paper.html)

> DOI: [10.1109/CVPR46437.2021.01137](https://doi.org/10.1109/CVPR46437.2021.01137)

> [CRS4 open access](https://publications.crs4.it/pubdocs/2021/PASG21/)

## Poster

Almansa et al. **Indoor 3D Reconstruction from Omnidirectional Input**, ICVSS 2022 ([Poster](https://drive.google.com/file/d/1OjMn5MV9WcpvRoZSjImn3ACk3xBRmH_P/view?usp=drive_link)).

![ICVSS 2022 poster](/images/ICVSS_2022_Poster_AlmansaEva.png)

## Bibtex references

```
@InProceedings{PASG21,
  author       = {Pintore, G. and Agus, M. and Almansa, E. and Schneider, J. and Gobbetti, E.},
  title        = {SliceNet: deep dense depth estimation from a single indoor panorama using a slice-based representation},
  booktitle    = {Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
  pages        = {11531--11540},
  year         = {2021},
  note         = {Selected as oral presentation.},
  keywords     = {depth map estimation, neural network, indoor 3D layout},
  url          = {https://publications.crs4.it/pubdocs/2021/PASG21},
}
```
