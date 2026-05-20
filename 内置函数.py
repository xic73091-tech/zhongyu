# 中语 (ZhongYu) 编程语言 - 内置函数模块 / Built-in Functions
# 提供打印、输入、类型转换等内置函数 / Provides built-in functions: print, input, type conversion, etc.
from __future__ import annotations

import sys
import os

from 错误处理 import 类型错误, 值错误, 参数错误

# 文件I/O沙箱目录（None=不限制，str=限制在该目录下）
_沙箱目录: str | None = None

def 设置沙箱目录(路径: str | None):
    global _沙箱目录
    _沙箱目录 = os.path.realpath(路径) if 路径 else None

def _校验路径(路径: str) -> str:
    """校验文件路径是否在沙箱内，返回规范化路径。"""
    规范路径 = os.path.realpath(路径)
    if _沙箱目录 is not None:
        if not 规范路径.startswith(_沙箱目录 + os.sep) and 规范路径 != _沙箱目录:
            raise 值错误(f"文件路径 '{路径}' 超出沙箱目录限制")
    return 规范路径


# ---------------------------------------------------------------------------
# 内置函数基类
# ---------------------------------------------------------------------------

class 内置函数:
    """所有内置函数的基类，提供统一的名称属性和字符串表示。"""

    def __init__(self, 名称: str):
        self.名称 = 名称

    def __repr__(self):
        return f"<内置函数 '{self.名称}'>"


class _字符串方法(内置函数):
    """字符串方法的安全包装。"""

    def __init__(self, 名称, 方法, 参数数量):
        super().__init__(名称)
        self._方法 = 方法
        self._参数数量 = 参数数量

    def __call__(self, *args):
        if self._参数数量 is not None and len(args) != self._参数数量:
            raise 参数错误(f"'{self.名称}' 期望 {self._参数数量} 个参数，但得到 {len(args)} 个")
        return self._方法(*args)


# ---------------------------------------------------------------------------
# 具体内置函数实现
# ---------------------------------------------------------------------------

class 打印函数(内置函数):
    def __init__(self):
        super().__init__("打印")

    def __call__(self, *args):
        parts = []
        for a in args:
            if isinstance(a, bool):
                parts.append("真" if a else "假")
            elif a is None:
                parts.append("空")
            else:
                parts.append(str(a))
        print(" ".join(parts))


class 输入函数(内置函数):
    def __init__(self):
        super().__init__("输入")

    def __call__(self, 提示=""):
        return input(str(提示))


class 长度函数(内置函数):
    def __init__(self):
        super().__init__("长度")

    def __call__(self, obj):
        if isinstance(obj, (str, list, tuple, dict, set)):
            return len(obj)
        raise 类型错误(f"对象 '{type(obj).__name__}' 不支持长度操作")


class 类型函数(内置函数):
    """返回对象的中文类型名称。"""

    _类型映射 = {
        int: "整数",
        float: "浮点数",
        str: "字符串",
        list: "列表",
        dict: "字典",
        bool: "布尔",
        type(None): "空",
    }

    def __init__(self):
        super().__init__("类型")

    def __call__(self, obj):
        # 布尔必须在整数之前判断，因为 Python 中 bool 是 int 的子类
        if isinstance(obj, bool):
            return "布尔"
        if isinstance(obj, 内置函数):
            return "函数"
        for 原始类型, 中文名 in self._类型映射.items():
            if isinstance(obj, 原始类型):
                return 中文名
        # 可调用对象视为函数
        if callable(obj):
            return "函数"
        return "对象"


class 整数转换函数(内置函数):
    def __init__(self):
        super().__init__("整数")

    def __call__(self, x):
        try:
            return int(x)
        except (ValueError, TypeError) as e:
            raise 值错误(f"无法转换为整数: {e}")


class 浮点数转换函数(内置函数):
    def __init__(self):
        super().__init__("浮点数")

    def __call__(self, x):
        try:
            return float(x)
        except (ValueError, TypeError) as e:
            raise 值错误(f"无法转换为浮点数: {e}")


class 字符串转换函数(内置函数):
    def __init__(self):
        super().__init__("字符串")

    def __call__(self, x):
        return str(x)


_最大范围 = 1_000_000
_最大集合大小 = 1_000_000

class 范围函数(内置函数):
    def __init__(self):
        super().__init__("范围")

    def __call__(self, *args):
        r = range(*args)
        if len(r) > _最大范围:
            raise 值错误(f"范围过大: {len(r)} 个元素，最大允许 {_最大范围}")
        return list(r)


