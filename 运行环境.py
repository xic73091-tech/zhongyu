# 中语 (ZhongYu) 编程语言 - 运行环境 / Runtime Environment
# 作用域链管理，支持变量的定义、查找与修改 / Scope chain management for variable definition, lookup, and mutation
from __future__ import annotations

from 错误处理 import 名称错误


class 运行环境:
    """作用域链管理器，支持变量的定义、查找与修改。

    每个运行环境持有自己的变量表和一个可选的父环境引用。
    查找变量时沿作用域链向上搜索，直到找到或到达全局作用域。
    """

    def __init__(self, 父环境: 运行环境 | None = None):
        self.变量表: dict = {}
        self.父环境 = 父环境

    def 定义变量(self, 名称: str, 值):
        """在当前作用域定义一个新变量（允许覆盖当前作用域已有同名变量）。"""
        self.变量表[名称] = 值

    def 获取变量(self, 名称: str):
        """沿作用域链查找变量并返回其值（迭代实现，避免深层嵌套栈溢出）。"""
        环境 = self
        while 环境 is not None:
            if 名称 in 环境.变量表:
                return 环境.变量表[名称]
            环境 = 环境.父环境
        raise 名称错误(f"未定义的变量 '{名称}'")

    def 设置变量(self, 名称: str, 值):
        """沿作用域链找到已存在的变量并修改其值（迭代实现）。"""
        环境 = self
        while 环境 is not None:
            if 名称 in 环境.变量表:
                环境.变量表[名称] = 值
                return
            环境 = 环境.父环境
        raise 名称错误(f"未定义的变量 '{名称}'")

    def 是否存在(self, 名称: str) -> bool:
        """判断变量是否在当前作用域链中存在（迭代实现）。"""
        环境 = self
        while 环境 is not None:
            if 名称 in 环境.变量表:
                return True
            环境 = 环境.父环境
        return False
