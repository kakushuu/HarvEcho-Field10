<div align="center">

# 🌾 HarvEcho-Field10

**面向联合收割机实时作业工况识别的大规模田间声学公开基准数据集**

[![Release](https://img.shields.io/badge/Release-v1.0.0-2E6F95?style=flat-square&logo=github)](https://github.com/kakushuu/HarvEcho-Field10/releases/tag/v1.0.0)
[![Clips](https://img.shields.io/badge/%E9%9F%B3%E9%A2%91%E7%89%87%E6%AE%B5-56%2C897%20(47.41%20h)-2A9D8F?style=flat-square)](#数据集构成与采集域互斥划分)
[![Audio](https://img.shields.io/badge/%E9%9F%B3%E9%A2%91%E6%A0%BC%E5%BC%8F-16%20kHz%20%C2%B7%2016--bit%20PCM%20%E5%8D%95%E5%A3%B0%E9%81%93-D9822B?style=flat-square)](#下载与完整性校验)
[![Groups](https://img.shields.io/badge/%E5%88%92%E5%88%86-11%20%E4%B8%AA%E4%BA%92%E6%96%A5%E9%87%87%E9%9B%86%E7%BB%84%20(212%20%E6%AE%B5%E5%BD%95%E9%9F%B3)-C84B31?style=flat-square)](#数据集构成与采集域互斥划分)
[![Regions](https://img.shields.io/badge/%E9%87%87%E9%9B%86%E5%8C%BA%E5%9F%9F-%E5%86%85%E8%92%99%E5%8F%A4%20%C2%B7%20%E5%AE%81%E5%A4%8F%20%C2%B7%20%E9%99%95%E8%A5%BF-5B6C8F?style=flat-square)](#田间采集部署与主要机械发声部位)
[![Source Paper](https://img.shields.io/badge/%E6%BA%90%E9%87%87%E9%9B%86%E8%AE%BA%E6%96%87-10.1007%2Fs10707--026--00586--y-1F5B7A?style=flat-square)](https://doi.org/10.1007/s10707-026-00586-y)

[English](README.md) | **简体中文** | [📦 下载 v1.0.0 音频分片](https://github.com/kakushuu/HarvEcho-Field10/releases/tag/v1.0.0) | [⚡ 快速加载示例](examples/quickstart_load.py)

<br>

<img src="assets/field_acquisition_overview.png" alt="HarvEcho-Field10 田间联合收割机声学采集装置、主要发声部位与三省区采集覆盖图" width="100%">

*田间联合收割机实景、驾驶室顶部单麦克风拾音点、主要机械发声部位（割台喂入链轮、底盘传动皮带轮、发动机与脱粒滚筒、粮箱与卸粮搅龙）及中国北方三省区（内蒙古、宁夏、陕西）采集覆盖范围。*

</div>

---

## 数据集简介

**HarvEcho-Field10** 是一个面向真实农田作业环境的单麦克风声学公开基准，用于在**不依赖车载 CAN 总线/遥测与 GNSS 轨迹**的条件下，实时识别联合收割机的 **10 类细粒度运行工况**（可归并为 **4 大机械工况组** `G0`–`G3`）。

- **规模与原始保真**：共包含 **56,897** 段无重叠 **3 秒** 音频片段（总时长 **47.41 小时**），格式统一为 **16 kHz、16-bit 有符号 PCM 单声道 WAV**（每段 `48,000` 采样点；全部 12 个 `.tar.gz` 压缩分片共计 **4.65 GiB / 4.99 GB**），底层 PCM 采样值未经有损压缩或修改。
- **严格的采集域互斥划分**：来自中国北方**内蒙古、宁夏、陕西**三省区的 **11 个独立采集组**与 **212 段连续田间录音**。`Fit / Cal / Val / Test` 四个集合在采集组和源录音两个层级上均 **100% 互斥**，且**全部 11 个采集组均完整包含全部 10 类工况（10/10）**。
- **原生支持因果时序建模**：每条样本均提供匿名化的 `(recording_id, offset_seconds)` 相对时间索引，可直接无泄漏地回溯多尺度因果历史窗口（如 9 s、15 s、45 s），并精确标记不连续的时间断层。
- **端到端可复现校验**：所有 12 个压缩分片及全部 56,897 段 WAV 底层 PCM 采样均提供 SHA-256 校验值，配合零第三方依赖的 `verify_dataset.py` 一键验证。

---

## 田间采集部署与主要机械发声部位

在真实复杂田间作业中，安装于驾驶室顶部的单个外部拾音器同步采集整机多耦合旋转与作物撞击声场（见顶部总览图）：

| 关键部位 | 主导声学频带 | 物理发声机制与工况判别意义 |
| :--- | :---: | :--- |
| **① 驾驶室顶部拾音器** | 全频带 (`0–8 kHz`) | 单通道 `16 kHz / 16-bit` 拾音，无需侵入发动机舱布线即可跨车型复用 |
| **② 割台链轮与喂入传动** | `1–4 kHz` | 秸秆切割、链条啮合与作物喂入撞击，是区分**满载收获 (`C3`)** 与**空载收获 (`C0–C2`)** 的核心频带 |
| **③ 底盘传动皮带轮系** | `0–1 kHz` | 行走牵引载荷、换挡/倒车传动与皮带载荷变化，反映**转移行驶工况 (`C4–C6`)** |
| **发动机、脱粒滚筒与清选风机** | `0–2.5 kHz` | 连续谐波与宽带机械噪声，清晰区分**作业运转**、**怠速等待 (`C8`)** 与**熄火等待 (`C7`)** |
| **粮箱与卸粮搅龙** | `0–1 kHz` | 低频搅龙驱动与籽粒流动调制声，构成**卸粮工况 (`C9`)** 的关键声学特征 |

> **跨采集域挑战**：不同批次与地区间存在麦克风安装偏差、地面反射、风噪与作物密度差异，使得声谱斜率与通道增益发生显著漂移，这正是本数据集设置严格采集组互斥划分（`Val` / `Test` 均为未见采集域）的原因。

---

## 数据集构成与采集域互斥划分

<div align="center">
<img src="assets/dataset_composition_splits.png" alt="HarvEcho-Field10 十类工况样本分布与十一个互斥采集组构成" width="100%">
</div>

### 固定四集合划分协议

| 划分 | 片段数 | 时长 | 采集组数 | 源录音数 | 类别覆盖 | 分片数 | 基准用途 |
| :--- | ---: | ---: | ---: | ---: | :---: | :---: | :--- |
| **Fit** | 30,610 | 25.51 h | 6 (`fit-a01`–`fit-a06`) | 119 | 10 / 10 | 6 | 模型训练与工况转移先验估计 |
| **Cal** | 4,751 | 3.96 h | 1 (`cal-a01`) | 14 | 10 / 10 | 1 | 模型检查点选择与温度校准 |
| **Val** | 10,260 | 8.55 h | 2 (`val-a01`–`val-a02`) | 39 | 10 / 10 | 2 | 模型结构与超参数验证 |
| **Test** | 11,276 | 9.40 h | 2 (`test-a01`–`test-a02`) | 40 | 10 / 10 | 3 | 锁定最终测试评估（完全未见采集域） |
| **合计** | **56,897** | **47.41 h** | **11** | **212** | **10 / 10** | **12** | **采集组与源录音零重叠** |

*标签来源于源采集任务的同步多模态标注；所有 3 秒音频窗口均取自连续单一标签区间，已剔除不足 3 秒的尾段及源分类体系中的第 11 类。*

### 十类工况分类体系与各划分样本数

| 四大机械工况组 | ID | 编码 | 中文工况名称 | English Regime | Fit | Cal | Val | Test | 合计 | 占比 |
| :--- | :---: | :---: | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **G0：空载收获** | `0` | `C0` | 空载收获倒车 | Reverse empty harvesting | 2,582 | 230 | 844 | 879 | **4,535** | 7.97% |
| *(15.20% · 8,647 段)* | `1` | `C1` | 空载收获直行 | Straight empty harvesting | 949 | 57 | 274 | 429 | **1,709** | 3.00% |
| | `2` | `C2` | 空载收获转弯 | Turning empty harvesting | 1,261 | 174 | 478 | 490 | **2,403** | 4.22% |
| **G1：满载收获** *(42.37%)* | `3` | `C3` | 满载收获 | Full-load harvesting | 13,302 | 2,151 | 3,942 | 4,710 | **24,105** | 42.37% |
| **G2：田间/道路转移** | `4` | `C4` | 转移倒车 | Reverse transfer | 888 | 188 | 215 | 313 | **1,604** | 2.82% |
| *(8.98% · 5,108 段)* | `5` | `C5` | 转移直行 | Straight transfer | 1,307 | 292 | 531 | 509 | **2,639** | 4.64% |
| | `6` | `C6` | 转移转弯 | Turning transfer | 427 | 131 | 112 | 195 | **865** | 1.52% |
| **G3：停驻与卸粮** | `7` | `C7` | 熄火等待 | Engine-off waiting | 4,833 | 646 | 1,888 | 1,816 | **9,183** | 16.14% |
| *(33.46% · 19,037 段)* | `8` | `C8` | 怠速等待 | Idling waiting | 3,699 | 762 | 1,698 | 1,637 | **7,796** | 13.70% |
| | `9` | `C9` | 卸粮 | Unloading | 1,362 | 120 | 278 | 298 | **2,058** | 3.62% |

---

## 声学特征与时序动力学展示

### 1. 十类工况时域包络、波形细节与功率谱密度（`C0`–`C9`）

<div align="center">
<img src="assets/acoustic_signatures_10classes.png" alt="十类工况的 3 秒 RMS 包络、20 毫秒局部波形与 0-4 kHz 功率谱密度对比" width="94%">
</div>

- **满载收获 (`C3`)** 与 **卸粮 (`C9`)** 表现为高能量、平稳宽带声学包络；**转移类工况 (`C4–C6`)** 与 **熄火等待 (`C7`)** 呈现明显的间歇冲激与低基线能量特征。
- 同一大组内部的方向机动子类（如 `G0` 内的 `C0/C1/C2` 及 `G2` 内的 `C4/C5/C6`）在单个 3 秒瞬时谱上高度重叠，仅靠单窗声学难以完全区分，需要引入因果时序上下文。

### 2. 工况转移语法、持续时间分布与跨采集组能量漂移

<div align="center">
<img src="assets/temporal_dynamics_domain_shift.png" alt="经验状态转移矩阵、连续工况持续时间分布与跨采集组能量漂移" width="100%">
</div>

- **强物理转移规律 (a)**：农机作业存在高度结构化的状态衔接——例如 `C1`（空载收获直行）在状态切换时有 62% 概率进入 `C3`（满载收获），`C9`（卸粮）切换时有 48% 概率回到 `C8`（怠速等待）。
- **多尺度持续时间 (b)**：地头机动与短时转向（`C0–C2`、`C4–C6`）多集中在 **3–12 秒**，而持续收获与停驻/卸粮（`C3`、`C7–C9`）可持续 **15–45 秒以上**。
- **跨组能量漂移 (c)**：不同采集组间声学通道增益与谱能量存在显著波动（如 `Val-1`/`Val-2` 中 `C9` 与 `C8` 的能量间隔明显收窄），体现出真实田间跨域迁移难度。

---

## 下载与完整性校验

全部 **56,897** 段原始 WAV 音频已打包发布于 [**Release `v1.0.0`**](https://github.com/kakushuu/HarvEcho-Field10/releases/tag/v1.0.0) 的 **12 个 `.tar.gz` 分片**中（共计 **4.65 GiB / 4.99 GB**），支持按划分按需下载。

### Release `v1.0.0` 分片清单

| 压缩分片文件名 | 所属划分 | 片段数 | 大小 | SHA-256（前缀） |
| :--- | :---: | ---: | ---: | :--- |
| [`harvecho-field10-fit-01.tar.gz`](https://github.com/kakushuu/HarvEcho-Field10/releases/download/v1.0.0/harvecho-field10-fit-01.tar.gz) | `fit` | 5,500 | 443.54 MiB | `c09112ca665e...` |
| [`harvecho-field10-fit-02.tar.gz`](https://github.com/kakushuu/HarvEcho-Field10/releases/download/v1.0.0/harvecho-field10-fit-02.tar.gz) | `fit` | 5,500 | 477.33 MiB | `027384e411cc...` |
| [`harvecho-field10-fit-03.tar.gz`](https://github.com/kakushuu/HarvEcho-Field10/releases/download/v1.0.0/harvecho-field10-fit-03.tar.gz) | `fit` | 5,500 | 457.67 MiB | `b4c52398b446...` |
| [`harvecho-field10-fit-04.tar.gz`](https://github.com/kakushuu/HarvEcho-Field10/releases/download/v1.0.0/harvecho-field10-fit-04.tar.gz) | `fit` | 5,500 | 475.87 MiB | `5c47a8ee78b6...` |
| [`harvecho-field10-fit-05.tar.gz`](https://github.com/kakushuu/HarvEcho-Field10/releases/download/v1.0.0/harvecho-field10-fit-05.tar.gz) | `fit` | 5,500 | 468.92 MiB | `e90f9485bc73...` |
| [`harvecho-field10-fit-06.tar.gz`](https://github.com/kakushuu/HarvEcho-Field10/releases/download/v1.0.0/harvecho-field10-fit-06.tar.gz) | `fit` | 3,110 | 251.07 MiB | `8272787acd7f...` |
| [`harvecho-field10-cal-01.tar.gz`](https://github.com/kakushuu/HarvEcho-Field10/releases/download/v1.0.0/harvecho-field10-cal-01.tar.gz) | `cal` | 4,751 | 398.36 MiB | `bcada8a1a38c...` |
| [`harvecho-field10-val-01.tar.gz`](https://github.com/kakushuu/HarvEcho-Field10/releases/download/v1.0.0/harvecho-field10-val-01.tar.gz) | `val` | 5,500 | 442.21 MiB | `04309a908baf...` |
| [`harvecho-field10-val-02.tar.gz`](https://github.com/kakushuu/HarvEcho-Field10/releases/download/v1.0.0/harvecho-field10-val-02.tar.gz) | `val` | 4,760 | 400.89 MiB | `82b434f20a23...` |
| [`harvecho-field10-test-01.tar.gz`](https://github.com/kakushuu/HarvEcho-Field10/releases/download/v1.0.0/harvecho-field10-test-01.tar.gz) | `test` | 5,500 | 455.54 MiB | `11ab2ad3f5ab...` |
| [`harvecho-field10-test-02.tar.gz`](https://github.com/kakushuu/HarvEcho-Field10/releases/download/v1.0.0/harvecho-field10-test-02.tar.gz) | `test` | 5,500 | 465.09 MiB | `04d0ad624893...` |
| [`harvecho-field10-test-03.tar.gz`](https://github.com/kakushuu/HarvEcho-Field10/releases/download/v1.0.0/harvecho-field10-test-03.tar.gz) | `test` | 276 | 22.99 MiB | `2166c62e09e7...` |

*(完整 64 位 SHA-256 摘要见 [`release-index.json`](release-index.json)。)*

### 一键下载、校验与解压

```bash
# 1. 克隆元数据与校验脚本
git clone https://github.com/kakushuu/HarvEcho-Field10.git
cd HarvEcho-Field10

# 2. 下载 v1.0.0 全部分片（也可加 --pattern 'harvecho-field10-cal-*' 仅下载单个划分）
mkdir -p downloads
gh release download v1.0.0 --repo kakushuu/HarvEcho-Field10 --dir downloads

# 3. 校验压缩包 SHA-256、WAV 音频参数（16 kHz / 16-bit / 单声道 / 48,000 帧）及逐条 PCM 哈希
#    （仅需 Python 3.10+ 标准库；去掉 --split 参数可校验全部 56,897 条样本）
python3 verify_dataset.py --split cal --archives downloads

# 4. 将校验通过的分片解压到同一目录，目录结构将与 manifest.csv 的 audio_path 一一对应
mkdir -p data
for f in downloads/harvecho-field10-*.tar.gz; do tar -xzf "$f" -C data; done
```

---

## 因果时序索引与快速加载示例

请使用 `(recording_id, offset_seconds)` 构建严格的因果历史窗口：

- 对于当前位于 `(recording_id, t)` 的音频片段，回溯第 `k` 步历史时查询同一录音内的 `(recording_id, t - 3*k)`。
- 若对应时间偏移不存在（位于录音起点或发生非连续跳变，例如 `0 s → 4 s`），请将其标记为掩码缺口（gap），切勿跨录音拼接。
- 每条公开录音的首个发布片段均已重映射为 `offset_seconds = 0`。

仓库内置了即插即用的示例脚本 [`examples/quickstart_load.py`](examples/quickstart_load.py)：

```bash
# 仅基于 manifest.csv 演示划分统计与 15 秒因果历史窗口构建（无需预先下载 WAV）
python3 examples/quickstart_load.py --split test --history 5

# 若已解压音频分片，可直接读取 16 kHz float32 波形数组
python3 examples/quickstart_load.py --split cal --audio-root ./data --history 5
```

---

## 锁定测试集基准参考结果

以下为固定 `Fit / Cal / Val / Test` 协议下，各代表性基线与 **HarvEcho** 模型在**锁定 `Test` 集**（`11,276` 段音频，2 个完全未见采集组）上的 3 种子均值 ± 标准差结果：

| 模型方法 | 因果视野 | 总体准确率 (%) | 四大组准确率 (%) | Weighted-F1 (%) | Macro-F1 (%) | mAP (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Random Forest (`90-D` 因果声学特征) | 9 s | 75.61 ± 0.14 | — | 73.62 ± 0.09 | 50.02 ± 0.27 | 56.48 ± 0.07 |
| HistGBDT (`90-D` 因果声学特征) | 9 s | 75.62 ± 0.15 | — | 73.07 ± 0.11 | 50.58 ± 0.11 | 55.61 ± 0.16 |
| PaSST-3s（声谱 Transformer） | 3 s | 79.45 ± 0.50 | 93.43 ± 0.11 | 78.65 ± 0.27 | 58.94 ± 0.23 | 61.02 ± 0.62 |
| ConvNeXt-3s（声谱卷积网络） | 3 s | 79.64 ± 0.18 | 94.01 ± 0.17 | 78.74 ± 0.19 | 60.52 ± 0.41 | 64.50 ± 0.14 |
| WPF-3s（双骨干 3 秒融合） | 3 s | 80.39 ± 0.20 | 94.17 ± 0.12 | 79.45 ± 0.17 | 61.08 ± 0.29 | 65.32 ± 0.11 |
| ConvNeXt-15s + TLCR | 15 s | 81.18 ± 0.36 | 94.61 ± 0.06 | 80.16 ± 0.31 | 62.30 ± 0.21 | 66.14 ± 0.73 |
| WPF-3s + BayesPMI-45s | 45 s | 81.70 ± 0.32 | 94.79 ± 0.06 | 80.84 ± 0.28 | **63.00 ± 0.32** | 66.89 ± 0.08 |
| **HarvEcho** *(配套论文方法)* | **15 s / 45 s** | **82.06 ± 0.24** | **94.87 ± 0.08** | **81.01 ± 0.19** | 62.92 ± 0.16 | **66.98 ± 0.60** |

<div align="center">
<img src="assets/benchmark_test_overview.png" alt="锁定测试集逐类 F1 对比与 HarvEcho 十类混淆矩阵" width="100%">
</div>

*如图所示，四大机械工况组（`G0–G3`）识别准确率已达 **94.87%**，而同组内部细微方向机动（`C1/C2` 与 `C0`、`C6` 与 `C5`）以及跨采集通道频响/噪声退化仍是值得社区进一步探索的开放挑战。*

---

## 隐私匿名化、数据来源与引用

- **匿名化与音频保真**：公开发布仅统一了 WAV 容器头与匿名文件名，未改动底层 16-bit PCM 音频采样；所有片段、采集组与录音编号均已匿名化，不包含绝对采集时间、原始文件名、视频画面或 GNSS 轨迹。
- **内容提示**：由于录音采自真实开放农田作业现场，部分停机/等待片段中可能包含少量偶发背景人声。
- **数据来源**：原始田间声学数据源自 Guo, Pan & Zhai (2026), *TIM: Trajectory-image-audio multimodal learning for agricultural machinery trajectory time-series classification* ([DOI: 10.1007/s10707-026-00586-y](https://doi.org/10.1007/s10707-026-00586-y))。**HarvEcho-Field10** 在此基础上定义了独立的纯声学十工况公开基准与四组采集域互斥划分。
- **许可与复用说明**：HarvEcho 配套论文正处于投稿/筹备阶段，数据集持久化 DOI 与正式复用许可尚待随论文正式发表后补充登记；如有数据复用咨询，请通过本仓库联系作者。

### 引用格式

使用本数据集时请同时引用所用的 **HarvEcho-Field10** 发布版本（`v1.0.0`，见 [`CITATION.cff`](CITATION.cff)）与源采集论文：

```bibtex
@dataset{guo2026harvechofield10,
  author  = {Guo, Zhou and Tang, Liya and Xie, Kuo and Zhai, Weixin},
  title   = {{HarvEcho-Field10}: A Field Acoustic Benchmark for Combine Harvester Operating-Regime Recognition},
  version = {1.0.0},
  year    = {2026},
  url     = {https://github.com/kakushuu/HarvEcho-Field10/releases/tag/v1.0.0}
}

@article{guo2026tim,
  author  = {Guo, Z. and Pan, J. and Zhai, W.},
  title   = {{TIM}: Trajectory-image-audio multimodal learning for agricultural machinery trajectory time-series classification},
  journal = {GeoInformatica},
  volume  = {30},
  pages   = {27},
  year    = {2026},
  doi     = {10.1007/s10707-026-00586-y}
}
```
