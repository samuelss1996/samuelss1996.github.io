# ALICE-LRI Content Reference

This document provides detailed content guidelines for the ALICE-LRI project description used throughout the website.

## Project Overview

**Full Name:** Automatic LiDAR Intrinsic Calibration Estimation for Lossless Range Images

**Abbreviation:** ALICE-LRI

**Primary Goal:** Enable lossless projection of spinning-LiDAR point clouds without requiring vendor calibration files

## Key Technical Details

### Core Innovation
- Automatic inference of LiDAR intrinsic parameters directly from point clouds
- No dependency on manufacturer calibration files
- General method applicable across different LiDAR models

### Performance Metrics
- **Point Loss:** 0% on KITTI and DurLAR datasets
- **Geometric Accuracy:** Within sensor precision limits
- **Processing Overhead:** 2-8 ms encoding time
- **Real-time Capability:** Maintains real-time feasibility for robotics applications

### Technical Approach
- Infers beam angles, offsets, and per-channel calibration parameters
- Modular C++ core architecture
- Python bindings for research reproducibility
- Compatible with existing compression and SLAM pipelines

### Implementation
- **Primary Language:** C++
- **Bindings:** Python
- **Architecture:** Modular, extensible design
- **Integration:** Plug-and-play with standard LiDAR processing workflows

## Research Context

### Problem Addressed
Geometric inconsistency in traditional LiDAR range-image projections has been a long-standing challenge in:
- Mobile robotics
- Autonomous driving
- 3D mapping and SLAM
- Point cloud compression

### Impact
ALICE-LRI enables:
1. Perfect point preservation in range images
2. Sensor-agnostic LiDAR processing
3. Improved data compression efficiency
4. Enhanced downstream task performance

### Validation
- Tested on standard datasets: KITTI, DurLAR
- Comparison with vendor-calibrated systems
- Real-world deployment scenarios
- Cross-sensor validation

## Application Domains

1. **Autonomous Vehicles**
   - Real-time perception
   - Sensor fusion
   - HD mapping

2. **Robotics**
   - Mobile robot navigation
   - Object detection and tracking
   - Dynamic environment mapping

3. **Data Management**
   - Point cloud compression
   - Storage optimization
   - Bandwidth-efficient transmission

4. **Research Infrastructure**
   - Reproducible LiDAR experiments
   - Dataset creation and curation
   - Benchmarking frameworks

## Future Research Directions

### Near-term
1. Extension to panoramic and solid-state LiDAR sensors
2. Integration with modern compression standards
3. GPU acceleration of calibration inference
4. Real-time adaptive calibration

### Long-term
1. Multi-sensor fusion frameworks
2. Learning-based calibration refinement
3. Temporal calibration tracking
4. Edge deployment optimization

## Related Publications

Publications are managed in `_data/publications.yml` and should follow this structure:

```yaml
- title: "A General Method for Lossless LiDAR Range Image Generation..."
  authors: "Samuel Soutullo, Francisco Javier Cardama Santiago"
  venue: "Journal of Field Robotics (under review)"
  year: 2025
  link: "https://arxiv.org/abs/..."
  description: "Introduces ALICE-LRI, achieving perfect point preservation..."
  highlight: 1
```

## Presentation Guidelines

### Elevator Pitch (30 seconds)
"ALICE-LRI automatically calibrates LiDAR sensors from their point clouds alone, enabling perfect range-image reconstruction without manufacturer files. It achieves zero point loss while adding only 2-8 milliseconds of processing time."

### Short Description (2 minutes)
"Traditional LiDAR range-image projections suffer from geometric inconsistencies due to missing or incorrect calibration parameters. ALICE-LRI solves this by automatically inferring beam angles and sensor intrinsics directly from the point cloud data. This general method works across different LiDAR models and achieves perfect point preservation—zero loss—on standard benchmarks like KITTI and DurLAR. The 2-8 millisecond overhead maintains real-time capability for robotics applications."

### Technical Overview (5 minutes)
Include discussion of:
- The calibration inference algorithm
- Range-image projection mathematics
- Validation methodology and datasets
- Performance benchmarks
- Integration with existing pipelines
- Open-source implementation details

## Visual Assets

### Recommended Diagrams

1. **System Architecture**
   - Input: Raw point cloud
   - Process: Calibration inference → Range image generation
   - Output: Lossless range image + calibration parameters

2. **Performance Comparison**
   - Point loss comparison (ALICE-LRI vs. traditional methods)
   - Processing time breakdown
   - Geometric accuracy metrics

3. **Application Examples**
   - Before/after reconstruction quality
   - Integration with SLAM systems
   - Compression pipeline integration

4. **Sensor Coverage**
   - List of validated LiDAR models
   - Beam pattern visualizations
   - Cross-platform compatibility matrix

## Keywords and Tags

**Primary Keywords:**
- LiDAR calibration
- Range image
- Lossless reconstruction
- Intrinsic parameters
- 3D sensing

**Secondary Keywords:**
- Point cloud processing
- Spinning LiDAR
- Autonomous driving
- Mobile robotics
- Sensor calibration

**Technical Tags:**
- Computer vision
- 3D perception
- Real-time systems
- High-performance computing
- Open-source software

## External Repository

Once available, the GitHub repository should include:
- Source code (C++ core + Python bindings)
- Documentation and API reference
- Example usage and tutorials
- Dataset links and benchmarks
- Installation instructions
- Citation information

**Placeholder:** [https://github.com/samuelsoutullo/alice-lri](https://github.com/samuelsoutullo/alice-lri)

## Citation Format

```bibtex
@article{soutullo2025alice,
  title={A General Method for Lossless LiDAR Range Image Generation via Automatic Sensor Parameter Estimation},
  author={Soutullo, Samuel and Cardama Santiago, Francisco Javier},
  journal={Journal of Field Robotics (under review)},
  year={2025}
}
```

---

**Last Updated:** November 2025  
**Content Owner:** Samuel Soutullo  
**Review Status:** Ready for publication
