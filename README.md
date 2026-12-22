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
### 📅 2026-12-22 — Daily Computer Vision Radar

#### 📄 Latest arXiv Papers (YOLO / OpenCV / Object Detection)
- **[Each Camera Teaches the Other: Cross-Sensor Feature Prediction for Semi-Supervised Visible-Infrared Perception](http://arxiv.org/abs/2612.34564v1)** *(Published: 2026-12-21 | Prashant Pandey)*
  > Labeling paired visible and infrared images is slow and costly. Semi-supervised learning eases this burden, yet current frameworks learn from unlabeled pairs only through task pred...
- **[MLLM-guided Visible-Event Moving Object Detection with Motion-Discriminative Learning](http://arxiv.org/abs/2612.34218v1)** *(Published: 2026-12-21 | Qianjun Zhang, Jie Liao et al.)*
  > Compared with conventional object detection, moving object detection (MOD) requires distinguishing moving targets from stationary objects, which often appear as confusing distracto...
- **[SlidingPillar: Sliding-Window Attention in the BEV Transformer of PillarDETR for Real-Time 3D Object Detection](http://arxiv.org/abs/2612.34213v1)** *(Published: 2026-12-21 | Smit Kadvani, Shriya Gumber et al.)*
  > An object query in a LiDAR detector has an estimated position. How much does it gain by reading features far from that position? We test this question in a reimplementation of Pil-...

#### 💻 Active & Trending GitHub Repositories (Last 7 Days)
- **[opencv/opencv](https://github.com/opencv/opencv)** — ⭐ `92,137` | `C++`
  > Open Source Computer Vision Library
- **[roboflow/supervision](https://github.com/roboflow/supervision)** — ⭐ `52,243` | `Python`
  > We write your reusable computer vision tools. 💜
- **[spmallick/learnopencv](https://github.com/spmallick/learnopencv)** — ⭐ `23,293` | `Jupyter Notebook`
  > Learn OpenCV  : C++ and Python Examples
<!-- CV_DIGEST:END -->

---

## 📚 Full Archive
See all previous daily digests in [daily_cv_digest.md](./daily_cv_digest.md).
