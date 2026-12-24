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
### 📅 2026-12-24 — Daily Computer Vision Radar

#### 📄 Latest arXiv Papers (YOLO / OpenCV / Object Detection)
- **[AlignDet: Adaptive Geometric Alignment for High-IoU Object Detection](http://arxiv.org/abs/2612.39426v1)** *(Published: 2026-12-23 | Yihao Yang, Shuxiao Li)*
  > High-precision object localization remains challenging for two-stage detectors: on MS COCO, a 12-epoch Cascade R-CNN baseline reaches 57.0% AP50 but only 41.4% AP75, reflecting a p...
- **[RoboGeo: Benchmarking Camera-Geometry Robustness in Multi-Camera BEV Perception](http://arxiv.org/abs/2612.38470v1)** *(Published: 2026-12-23 | Jeongtae Kim, Giyong Moon et al.)*
  > Multi-camera bird's-eye-view (BEV) perception models are commonly trained and evaluated on a fixed camera rig. However, real deployment may involve camera-mounting changes on the s...
- **[Ordering Matters: Domain Sequence Outweighs Methods Choice in Continual Object Detection](http://arxiv.org/abs/2612.37957v1)** *(Published: 2026-12-22 | Daniela Duarte, Hugo Proença)*
  > Continual learning for object detection is studied almost exclusively in the class-incremental setting, while deployment usually fixes the set of categories and varies the acquisit...

#### 💻 Active & Trending GitHub Repositories (Last 7 Days)
- **[opencv/opencv](https://github.com/opencv/opencv)** — ⭐ `92,159` | `C++`
  > Open Source Computer Vision Library
- **[roboflow/supervision](https://github.com/roboflow/supervision)** — ⭐ `52,290` | `Python`
  > We write your reusable computer vision tools. 💜
- **[spmallick/learnopencv](https://github.com/spmallick/learnopencv)** — ⭐ `23,294` | `Jupyter Notebook`
  > Learn OpenCV  : C++ and Python Examples
<!-- CV_DIGEST:END -->

---

## 📚 Full Archive
See all previous daily digests in [daily_cv_digest.md](./daily_cv_digest.md).
