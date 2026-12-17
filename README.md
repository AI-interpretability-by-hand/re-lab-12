# 12 · From a single direction to a refusal cone

**从单一方向到拒答概念锥**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#12) · Python 3.12 · Standard library · 标准库

一个方向能同时影响封存和缺项两类回答。如果另有两条互相垂直的方向也能改变这两类回答，该怎样解释第一项发现？

One direction affects replies to both sealed and undated records. Suppose two orthogonal directions can each do the same. What exactly did the first experiment establish?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO angle`。求单位纵轴与向量 (0,1,1) 之间的夹角，输出度数。 将 `todo("angle")` 替换为你的表达式。

Find `# TODO angle` in `lab.py`. Find the angle in degrees between the unit y-axis and (0,1,1). Replace `todo("angle")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

两个正交方向经非线性计算后还独立吗？

Do the two orthogonal axes act independently downstream?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
