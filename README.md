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
### 📅 2026-12-23 — Daily Computer Vision Radar

#### 📄 Latest arXiv Papers (YOLO / OpenCV / Object Detection)
- **[FAQC-DETR:Foreground Prior-Guided Asymmetric Query Competition for Maritime Small Object Detection](http://arxiv.org/abs/2612.36696v1)** *(Published: 2026-12-22 | Chenfei Hou, Hui Xu et al.)*
  > In maritime search and rescue, background pruning reduces computation but risks missing small objects. Spatial weighting mitigates this risk by focusing on potential objects while...
- **[FoVDet3D: Multi-Camera 3D Object Detection from UAVs without a Fixed 3D Output Region](http://arxiv.org/abs/2612.36624v1)** *(Published: 2026-12-22 | Sungjun Shin)*
  > In oblique aerial images, vehicles can remain visible well beyond the boundaries of a detector's 3D output region. We present FoVDet3D, a multi-camera detector for unmanned aerial...
- **[ManiOOV: Dual-Sided Manifold Learning for Few-Shot Out-of-Vocabulary Object Detection](http://arxiv.org/abs/2612.36264v1)** *(Published: 2026-12-22 | Chenghao Huang, Binyi Su et al.)*
  > Few-shot out-of-vocabulary object detection (FOOV) aims to recognize in-vocabulary (IV) objects with limited annotations while rejecting objects beyond a predefined vocabulary. How...

#### 💻 Active & Trending GitHub Repositories (Last 7 Days)
- **[opencv/opencv](https://github.com/opencv/opencv)** — ⭐ `92,147` | `C++`
  > Open Source Computer Vision Library
- **[roboflow/supervision](https://github.com/roboflow/supervision)** — ⭐ `52,274` | `Python`
  > We write your reusable computer vision tools. 💜
- **[spmallick/learnopencv](https://github.com/spmallick/learnopencv)** — ⭐ `23,292` | `Jupyter Notebook`
  > Learn OpenCV  : C++ and Python Examples
<!-- CV_DIGEST:END -->

---

## 📚 Full Archive
See all previous daily digests in [daily_cv_digest.md](./daily_cv_digest.md).
