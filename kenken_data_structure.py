# -*- coding: utf-8 -*-
"""
KenKen 谜题数据结构设计

KenKen 是一种数学逻辑谜题，目标是在 N×N 的网格中填入数字 1 到 N，
使得每行和每列都包含从 1 到 N 的所有整数，并满足特定的算术约束条件。

数据结构说明：
- size: 网格大小 (N×N)
- constraints: 约束条件列表
  - 每个约束包含：
    - operator: 运算符 ('+', '-', '*', '/', '=' 表示单个单元格的固定值)
    - target: 目标值
    - cells: 单元格坐标列表，格式为 [(row, col), ...]，从1开始计数
"""

from typing import List, Tuple, Union
from dataclasses import dataclass
from enum import Enum


class Operator(Enum):
    """运算符枚举"""
    ADD = '+'
    SUBTRACT = '-'
    MULTIPLY = '*'
    DIVIDE = '/'
    EQUAL = '='  # 单个单元格的固定值


@dataclass
class Constraint:
    """约束条件"""
    operator: str  # '+', '-', '*', '/', '='
    target: int    # 目标值
    cells: List[Tuple[int, int]]  # 单元格坐标列表，从1开始计数 (row, col)
    
    def __repr__(self):
        cells_str = ', '.join([f"{r}-{c}" for r, c in self.cells])
        return f"{self.operator}({self.target}, [{cells_str}])"


@dataclass
class KenKenPuzzle:
    """KenKen 谜题数据结构"""
    size: int  # 网格大小 (N×N)
    constraints: List[Constraint]
    
    def __repr__(self):
        constraints_str = ',\n  '.join([str(c) for c in self.constraints])
        return f"KenKenPuzzle(\n  size={self.size},\n  constraints=[\n  {constraints_str}\n  ]\n)"
    
    def to_dict(self):
        """转换为字典格式"""
        return {
            'size': self.size,
            'constraints': [
                {
                    'operator': c.operator,
                    'target': c.target,
                    'cells': c.cells
                }
                for c in self.constraints
            ]
        }
    
    def to_json(self):
        """转换为 JSON 格式字符串"""
        import json
        return json.dumps(self.to_dict(), indent=2, ensure_ascii=False)
    
    def to_prolog(self):
        """转换为 Prolog 格式"""
        constraints_str = ',\n   '.join([
            f"{c.operator}({c.target}, [{', '.join([f'{r}-{col}' for r, col in c.cells])}])"
            for c in self.constraints
        ])
        return f"kenken_testcase(\n  {self.size},\n  [\n   {constraints_str}\n  ]\n)."


# 从图片中提取的 4x4 KenKen 谜题测试用例
def create_puzzle_from_image():
    """
    根据提供的图片创建 4x4 KenKen 谜题
    
    约束条件：
    1. (1,1): 单个单元格，值为 2
    2. (1,2) 和 (2,2): 2÷ (除法，结果为2)
    3. (1,3) 和 (1,4): 4+ (加法，结果为4)
    4. (2,1) 和 (3,1): 4+ (加法，结果为4)
    5. (2,3) 和 (2,4): 8× (乘法，结果为8)
    6. (3,2) 和 (3,3): 1− (减法，结果为1)
    7. (4,1) 和 (4,2): 3− (减法，结果为3)
    8. (4,3) 和 (4,4): 1− (减法，结果为1)
    """
    constraints = [
        Constraint('=', 2, [(1, 1)]),                    # 单个单元格固定值
        Constraint('/', 2, [(1, 2), (2, 2)]),            # 2÷
        Constraint('+', 4, [(1, 3), (1, 4)]),            # 4+
        Constraint('+', 4, [(2, 1), (3, 1)]),            # 4+
        Constraint('*', 8, [(2, 3), (2, 4)]),            # 8×
        Constraint('-', 1, [(3, 2), (3, 3)]),            # 1−
        Constraint('-', 3, [(4, 1), (4, 2)]),            # 3−
        Constraint('-', 1, [(4, 3), (4, 4)]),            # 1−
    ]
    
    return KenKenPuzzle(size=4, constraints=constraints)


if __name__ == '__main__':
    # 创建测试用例
    puzzle = create_puzzle_from_image()
    
    print("=" * 60)
    print("KenKen 谜题数据结构")
    print("=" * 60)
    print(puzzle)
    print()
    
    print("=" * 60)
    print("JSON 格式")
    print("=" * 60)
    print(puzzle.to_json())
    print()
    
    print("=" * 60)
    print("Prolog 格式")
    print("=" * 60)
    print(puzzle.to_prolog())
    print()
    
    print("=" * 60)
    print("字典格式")
    print("=" * 60)
    import json
    print(json.dumps(puzzle.to_dict(), indent=2, ensure_ascii=False))

