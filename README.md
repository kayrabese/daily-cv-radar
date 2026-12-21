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
### 📅 2026-12-21 — Daily Computer Vision Radar

#### 📄 Latest arXiv Papers (YOLO / OpenCV / Object Detection)
- **[Trajectory-Aware Universal Adversarial Attack against Query-Based Multi-Object Tracking](http://arxiv.org/abs/2612.30853v1)** *(Published: 2026-12-18 | Yifan Hu, Ziqi Zhou et al.)*
  > Query-based multi-object tracking (MOT) integrates object detection and trajectory association into a unified framework. Its query propagation mechanism improves temporal modeling...
- **[Controllable Synthetic Data for Data-Efficient Object Detection](http://arxiv.org/abs/2612.30551v1)** *(Published: 2026-12-18 | Jose R. Peña-Seco, Jonay Suárez-Ramírez et al.)*
  > The performance of object detectors depends on the availability and diversity of representative training data, which are difficult to obtain in complex real-world environments, esp...
- **[Revisiting Point Cloud Representations Across Heterogeneous Sensors](http://arxiv.org/abs/2612.30305v1)** *(Published: 2026-12-18 | Laurenz Reichardt, Mario Speckert et al.)*
  > This work empirically investigates point cloud data representations and fundamental learned operators for deep learning based 3D object detection across four sensor types: stereo c...

#### 💻 Active & Trending GitHub Repositories (Last 7 Days)
- **[opencv/opencv](https://github.com/opencv/opencv)** — ⭐ `92,127` | `C++`
  > Open Source Computer Vision Library
- **[roboflow/supervision](https://github.com/roboflow/supervision)** — ⭐ `52,220` | `Python`
  > We write your reusable computer vision tools. 💜
- **[spmallick/learnopencv](https://github.com/spmallick/learnopencv)** — ⭐ `23,293` | `Jupyter Notebook`
  > Learn OpenCV  : C++ and Python Examples
<!-- CV_DIGEST:END -->

---

## 📚 Full Archive
See all previous daily digests in [daily_cv_digest.md](./daily_cv_digest.md).
