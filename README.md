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
### 📅 2026-12-12 — Daily Computer Vision Radar

#### 📄 Latest arXiv Papers (YOLO / OpenCV / Object Detection)
- **[Preserving Open-Vocabulary Semantics in Binary Head One-Stage Detectors](http://arxiv.org/abs/2612.16873v1)** *(Published: 2026-12-10 | Baichen Fan, Chongxi Meng et al.)*
  > Open-vocabulary object detection (OVOD) recognizes objects beyond a fixed training vocabulary, a capability valuable for embodied agents, mobile robots, and other edge perception s...
- **[FlyRouter: Measured Fly Motion Circuits as Routing Priors for Video Object Detection](http://arxiv.org/abs/2612.16211v1)** *(Published: 2026-12-10 | Abhineet Kumar Pandey, Ming-Ching Chang)*
  > High-resolution video detectors spend most of their computation where nothing new happens, so deciding where to compute is itself a perception problem. The fly visual system faces...
- **[RECON: A Recover-and-Convert Network for RGBT Tiny Object Detection](http://arxiv.org/abs/2612.16106v1)** *(Published: 2026-12-10 | Peiran Peng, Zhenghao Hu et al.)*
  > Round-the-clock wide-area surveillance often requires detecting targets only a few pixels wide under varying illumination, motivating paired visible--thermal (RGBT) sensing. On a s...

#### 💻 Active & Trending GitHub Repositories (Last 7 Days)
- **[opencv/opencv](https://github.com/opencv/opencv)** — ⭐ `91,988` | `C++`
  > Open Source Computer Vision Library
- **[roboflow/supervision](https://github.com/roboflow/supervision)** — ⭐ `52,026` | `Python`
  > We write your reusable computer vision tools. 💜
- **[spmallick/learnopencv](https://github.com/spmallick/learnopencv)** — ⭐ `23,285` | `Jupyter Notebook`
  > Learn OpenCV  : C++ and Python Examples
<!-- CV_DIGEST:END -->

---

## 📚 Full Archive
See all previous daily digests in [daily_cv_digest.md](./daily_cv_digest.md).
