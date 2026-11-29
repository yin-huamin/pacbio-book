---
order: 13
label: "附录"
name: "速查表、术语与常见问题"
updated: "2026-11-29"
---

## A 术语表

| 术语 | 英文 | 一句话解释 |
|---|---|---|
| 单分子实时测序 | SMRT | PacBio 的技术总称：不扩增，实时看聚合酶合成 |
| 零模波导 | ZMW | 铝膜上的纳米孔，把观测体积压到 20 zL |
| SMRT cell | SMRT cell | 芯片，按 ZMW 数分 1M / 8M / 25M |
| SMRTbell | SMRTbell | 两端接发夹接头的环状文库分子 |
| 发夹接头 | hairpin adapter | 让线性 DNA 闭合成环的接头 |
| 通过 | pass | 聚合酶绕环一圈 |
| 子读段 | subread | 一个 pass 的序列，CLR 的基本单位 |
| 连续长读 | CLR | 单次通过的长序列，准确率 85–90% |
| 环形一致性测序 | CCS | 多 pass 取共识的算法 |
| 高保真读段 | HiFi | `rq ≥ 0.99` 的 CCS 输出 |
| 质量值 | QV | `−10 log10(p)`；QV20 = 99% |
| 预测准确率 | rq | 0–1，HiFi 的判定依据 |
| 脉冲间隔 | IPD | 相邻荧光脉冲的时间差，甲基化信号来源 |
| 脉冲宽度 | pulse width | 单个脉冲的持续时间 |
| 动力学 | kinetics | IPD 与 pulse width 的统称 |
| IPD 比值 | ipdRatio | 实测 IPD ÷ 预期 IPD |
| 修饰比例 | frac | 携带修饰的分子比例估计 |
| 上空孔 | P0 | 没有分子的 ZMW 比例 |
| 单分子孔 | P1 | 一个分子的 ZMW 比例 |
| 多分子孔 | P2+ | 多个分子的 ZMW 比例 |
| 装载效率 | loading efficiency | 有效装载孔的比例 |
| 一次拍摄 | movie | 一次连续运行的成像记录 |
| 孔位 | well / zm | ZMW 在 cell 上的编号 |
| 全基因组扩增 | WGA | 未修饰对照 DNA 的常用来源 |
| 限制-修饰系统 | R-M system | 细菌识别特定 motif 并甲基化的系统 |
| 基序 | motif | 甲基化偏好的短序列模式 |

## B 命令速查

```bash
# 1) 老数据手动跑 CCS，务必保留动力学
ccs --min-rq 0.99 --min-passes 3 --hifi-kinetics -j 32 \
    movie.subreads.bam movie.hifi.bam

# 2) 检查 HiFi BAM 有没有动力学标签
samtools view movie.hifi.bam | head -1 | tr '\t' '\n' \
    | grep -E '^(rq|np|ec|fi|fp|ri|rp|fn|rn):'

# 3) HiFi 甲基化 calling（当前推荐）
jasmine -j 16 movie.hifi.bam movie.jasmine.bam

# 4) 比对，保留 MM/ML 标签（不要硬裁剪）
pbmm2 align --preset HIFI genome.fa movie.jasmine.bam movie.aligned.bam --sort

# 5) CpG 位点打分
aligned_bam_to_cpg_scores --bam movie.aligned.bam \
    --output-prefix sample --modsites-mode model --threads 16

# 6) 老 CLR 路线：位点识别 + motif 汇总
ipdSummary aligned.subreads.bam --reference genome.fa \
    --identify m6A,m4C,5mC --numWorkers 16 --gff modifications.gff
```

| 想做的事 | 工具 | 关键输入 |
|---|---|---|
| 原始信号 → HiFi | `ccs` | `subreads.bam` |
| 查标签 | `samtools view` | 任意 BAM |
| CLR 甲基化位点 | `ipdSummary` | 比对后的 subreads BAM |
| HiFi 甲基化位点 | `jasmine` / `primrose` | 带动力学的 HiFi BAM |
| CpG 打分 | `pb-CpG-tools` / `MethBat` | 带 MM 的比对 BAM |
| 拆分 barcode | `lima` | 原始 BAM + barcode 表 |
| 比对 | `pbmm2` | 参考 FASTA + HiFi BAM |

## C 参考链接总表

**官方文档**

