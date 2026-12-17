# V1 · Residual branches and normalization order

**串行与并行残差块中的归一化**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#V1) · Python 3.12 · NumPy 2.3.5

向注意力的第二个坐标写入 2，第一个坐标也跟着增加了 2。把完全相同的干预搬进另一种残差块，第一个坐标却原地不动。沿着这两条计算路径追一次。

Add two units to the second coordinate of an attention write. Its first coordinate at the block exit also rises by two. Repeat the intervention in a different residual block and the first coordinate stays fixed. Follow the two paths to find the extra term.

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO z`。在串行结构归一化残差和，在并行结构归一化原始输入。 将 `todo("z")` 替换为你的表达式。

Find `# TODO z` in `lab.py`. Normalize the residual sum for a serial block and the incoming state for a parallel block. Replace `todo("z")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

更改中心差分步长，对照解析雅可比乘积。

Vary the central-difference step and compare against the analytic Jacobian product.

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
