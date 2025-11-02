---
layout: archive
title: "Curriculum Vitae"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
---

{% include base_path %}

Download the full CV in PDF format: [Download CV (PDF)](/files/cv.pdf)

## Education

* **Ph.D. Candidate in Computer Science** (in progress)  
  University of Santiago de Compostela (USC), Spain  
  Research focus: LiDAR intrinsic calibration, lossless range-image generation

* **Master's Degree in High-Performance Computing**  
  University of Santiago de Compostela (USC), Spain

* **Bachelor's Degree in Computer Engineering**  
  University of Santiago de Compostela (USC), Spain

## Research Experience

* **Predoctoral Researcher** (current)  
  Research Centre on Intelligent Technologies (CiTIUS), USC  
  - Lead developer of ALICE-LRI project
  - LiDAR calibration and range-image compression research
  - HPC and heterogeneous computing applications

* **Research Stay** (planned)  
  Focus: Advanced LiDAR processing and SLAM integration

## Skills

### Programming Languages
* C/C++ (expert)
* Python (expert)
* SYCL/oneAPI
* CUDA

### Areas of Expertise
* LiDAR data processing and calibration
* 3D computer vision
* High-performance computing (HPC)
* Heterogeneous architectures (CPU–GPU–FPGA)
* Quantum computing frameworks
* Real-time robotics systems

### Tools & Frameworks
* Point Cloud Library (PCL)
* ROS/ROS2
* CMake, Git
* Docker, Linux systems

## Publications

{% if site.data.publications %}
  {% for pub in site.data.publications %}
  * **{{ pub.title }}**  
    {{ pub.authors }}  
    *{{ pub.venue }}*, {{ pub.year }}  
    {% if pub.link %}[Link]({{ pub.link }}){% endif %}
  {% endfor %}
{% else %}
  <ul>{% for post in site.publications reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>
{% endif %}

## Teaching

  <ul>{% for post in site.teaching reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>

* Databases for Philology (undergraduate course)
* Undergraduate thesis co-supervision

## Service and Outreach

* Participation in supercomputing and quantum technology outreach events
* Promotion of computational sciences in interdisciplinary contexts
* Open-source software development and community contribution
