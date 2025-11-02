---
layout: archive
title: "Research"
permalink: /research/
author_profile: true
---

## Overview

Samuel Soutullo's research revolves around efficient and lossless representations of LiDAR data for robotics, mapping, and autonomous perception. His flagship project, **ALICE-LRI**, addresses the long-standing problem of geometric inconsistency in LiDAR range-image projections.

## ALICE-LRI: Automatic LiDAR Intrinsic Calibration Estimation for Lossless Range Images

* **Goal:** achieve *lossless* projection of spinning-LiDAR point clouds without vendor calibration files.
* **Method:** infer beam angles, offsets, and per-channel calibration parameters automatically.
* **Results:** 0 % point loss on KITTI and DurLAR datasets; geometric accuracy within sensor precision limits.
* **Implementation:** modular C++ core with Python bindings for reproducibility and open-source integration.
* **Performance:** 2–8 ms encoding overhead, maintaining real-time feasibility.
* **Repository:** [https://github.com/samuelsoutullo/alice-lri](https://github.com/samuelsoutullo/alice-lri)

![LiDAR diagram](/assets/img/lidar-diagram.png)

## Publications

{% if site.data.publications %}
  {% for pub in site.data.publications %}
  <div style="margin-bottom: 1.5em;">
    <h3 style="margin-bottom: 0.3em;">{{ pub.title }}</h3>
    <p style="margin: 0.2em 0;"><em>{{ pub.authors }}</em></p>
    <p style="margin: 0.2em 0;"><strong>{{ pub.venue }}</strong>, {{ pub.year }}</p>
    <p style="margin: 0.2em 0;">{{ pub.description }}</p>
    {% if pub.link %}
      <p style="margin: 0.2em 0;"><a href="{{ pub.link }}" target="_blank">Read more →</a></p>
    {% endif %}
  </div>
  {% endfor %}
{% else %}
  <p>Publications list will be populated from <code>_data/publications.yml</code>.</p>
{% endif %}

## Future Work

1. Multi-sensor and panoramic LiDAR fusion.
2. Coupling with LiDAR compression and SLAM frameworks.
3. HPC acceleration of calibration inference.
4. Comparative evaluation on next-generation sensors (Ouster OS1, Velodyne Alpha Prime).
