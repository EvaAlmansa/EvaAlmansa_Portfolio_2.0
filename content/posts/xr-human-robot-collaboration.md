---
takeaway: "Guide a mobile robot with hand gestures in Extended Reality."
title: "Toward Scalable XR Interfaces for Human-Robot Collaboration with AMRs: Localization and Co-carrying via Synthetic Data"
date: "2026-01-31"
cover: "/images/cala_gonone.jpg"
thumbnail: "https://i.ytimg.com/vi/DXQIelGZDP8/hqdefault.jpg"
tags: [Robotics, Extended Reality, Human-Robot Collaboration]
---

Book chapter by **Eva Almansa**, Xiao Lin, Iñigo Mendizabal-Arrieta and Sara García, published in *Distributed Computing and Artificial Intelligence, 22nd International Conference* (Lecture Notes in Networks and Systems), pp. 337–347, 2026.

> [Read the chapter at Springer](https://link.springer.com/chapter/10.1007/978-3-032-04160-9_30)

> DOI: [10.1007/978-3-032-04160-9_30](https://doi.org/10.1007/978-3-032-04160-9_30)

## Video

<div style="position: relative; padding-bottom: 56.25%; height: 0; overflow: hidden;">
<iframe src="https://www.youtube.com/embed/DXQIelGZDP8" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; border:0;" allowfullscreen title="dAIEdge: Gesture-Based XR Interfaces for Remote Human–Robot Interaction"></iframe>
</div>

## In short

- **Problem:** controlling a mobile robot intuitively, in tasks that need spatial awareness and real-time control.
- **Approach:** hand gestures in an XR headset, with a digital twin synchronized with the physical robot.
- **Result:** about 300 ms from gesture to motion and 94.1% interaction accuracy.

## Related demo: human-robot co-carrying

Human-robot adaptive collaboration, one of the Smart Warehouse scenarios of the EU project [dAIEdge](https://daiedge.eu/) (Horizon Europe, grant agreement No. 101120726), at the Vicomtech robotics laboratory: a worker commands an Autonomous Mobile Robot (AMR) with gestures, and the robot and a person carry an object together, with the robot adapting to the person and the environment.

The video shows the result after training a model in simulation. This result goes beyond what the chapter reports.

<div style="position: relative; padding-bottom: 56.25%; height: 0; overflow: hidden;">
<iframe src="https://www.youtube.com/embed/o0fIwGEIMUM" style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; border:0;" allowfullscreen title="Human-Robot Co-Carrying with an Autonomous Mobile Robot (AMR) | Lab Demo"></iframe>
</div>

## Abstract

We present an XR-based gesture interface for intuitive human-robot collaboration with an Autonomous Mobile Robot (AMR), targeting tasks that require spatial awareness and real-time control. The system integrates a Varjo XR-3 headset with Ultraleap hand tracking and a Unity-based Digital Twin, synchronized with the physical robot via ROS. Operators interact naturally through hand gestures, supported by low-latency communication and real-time feedback. To address challenges in localization accuracy and co-carrying coordination, we introduce a synthetic data generation pipeline within the virtual environment. This enables the simulation of diverse scenarios for training models that improve AMR localization and human-robot coordination. While the current implementation focuses on a single AMR, the architecture is designed for scalability, with future extensions exploring distributed teleoperation using edge computing. The proposed framework contributes to the development of scalable, data-driven, and immersive XR interfaces for advanced human-robot collaboration in Industry 5.0 environments.

## Results

- **System:** Varjo XR-3 headset, Ultraleap hand tracking, Unity digital twin, ROS and a PAL Robotics TIAGo base.
- **Latency:** about 300 ms from gesture to robot motion (40 trials, 3 users).
- **Usability:** 94.1% interaction accuracy and 4.5/5 comfort score (8 participants).
- **Localization:** 50 mm mean position error against a laser tracker (180 pose samples).

**Limitations:** a single robot, a controlled lab environment, a small user study, and synthetic data not yet used for training.

## Bibtex reference

```
@InCollection{Almansa:2026:XRHRC,
    author = {Eva Almansa and Xiao Lin and I{\~n}igo Mendizabal-Arrieta and Sara Garc{\'i}a},
    title = {Toward Scalable XR Interfaces for Human-Robot Collaboration with AMRs: Localization and Co-carrying via Synthetic Data},
    booktitle = {Distributed Computing and Artificial Intelligence, 22nd International Conference},
    series = {Lecture Notes in Networks and Systems},
    publisher = {Springer},
    pages = {337--347},
    year = {2026},
    doi = {10.1007/978-3-032-04160-9_30},
}
```
