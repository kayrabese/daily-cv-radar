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
- **[Stronger Together, Robust Apart? Rethinking Modality Robustness in Multimodal Object Detection](http://arxiv.org/abs/2612.24651v1)** *(Published: 2026-12-15 | Maoxun Yuan, Qihao Xu et al.)*
  > RGB-infrared object detection exploits complementary visual and thermal information, yet multimodal joint training may compromise the robustness of individual modalities. In this p...
- **[Frequency-Aware Spatial Alignment for Oriented Object Detection in Remote Sensing Images](http://arxiv.org/abs/2612.24041v1)** *(Published: 2026-12-15 | Changyu Gu, Ying Fu et al.)*
  > Feature Pyramid Networks (FPNs) are widely used for multi-scale oriented object detection in remote sensing images. In the top-down pathway of FPN, deep semantic features are upsam...
- **[Enhancing Trust in Automated Banking: An Explainable Deep Learning Approach to Forged Cheque Signature Verification](http://arxiv.org/abs/2612.23970v1)** *(Published: 2026-12-15 | Gopinath Behera, Vadlamani Ravi)*
  > Signature verification on cheques is still central to how banks confirm a transaction is legitimate. Despite the rise of digital payments, cheques remain common, especially among c...

#### 💻 Active & Trending GitHub Repositories (Last 7 Days)
- **[opencv/opencv](https://github.com/opencv/opencv)** — ⭐ `92,063` | `C++`
  > Open Source Computer Vision Library
- **[roboflow/supervision](https://github.com/roboflow/supervision)** — ⭐ `52,057` | `Python`
  > We write your reusable computer vision tools. 💜
- **[spmallick/learnopencv](https://github.com/spmallick/learnopencv)** — ⭐ `23,289` | `Jupyter Notebook`
  > Learn OpenCV  : C++ and Python Examples
<!-- CV_DIGEST:END -->

---

## 📚 Full Archive
See all previous daily digests in [daily_cv_digest.md](./daily_cv_digest.md).
