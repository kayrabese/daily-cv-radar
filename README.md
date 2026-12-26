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
### 📅 2026-12-26 — Daily Computer Vision Radar

#### 📄 Latest arXiv Papers (YOLO / OpenCV / Object Detection)
- **[$S^2$-POEM: Spiking Sparse Networks with Polarity-Encoded Motion Learning for Event-Based Small Object Detection](http://arxiv.org/abs/2612.41171v1)** *(Published: 2026-12-24 | Rongsheng Xie, Shiman He et al.)*
  > Event-based small object detection (EVSOD) is crucial for scenarios involving high-speed motion and complex backgrounds, such as anti-UAV applications. Since small objects lack app...
- **[Physics-Guided Parameter-Efficient Visible-to-Infrared Image Translation with Dual Inference Calibration](http://arxiv.org/abs/2612.41124v1)** *(Published: 2026-12-24 | Jingqi Hou, Yongjian Deng)*
  > Adapting a large RGB-to-infrared generator to multiple domains can duplicate model weights, while differences in image brightness can obscure errors in scene structure. We introduc...
- **[Reference-guided Video Camouflaged Object Detection](http://arxiv.org/abs/2612.40792v1)** *(Published: 2026-12-24 | Xin Zhang, Keren Fu et al.)*
  > Video camouflaged object detection (VCOD) is severely challenged by the extreme similarity between targets and background, where existing methods relying solely on appearance and m...

#### 💻 Active & Trending GitHub Repositories (Last 7 Days)
- **[opencv/opencv](https://github.com/opencv/opencv)** — ⭐ `92,194` | `C++`
  > Open Source Computer Vision Library
- **[roboflow/supervision](https://github.com/roboflow/supervision)** — ⭐ `52,318` | `Python`
  > We write your reusable computer vision tools. 💜
- **[spmallick/learnopencv](https://github.com/spmallick/learnopencv)** — ⭐ `23,294` | `Jupyter Notebook`
  > Learn OpenCV  : C++ and Python Examples
<!-- CV_DIGEST:END -->

---

## 📚 Full Archive
See all previous daily digests in [daily_cv_digest.md](./daily_cv_digest.md).
