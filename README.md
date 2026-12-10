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
### 📅 2026-12-11 — Daily Computer Vision Radar

#### 📄 Latest arXiv Papers (YOLO / OpenCV / Object Detection)
- **[An Adaptive Multi-Agent Framework for Decentralized Bounding-Box Fusion in Object Detection](http://arxiv.org/abs/2612.15425v1)** *(Published: 2026-12-09 | Alaa Daoud, Hiba Alqasir et al.)*
  > Object detection is a fundamental task in computer vision, with applications in autonomous driving, surveillance, and other perception-based systems. Object detectors generate nume...
- **[Unleashing SNNs for Object Detection with Time-Modulated Neuron and Dual-Stream Spiking Attention](http://arxiv.org/abs/2612.14713v1)** *(Published: 2026-12-09 | Jianshu Zhang, Yuji Ren et al.)*
  > Brain-inspired Spiking Neural Networks (SNNs) offer remarkable energy efficiency but still lag behind Artificial Neural Networks (ANNs) in fundamental tasks like object detection,...
- **[SRCE: Sensor-Relative Context Encoding for Ultra-Sparse LiDAR Object Detection](http://arxiv.org/abs/2612.14576v1)** *(Published: 2026-12-09 | Xin Zhao, Kun Jiang et al.)*
  > Reliable detection of distant obstacles is essential for autonomous driving, as it enables timely hazard assessment and motion planning. However, limited spatial sampling at long r...

#### 💻 Active & Trending GitHub Repositories (Last 7 Days)
- **[opencv/opencv](https://github.com/opencv/opencv)** — ⭐ `91,977` | `C++`
  > Open Source Computer Vision Library
- **[roboflow/supervision](https://github.com/roboflow/supervision)** — ⭐ `51,994` | `Python`
  > We write your reusable computer vision tools. 💜
- **[spmallick/learnopencv](https://github.com/spmallick/learnopencv)** — ⭐ `23,283` | `Jupyter Notebook`
  > Learn OpenCV  : C++ and Python Examples
<!-- CV_DIGEST:END -->

---

## 📚 Full Archive
See all previous daily digests in [daily_cv_digest.md](./daily_cv_digest.md).
