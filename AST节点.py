# 中语 (ZhongYu) 编程语言 - AST节点定义 / AST Node Definitions
# 定义所有抽象语法树节点类型 / Defines all abstract syntax tree node types

from __future__ import annotations
import dataclasses
from typing import Optional


# ============================================================
# 基类
# ============================================================

class AST节点:
    """所有AST节点的基类"""
    行号: int = 0
    列号: int = 0


# ============================================================
# 表达式节点
# ============================================================

class 表达式节点(AST节点):
    """所有表达式节点的基类"""
    pass


@dataclasses.dataclass
class 整数字面量(表达式节点):
    值: int = 0
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 浮点数字面量(表达式节点):
    值: float = 0.0
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 字符串字面量(表达式节点):
    值: str = ""
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 布尔字面量(表达式节点):
    值: bool = True
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 空字面量(表达式节点):
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 标识符节点(表达式节点):
    名称: str = ""
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 二元运算节点(表达式节点):
    左: 表达式节点 = None
    运算符: str = ""
    右: 表达式节点 = None
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 一元运算节点(表达式节点):
    运算符: str = ""
    操作数: 表达式节点 = None
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 比较运算节点(表达式节点):
    左: 表达式节点 = None
    运算符: str = ""
    右: 表达式节点 = None
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 逻辑运算节点(表达式节点):
    左: 表达式节点 = None
    运算符: str = ""  # "并且" 或 "或者"
    右: 表达式节点 = None
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 函数调用节点(表达式节点):
    函数: 表达式节点 = None
    参数: list = dataclasses.field(default_factory=list)
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 索引访问节点(表达式节点):
    对象: 表达式节点 = None
    索引: 表达式节点 = None
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 属性访问节点(表达式节点):
    对象: 表达式节点 = None
    属性: str = ""
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 列表字面量节点(表达式节点):
    元素: list = dataclasses.field(default_factory=list)
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 字典字面量节点(表达式节点):
    键值对: list = dataclasses.field(default_factory=list)  # list[tuple[表达式节点, 表达式节点]]
    行号: int = 0
    列号: int = 0


# ============================================================
# 语句节点
# ============================================================

class 语句节点(AST节点):
    """所有语句节点的基类"""
    pass


@dataclasses.dataclass
class 定义语句节点(语句节点):
    名称: str = ""
    初始值: Optional[表达式节点] = None
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 赋值语句节点(语句节点):
    目标: 表达式节点 = None
    值: 表达式节点 = None
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 增强赋值语句节点(语句节点):
    目标: 表达式节点 = None
    运算符: str = ""  # "+=", "-=", "*=", "/="
    值: 表达式节点 = None
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 如果语句节点(语句节点):
    条件: 表达式节点 = None
    真分支: list = dataclasses.field(default_factory=list)
    否则如果列表: list = dataclasses.field(default_factory=list)  # list[tuple[表达式节点, list[语句节点]]]
    否则分支: Optional[list] = None
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 当循环节点(语句节点):
    条件: 表达式节点 = None
    体: list = dataclasses.field(default_factory=list)
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 对于循环节点(语句节点):
    """对于 x 在 列表 中"""
    变量: str = ""
    可迭代: 表达式节点 = None
    体: list = dataclasses.field(default_factory=list)
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 对于范围循环节点(语句节点):
    """对于 i 从 0 到 10"""
    变量: str = ""
    起始: 表达式节点 = None
    结束: 表达式节点 = None
    体: list = dataclasses.field(default_factory=list)
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 函数定义节点(语句节点):
    名称: str = ""
    参数: list = dataclasses.field(default_factory=list)  # list[str]
    体: list = dataclasses.field(default_factory=list)
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 返回语句节点(语句节点):
    值: Optional[表达式节点] = None
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 类定义节点(语句节点):
    名称: str = ""
    父类: Optional[str] = None
    方法: list = dataclasses.field(default_factory=list)  # list[函数定义节点]
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 表达式语句节点(语句节点):
    表达式: 表达式节点 = None
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 导入语句节点(语句节点):
    模块: str = ""
    名称: Optional[list] = None  # from ... import 的名称列表
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 尝试捕获节点(语句节点):
    尝试体: list = dataclasses.field(default_factory=list)
    捕获变量: Optional[str] = None
    捕获体: list = dataclasses.field(default_factory=list)
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 抛出语句节点(语句节点):
    值: 表达式节点 = None
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 断语句节点(语句节点):
    行号: int = 0
    列号: int = 0


@dataclasses.dataclass
class 继续语句节点(语句节点):
    行号: int = 0
    列号: int = 0


# ============================================================
# 程序根节点
# ============================================================

@dataclasses.dataclass
class 程序节点(AST节点):
    语句: list = dataclasses.field(default_factory=list)
    行号: int = 0
    列号: int = 0
