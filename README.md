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
### 📅 2026-12-17 — Daily Computer Vision Radar

#### 📄 Latest arXiv Papers (YOLO / OpenCV / Object Detection)
- **[PGFDet: Native Polar-Domain Geometric Fusion for Underwater RGB-Sonar Object Detection](http://arxiv.org/abs/2612.26023v1)** *(Published: 2026-12-16 | Yi Xu, Ruichao Hou et al.)*
  > Exploiting complementary optical and acoustic cues from RGB cameras and forward-looking sonar is important for underwater object detection in complex marine environments. However,...
- **[Multi-Expert Anatomy-Guided Negotiation (MEAG) for Object Detection in Fetal Echocardiography](http://arxiv.org/abs/2612.25942v1)** *(Published: 2026-12-16 | Yuyuan Bao, Camilla Fazi et al.)*
  > Fetal echocardiographic object detection is challenging because cardiac structures vary in size, and smaller structures often exhibit low contrast, ambiguous boundaries, and dense...
- **[Difference-Guided Gating Method for High-Fidelity Fetal Heart Ultrasound Object Detection](http://arxiv.org/abs/2612.25908v1)** *(Published: 2026-12-16 | Wenda Qi, MingYam Yeung et al.)*
  > In fetal echocardiography, cardiac anatomical structures exhibit unique, subtle morphological features that are challenging to detect. To address this issue, we developed DGM (Diff...

#### 💻 Active & Trending GitHub Repositories (Last 7 Days)
- **[opencv/opencv](https://github.com/opencv/opencv)** — ⭐ `92,076` | `C++`
  > Open Source Computer Vision Library
- **[roboflow/supervision](https://github.com/roboflow/supervision)** — ⭐ `52,073` | `Python`
  > We write your reusable computer vision tools. 💜
- **[spmallick/learnopencv](https://github.com/spmallick/learnopencv)** — ⭐ `23,289` | `Jupyter Notebook`
  > Learn OpenCV  : C++ and Python Examples
<!-- CV_DIGEST:END -->

---

## 📚 Full Archive
See all previous daily digests in [daily_cv_digest.md](./daily_cv_digest.md).