class 绝对值函数(内置函数):
    def __init__(self):
        super().__init__("绝对值")

    def __call__(self, x):
        return abs(x)


class 最大函数(内置函数):
    def __init__(self):
        super().__init__("最大")

    def __call__(self, *args):
        if len(args) == 1 and isinstance(args[0], (list, tuple)):
            return max(args[0])
        return max(args)


class 最小函数(内置函数):
    def __init__(self):
        super().__init__("最小")

    def __call__(self, *args):
        if len(args) == 1 and isinstance(args[0], (list, tuple)):
            return min(args[0])
        return min(args)


class 求和函数(内置函数):
    def __init__(self):
        super().__init__("求和")

    def __call__(self, lst):
        if not isinstance(lst, (list, tuple)):
            raise 类型错误(f"求和需要列表或元组，得到 '{type(lst).__name__}'")
        return sum(lst)


class 排序函数(内置函数):
    def __init__(self):
        super().__init__("排序")

    def __call__(self, lst):
        if not isinstance(lst, (list, tuple)):
            raise 类型错误(f"排序需要列表或元组，得到 '{type(lst).__name__}'")
        if len(lst) > _最大集合大小:
            raise 值错误(f"排序列表过大: {len(lst)} 个元素，最大允许 {_最大集合大小}")
        return sorted(lst)


class 反转函数(内置函数):
    def __init__(self):
        super().__init__("反转")

    def __call__(self, lst):
        if not isinstance(lst, (list, tuple)):
            raise 类型错误(f"反转需要列表或元组，得到 '{type(lst).__name__}'")
        if len(lst) > _最大集合大小:
            raise 值错误(f"反转列表过大: {len(lst)} 个元素，最大允许 {_最大集合大小}")
        return list(reversed(lst))


class 枚举函数(内置函数):
    def __init__(self):
        super().__init__("枚举")

    def __call__(self, lst):
        if not isinstance(lst, (list, tuple)):
            raise 类型错误(f"枚举需要列表或元组，得到 '{type(lst).__name__}'")
        if len(lst) > _最大集合大小:
            raise 值错误(f"枚举列表过大: {len(lst)} 个元素，最大允许 {_最大集合大小}")
        return [[i, val] for i, val in enumerate(lst)]


class 拉链函数(内置函数):
    def __init__(self):
        super().__init__("拉链")

    def __call__(self, *lists):
        return [list(pair) for pair in zip(*lists)]


class 读文件函数(内置函数):
    def __init__(self):
        super().__init__("读文件")

    def __call__(self, 路径):
        if not isinstance(路径, str):
            raise 类型错误(f"文件路径必须是字符串，得到 '{type(路径).__name__}'")
        安全路径 = _校验路径(路径)
        try:
            with open(安全路径, "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            raise 值错误(f"文件不存在: '{路径}'")
        except PermissionError:
            raise 值错误(f"没有权限读取文件: '{路径}'")


class 写文件函数(内置函数):
    def __init__(self):
        super().__init__("写文件")

    def __call__(self, 路径, 内容):
        if not isinstance(路径, str):
            raise 类型错误(f"文件路径必须是字符串，得到 '{type(路径).__name__}'")
        安全路径 = _校验路径(路径)
        try:
            with open(安全路径, "w", encoding="utf-8") as f:
                f.write(str(内容))
        except PermissionError:
            raise 值错误(f"没有权限写入文件: '{路径}'")


class 退出函数(内置函数):
    def __init__(self):
        super().__init__("退出")

    def __call__(self):
        raise SystemExit(0)


# ---------------------------------------------------------------------------
# 内置函数表：映射中文名称 -> 可调用实例
# ---------------------------------------------------------------------------

内置函数表: dict = {
    "打印":   打印函数(),
    "输入":   输入函数(),
    "长度":   长度函数(),
    "类型":   类型函数(),
    "整数":   整数转换函数(),
    "浮点数": 浮点数转换函数(),
    "字符串": 字符串转换函数(),
    "范围":   范围函数(),
    "绝对值": 绝对值函数(),
    "最大":   最大函数(),
    "最小":   最小函数(),
    "求和":   求和函数(),
    "排序":   排序函数(),
    "反转":   反转函数(),
    "枚举":   枚举函数(),
    "拉链":   拉链函数(),
    "读文件": 读文件函数(),
    "写文件": 写文件函数(),
    "退出":   退出函数(),
}
