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
### 📅 2026-12-19 — Daily Computer Vision Radar

#### 📄 Latest arXiv Papers (YOLO / OpenCV / Object Detection)
- **[SGNet: A Scan-then-Gaze Network for Efficient Moving Object Detection in Satellite Videos](http://arxiv.org/abs/2612.28988v1)** *(Published: 2026-12-17 | Hongge Li, Qiang Ling et al.)*
  > Moving object detection (MOD) in satellite videos is a challenging task due to small target sizes, large-scale scenes, and complex background clutter. Motion cues in videos can oft...
- **[Region-of-Interest Warping for Efficient Semantic Segmentation of Driving Scenes](http://arxiv.org/abs/2612.28637v1)** *(Published: 2026-12-17 | Timo Bartels, Danish Nazir et al.)*
  > A deep neural network (DNN) for semantic segmentation classifies each pixel of an input image. Typically, this is done by convolutional neural networks or transformers, which assig...
- **[Objectness-Guided Adaptive Patch Tokenization for Efficient 3D Object Detection and Tracking](http://arxiv.org/abs/2612.28607v1)** *(Published: 2026-12-17 | Theo Zimmermann, Markus Käppeler et al.)*
  > Fast and accurate 3D object detection and tracking are essential for autonomous driving. Recent camera-based methods benefit from large pretrained vision transformers (ViTs) and hi...

#### 💻 Active & Trending GitHub Repositories (Last 7 Days)
- **[opencv/opencv](https://github.com/opencv/opencv)** — ⭐ `92,103` | `C++`
  > Open Source Computer Vision Library
- **[roboflow/supervision](https://github.com/roboflow/supervision)** — ⭐ `52,151` | `Python`
  > We write your reusable computer vision tools. 💜
- **[spmallick/learnopencv](https://github.com/spmallick/learnopencv)** — ⭐ `23,289` | `Jupyter Notebook`
  > Learn OpenCV  : C++ and Python Examples
<!-- CV_DIGEST:END -->

---

## 📚 Full Archive
See all previous daily digests in [daily_cv_digest.md](./daily_cv_digest.md).