- [PacBio 官网](https://www.pacb.com/)
- [PacBio 文档门户（入口）](https://www.pacb.com/support/documentation/)
- [PacBio 软件下载（入口）](https://www.pacb.com/support/software-downloads/)
- [PacBio 文件格式规范](https://pacbiofileformats.readthedocs.io/en/13.1/)
- [PacBio 文件格式：BAM 标签](https://pacbiofileformats.readthedocs.io/en/latest/BAM.html)
- [PacBio 文件格式：Subreads BAM](https://pacbiofileformats.readthedocs.io/en/13.1/SubreadsBAM.html)
- [PacBio 文件格式：目录结构](https://pacbiofileformats.readthedocs.io/en/13.1/FileStructure.html)
- [ccs.how（CCS 官方文档站）](https://ccs.how/)
- [ccs.how：BAM 输出](https://ccs.how/faq/bam-output.html)
- [ccs.how：kinetics](https://ccs.how/faq/kinetics.html)
- [ccs.how：命名与定义](https://ccs.how/nomenclature.html)

**软件仓库**

- [PacBio GitHub 组织](https://github.com/PacificBiosciences)
- [ccs 源码（unanimity）](https://github.com/PacificBiosciences/unanimity)
- [pbmm2](https://github.com/PacificBiosciences/pbmm2)
- [lima / barcoding](https://github.com/PacificBiosciences/barcoding)
- [jasmine（HiFi 甲基化）](https://github.com/PacificBiosciences/jasmine)
- [pb-CpG-tools](https://github.com/PacificBiosciences/pb-CpG-tools)
- [MethBat](https://github.com/PacificBiosciences/MethBat)
- [pbbioconda（conda 安装源）](https://github.com/PacificBiosciences/pbbioconda)
- [samtools / htslib](https://www.htslib.org/)

**规范与论文**

- [SAM/BAM 规范：MM/ML/MN 标签](https://samtools.github.io/hts-specs/SAMtags.pdf)
- [Eid J, et al. *Science* 2009](https://doi.org/10.1126/science.1162986)
- [Levene MJ, et al. *Science* 2003](https://doi.org/10.1126/science.1086997)
- [Travers KJ, et al. *NAR* 2010](https://doi.org/10.1093/nar/gkq543)
- [Wenger AM, et al. *Nat Biotechnol* 2019](https://doi.org/10.1038/s41587-019-0217-9)
- [Flusberg BA, et al. *Nat Methods* 2010](https://doi.org/10.1038/nmeth.1459)
- [Clark TA, et al. *NAR* 2012](https://doi.org/10.1093/nar/gkr1146)
- [Ardui S, et al. *NAR* 2018](https://doi.org/10.1093/nar/gkx1220)

**产业动态**

- [Bio-IT World：短读 IP 出售给 Illumina（2026-02）](https://www.bio-itworld.com/news/2026/02/03/pacbio-sells-their-short-read-ip-to-illumina)
- [Bio-IT World：Vega 发布（2024-11）](https://www.bio-itworld.com/news/2024/11/07/pacbio-s-pink-desktop-platform-500-genome-chemistry)
- [Bio-IT World：SPRQ-Nx 与 cell 复用（2025-11）](https://www.bio-itworld.com/news/2025/11/04/pacbio-aims-for-sub--300-genomes-with-reusable-smrt-cells)

## D 常见问题

**Q1：我的 `hifi_reads.bam` 里没有 `fi` 标签，是不是数据坏了？**

不是。说明跑 CCS 时没加 `--hifi-kinetics`，或仪器端没开动力学输出。序列本身完全可用，只是做不了甲基化。要补救只能回到 subreads 重跑（如果还有 subreads 的话）。

**Q2：QV 和 `rq` 是什么关系？**

`rq = 1 − 10^(−QV/10)`。QV20 对应 rq 0.99，QV30 对应 0.999。HiFi 的门槛 `rq ≥ 0.99` 就是 QV20。

**Q3：能做 6mA 吗？**

能，但要看工具：`primrose` 只做 5mC；`jasmine` 同时支持 5mC、6mA、5hmC。老路线里 `ipdSummary --identify m6A` 也能做，前提是有 subreads。

**Q4：`MM` 标签解出来全是错的，怎么回事？**

几乎都是因为比对做了硬裁剪。用 `pbmm2` 或 `minimap2 -Y` 重新比对，别用默认参数的 `minimap2`。

**Q5：覆盖度多少才够？**

位点层面 10× 起步，motif 分析建议 ≥25×；做 5mC 的 motif 分析建议 ≥100×。

**Q6：Revio 的数据没有 `subreads.bam`，老流程还能跑吗？**

不能。`ipdSummary` 时代依赖 `ip`/`pw`，新数据只有 `fi`/`fp`/`ri`/`rp`。请改用 `jasmine` 路线。

**Q7：PacBio 的甲基化结果和 bisulfite 测序对不上，正常吗？**

正常，原因有三：PacBio 测的是原生 DNA，没有转化偏差；`primrose` 默认只报告 CpG 上下文；两者对“甲基化比例”的定义不同（分子比例 vs 等位比例）。

**Q8：`ipdRatio` 小于 1 是什么意思？**

说明实测 IPD 比预期还短。常见于参考序列不匹配、比对位置错误、或该区域动力学质量差。单看一个位点没意义，要看整体分布。

## E 版本与勘误

- 内容截至 **2026-11-29**。
- 涉及“当前在售”“当前推荐”的判断，以该日期为准；PacBio 的产品线在 2025–2026 年变化较快，使用前请核对官网。
- 工具参数以写作时各项目 README / 手册为准；`jasmine`、`MethBat` 仍在快速迭代，命令细节请以你安装的版本为准。
- 发现错误或有补充，欢迎在项目仓库提 issue。
