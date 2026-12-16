# 📡 Daily CV Radar

An automated GitHub Actions pipeline that curates the latest **Computer Vision, YOLO, and OpenCV** research papers from [arXiv](https://arxiv.org/) and active open-source repositories from GitHub every day.

## ⚙️ How It Works
- **Automation:** Scheduled via GitHub Actions (`cron` at 09:00 TRT / 06:00 UTC daily) with manual trigger support (`workflow_dispatch`).
- **Data Sources:** Queries the official arXiv Atom API (`cs.CV`) and GitHub Search REST API.
- **Zero External Dependencies:** Written purely with Python's standard library (`urllib`, `xml.etree.ElementTree`, `json`) for fast and reliable CI runs.
- **Dynamic Docs & Archiving:** Updates the latest digest right below in `README.md` and preserves daily history in [`daily_cv_digest.md`](./daily_cv_digest.md).

---

## 🗞️ Latest Digest

<!-- CV_DIGEST:START -->
### 📅 2026-12-16 — Daily Computer Vision Radar

#### 📄 Latest arXiv Papers (YOLO / OpenCV / Object Detection)
- **[YOLOEZ: A Graphical Interface for Data Labeling, Training, and Inference with YOLO](http://arxiv.org/abs/2612.22727v1)** *(Published: 2026-12-14 | Michael Holm, Guang Lin)*
  > YOLOEZ is an open-source, cross-platform desktop application that provides a complete, no-code pipeline for developing and deploying YOLO11 (You Only Look Once) computer vision mod...
- **[Robustness and Out-of-Distribution Generalization in Object Detection and Instance Segmentation Models](http://arxiv.org/abs/2612.22626v1)** *(Published: 2026-12-14 | Johannes Theodoridis, Johannes Maucher et al.)*
  > In this work, we contribute a comprehensive and standardized comparison of deep learning methods for object detection and instance segmentation with a focus on model robustness and...
- **[Aligning Box Coordinates with Geometry for Generative Oriented Object Detection](http://arxiv.org/abs/2612.21767v1)** *(Published: 2026-12-14 | Chengfeng Liu, Haoran Zhu et al.)*
  > Recent studies have explored new generative formulations of object detection based on diffusion or Flow Matching (FM), offering notable flexibility during inference. However, when...

#### 💻 Active & Trending GitHub Repositories (Last 7 Days)
- **[opencv/opencv](https://github.com/opencv/opencv)** — ⭐ `92,061` | `C++`
  > Open Source Computer Vision Library
- **[roboflow/supervision](https://github.com/roboflow/supervision)** — ⭐ `52,052` | `Python`
  > We write your reusable computer vision tools. 💜
- **[spmallick/learnopencv](https://github.com/spmallick/learnopencv)** — ⭐ `23,288` | `Jupyter Notebook`
  > Learn OpenCV  : C++ and Python Examples
<!-- CV_DIGEST:END -->

---

## 📚 Full Archive
See all previous daily digests in [daily_cv_digest.md](./daily_cv_digest.md).
