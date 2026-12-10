# 刷题进度 · 检查面板

> 这份文件专门给家里检查进度用，独立于 `INDEX.md` / `WEEKLY_REPORT.md` / `weeks/`——那些是 `tools/classify.py` 每次自动重新生成、会被覆盖的，**只有这份是稳定的人工检查锚点**。
> 代码本体在 `solutions/leetcode/editor/cn/`，下面每条都挂了代码链接，点进去就能核对。

## 内容能改吗？会不会留痕？

**能改，而且改一次就记一笔——这正是检查的依据。**

- 没有「提交后就不能改」这回事。Git 里所有文件都能改，改完提交即可。
- 每次改动都会留下一条 commit 记录。这不是麻烦，是**检查时能看到「什么时候改了什么」的关键**。
- 一天做十几道题**不会**变成十几条记录：自动同步脚本 `tools/auto_sync.sh` 是**攒一批、一次提交**（`git add -A` 后只 commit 一次），多道题合在一条记录里。

## 怎么检查（30 秒）

```bash
git log --oneline PROGRESS.md        # 看每次进度更新（时间 + 说明）
git log -p PROGRESS.md               # 看每次具体改了哪几行
```

想看完整题目清单去 [`INDEX.md`](INDEX.md)，按周分布去 [`WEEKLY_REPORT.md`](WEEKLY_REPORT.md)。

## 当前快照

- **累计 AC：161 题**（以 `INDEX.md` 为准。`README.md` 顶部写的「110 题」是旧数字，未同步）
- 最近更新：2026-12-11
- 第 13 周（12-07~12-13）：25 题 · 第 12 周（11-30~12-06）：2 题

## 进度明细（点题目名即看代码）

### 第 13 周（2026-12-07 ~ 12-13）· 25 题

| 题号 | 题目 | 难度 | 完成日期 | 代码 |
|----:|------|------|----------|------|
| 40 | 组合总和II | 中等 | 12-07 | [[0040]组合总和II.py](<solutions/leetcode/editor/cn/[0040]组合总和II.py>) |
| 43 | 字符串相乘 | 中等 | 12-07 | [[0043]字符串相乘.py](<solutions/leetcode/editor/cn/[0043]字符串相乘.py>) |
| 45 | 跳跃游戏II | 中等 | 12-07 | [[0045]跳跃游戏II.py](<solutions/leetcode/editor/cn/[0045]跳跃游戏II.py>) |
| 46 | 全排列 | 中等 | 12-07 | [[0046]全排列.py](<solutions/leetcode/editor/cn/[0046]全排列.py>) |
| 47 | 全排列II | 中等 | 12-07 | [[0047]全排列II.py](<solutions/leetcode/editor/cn/[0047]全排列II.py>) |
| 48 | 旋转图像 | 中等 | 12-08 | [[0048]旋转图像.py](<solutions/leetcode/editor/cn/[0048]旋转图像.py>) |
| 49 | 字母异位词分组 | 中等 | 12-08 | [[0049]字母异位词分组.py](<solutions/leetcode/editor/cn/[0049]字母异位词分组.py>) |
| 50 | Pow(x,n) | 中等 | 12-08 | [[0050]Pow(x,n).py](<solutions/leetcode/editor/cn/[0050]Pow(x,n).py>) |
| 53 | 最大子数组和 | 中等 | 12-09 | [[0053]最大子数组和.py](<solutions/leetcode/editor/cn/[0053]最大子数组和.py>) |
| 54 | 螺旋矩阵 | 中等 | 12-09 | [[0054]螺旋矩阵.py](<solutions/leetcode/editor/cn/[0054]螺旋矩阵.py>) |
| 55 | 跳跃游戏 | 中等 | 12-09 | [[0055]跳跃游戏.py](<solutions/leetcode/editor/cn/[0055]跳跃游戏.py>) |
| 56 | 合并区间 | 中等 | 12-09 | [[0056]合并区间.py](<solutions/leetcode/editor/cn/[0056]合并区间.py>) |
| 57 | 插入区间 | 中等 | 12-09 | [[0057]插入区间.py](<solutions/leetcode/editor/cn/[0057]插入区间.py>) |
| 59 | 螺旋矩阵II | 中等 | 12-09 | [[0059]螺旋矩阵II.py](<solutions/leetcode/editor/cn/[0059]螺旋矩阵II.py>) |
| 61 | 旋转链表 | 中等 | 12-09 | [[0061]旋转链表.py](<solutions/leetcode/editor/cn/[0061]旋转链表.py>) |
| 62 | 不同路径 | 中等 | 12-10 | [[0062]不同路径.py](<solutions/leetcode/editor/cn/[0062]不同路径.py>) |
| 63 | 不同路径II | 中等 | 12-10 | [[0063]不同路径II.py](<solutions/leetcode/editor/cn/[0063]不同路径II.py>) |
| 64 | 最小路径和 | 中等 | 12-10 | [[0064]最小路径和.py](<solutions/leetcode/editor/cn/[0064]最小路径和.py>) |
| 71 | 简化路径 | 中等 | 12-10 | [[0071]简化路径.py](<solutions/leetcode/editor/cn/[0071]简化路径.py>) |
| 72 | 编辑距离 | 中等 | 12-10 | [[0072]编辑距离.py](<solutions/leetcode/editor/cn/[0072]编辑距离.py>) |
| 73 | 矩阵置零 | 中等 | 12-11 | [[0073]矩阵置零.py](<solutions/leetcode/editor/cn/[0073]矩阵置零.py>) |
| 74 | 搜索二维矩阵 | 中等 | 12-11 | [[0074]搜索二维矩阵.py](<solutions/leetcode/editor/cn/[0074]搜索二维矩阵.py>) |
| 75 | 颜色分类 | 中等 | 12-11 | [[0075]颜色分类.py](<solutions/leetcode/editor/cn/[0075]颜色分类.py>) |
| 77 | 组合 | 中等 | 12-11 | [[0077]组合.py](<solutions/leetcode/editor/cn/[0077]组合.py>) |
| 78 | 子集 | 中等 | 12-11 | [[0078]子集.py](<solutions/leetcode/editor/cn/[0078]子集.py>) |

### 第 12 周（2026-11-30 ~ 12-06）· 2 题

| 题号 | 题目 | 难度 | 完成日期 | 代码 |
|----:|------|------|----------|------|
| 79 | 单词搜索 | 中等 | 12-04 | [[0079]单词搜索.py](<solutions/leetcode/editor/cn/[0079]单词搜索.py>) |
| 80 | 删除有序数组中的重复项II | 中等 | 12-04 | [[0080]删除有序数组中的重复项II.py](<solutions/leetcode/editor/cn/[0080]删除有序数组中的重复项II.py>) |

### 更早的进度

第 1~11 周见 [`WEEKLY_REPORT.md`](WEEKLY_REPORT.md) 和 [`weeks/`](weeks/)（week01 ~ week11），全部 161 题的按题号清单见 [`INDEX.md`](INDEX.md)。

## 维护约定

1. **这份文件不会被脚本覆盖**——`classify.py` 只生成 `WEEKLY_REPORT.md` 和 `weeks/`，`build_index.py` 只生成 `INDEX.md`。
2. 新做的题按周补进上面的表，代码链接指向 `solutions/leetcode/editor/cn/` 里对应文件。
3. 每次提交后，`git log --oneline PROGRESS.md` 就能看到更新记录——这条痕迹是给检查用的，不要抹掉。
4. 建在 `develop` 分支：自动同步会把 develop 强推到 main，建在 main 会被下次同步冲掉。
