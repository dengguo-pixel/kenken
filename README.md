# KenKen 谜题数据结构设计

## 概述

KenKen 是一种数学逻辑谜题，目标是在 N×N 的网格中填入数字 1 到 N，使得：
- 每行都包含从 1 到 N 的所有整数（不重复）
- 每列都包含从 1 到 N 的所有整数（不重复）
- 满足特定的算术约束条件（加法、减法、乘法、除法）

## 数据结构设计

### 核心数据结构

```python
KenKenPuzzle
├── size: int                    # 网格大小 (N×N)
└── constraints: List[Constraint] # 约束条件列表

Constraint
├── operator: str                 # 运算符: '+', '-', '*', '/', '='
├── target: int                   # 目标值
└── cells: List[Tuple[int, int]]  # 单元格坐标列表，从1开始计数 (row, col)
```

### 运算符说明

- `+` (加法): 约束区域内所有数字相加等于目标值
- `-` (减法): 约束区域内两个数字相减等于目标值（大数减小数）
- `*` (乘法): 约束区域内所有数字相乘等于目标值
- `/` (除法): 约束区域内两个数字相除等于目标值（大数除以小数）
- `=` (等于): 单个单元格的固定值

### 坐标系统

- 坐标从 1 开始计数
- 格式: `(行, 列)` 或 `(row, col)`
- 例如: `(1, 1)` 表示第一行第一列（左上角）

## 测试用例

本项目包含一个 4×4 KenKen 谜题的测试用例，基于提供的图片。

### 约束条件

1. **单个单元格固定值**
   - 位置: (1, 1)
   - 值: 2

2. **除法约束**
   - 运算符: ÷
   - 目标值: 2
   - 单元格: (1, 2), (2, 2)

3. **加法约束**
   - 运算符: +
   - 目标值: 4
   - 单元格: (1, 3), (1, 4)

4. **加法约束**
   - 运算符: +
   - 目标值: 4
   - 单元格: (2, 1), (3, 1)

5. **乘法约束**
   - 运算符: ×
   - 目标值: 8
   - 单元格: (2, 3), (2, 4)

6. **减法约束**
   - 运算符: −
   - 目标值: 1
   - 单元格: (3, 2), (3, 3)

7. **减法约束**
   - 运算符: −
   - 目标值: 3
   - 单元格: (4, 1), (4, 2)

8. **减法约束**
   - 运算符: −
   - 目标值: 1
   - 单元格: (4, 3), (4, 4)

## 文件说明

- `kenken_data_structure.py`: Python 数据结构实现，包含类定义和测试用例生成函数
- `testcase.json`: JSON 格式的测试用例
- `testcase.pl`: Prolog 格式的测试用例（参考 UCLA CS131 作业格式）
- `testcase.txt`: 人类可读的文本格式测试用例

## 使用方法

### Python

```python
from kenken_data_structure import create_puzzle_from_image

# 创建测试用例
puzzle = create_puzzle_from_image()

# 查看数据结构
print(puzzle)

# 转换为 JSON
print(puzzle.to_json())

# 转换为 Prolog 格式
print(puzzle.to_prolog())
```

### 运行示例

```bash
python3 kenken_data_structure.py
```

## 参考

- UCLA CS131 Homework 4: https://web.cs.ucla.edu/classes/spring15/cs131/hw/hw4.html
- KenKen 官方规则: https://www.kenkenpuzzle.com/

