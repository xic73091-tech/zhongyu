# 中语 (ZhongYu) 编程语言 - 字节码定义 / Bytecode Definitions
# 定义操作码、指令和字节码块 / Defines opcodes, instructions, and bytecode blocks

from __future__ import annotations
import enum
import dataclasses


class 操作码(enum.Enum):
    """字节码操作码"""
    # 栈操作
    推入常量 = 0     # 推入常量池中的值
    弹出 = 1         # 弹出栈顶
    复制顶部 = 2     # 复制栈顶值

    # 变量操作
    加载变量 = 10    # 从当前作用域加载变量
    存储变量 = 11    # 存储变量到当前作用域
    加载全局 = 12    # 从全局作用域加载
    存储全局 = 13    # 存储到全局作用域
    加载内置 = 14    # 加载内置函数

    # 算术运算
    加法 = 20
    减法 = 21
    乘法 = 22
    除法 = 23
    整除 = 24
    取余 = 25
    幂 = 26
    取负 = 27

    # 比较
    等于比较 = 30
    不等于比较 = 31
    大于比较 = 32
    小于比较 = 33
    大于等于比较 = 34
    小于等于比较 = 35

    # 逻辑
    逻辑与 = 40
    逻辑或 = 41
    逻辑非 = 42

    # 控制流
    跳转 = 50       # 无条件跳转 (参数: 目标地址)
    假跳转 = 51     # 条件为假时跳转 (参数: 目标地址)
    真跳转 = 52     # 条件为真时跳转 (参数: 目标地址)
    调用函数 = 53    # 调用函数 (参数: 参数个数)
    返回 = 54       # 从函数返回

    # 数据结构
    创建列表 = 60    # 创建列表 (参数: 元素个数)
    创建字典 = 61    # 创建字典 (参数: 键值对个数)
    索引加载 = 62    # obj[index]
    索引存储 = 63    # obj[index] = value
    属性加载 = 64    # obj.attr
    属性存储 = 65    # obj.attr = value

    # 闭包
    创建闭包 = 70    # 用栈顶的字节码块和当前环境创建闭包

    # 异常处理
    配置尝试 = 80    # 设置 try 处理器 (参数: catch 块地址)
    弹出处理器 = 81  # 正常退出 try 块，移除处理器
    抛出异常 = 82    # 抛出栈顶值作为异常

    # 其他
    空操作 = 99      # 空操作 (占位)


@dataclasses.dataclass
class 指令:
    """单条字节码指令"""
    操作码: 操作码
    参数: object = None    # 常量索引、变量名、跳转地址等
    行号: int = 0          # 源码行号（用于错误报告）

    def __repr__(self):
        if self.参数 is not None:
            return f"{self.操作码.name}({self.参数})"
        return self.操作码.name


class 字节码块:
    """字节码块（对应一个函数或主程序）"""

    def __init__(self, 名称: str = "<主程序>"):
        self.名称 = 名称
        self.指令列表: list[指令] = []
        self.常量池: list[object] = []
        self.参数数量: int = 0
        self.局部变量: list[str] = []

    def 添加指令(self, 操作码: 操作码, 参数: object = None, 行号: int = 0):
        """添加一条指令"""
        self.指令列表.append(指令(操作码, 参数, 行号))
        return len(self.指令列表) - 1  # 返回指令索引

    def 添加常量(self, 值: object) -> int:
        """添加常量到常量池，返回索引"""
        # 避免重复（使用缓存字典加速查找）
        键 = (type(值), 值) if not isinstance(值, (list, dict)) else None
        if 键 is not None and hasattr(self, '_常量索引') and 键 in self._常量索引:
            return self._常量索引[键]
        if not hasattr(self, '_常量索引'):
            self._常量索引 = {}
        if len(self.常量池) >= 100_000:
            raise ValueError("常量池过大，超过 100,000 条目限制")
        索引 = len(self.常量池)
        self.常量池.append(值)
        if 键 is not None:
            self._常量索引[键] = 索引
        return 索引

    def 获取当前地址(self) -> int:
        """获取当前指令地址（下一条指令的索引）"""
        return len(self.指令列表)

    def 修改指令参数(self, 索引: int, 参数: object):
        """修改已有指令的参数（用于跳转修补）"""
        self.指令列表[索引] = 指令(
            self.指令列表[索引].操作码,
            参数,
            self.指令列表[索引].行号
        )

class 字节码闭包:
    """闭包：字节码块 + 捕获的环境"""

    def __init__(self, 块: 字节码块, 捕获环境):
        self.块 = 块
        self.捕获环境 = 捕获环境

    def __repr__(self):
        return f"<闭包 '{self.块.名称}'>"


    def 反汇编(self) -> str:
        """反汇编字节码为可读文本"""
        行 = [f"=== 字节码块: {self.名称} ==="]
        行.append(f"参数数量: {self.参数数量}")
        行.append(f"局部变量: {self.局部变量}")
        行.append(f"常量池: {self.常量池}")
        行.append("--- 指令 ---")
        for i, 指令 in enumerate(self.指令列表):
            前缀 = "  " if 指令.操作码 != 操作码.跳转 and 指令.操作码 != 操作码.假跳转 else "->"
            if 指令.参数 is not None:
                行.append(f"{前缀} {i:4d}  {指令.操作码.name:12s} {指令.参数}")
            else:
                行.append(f"{前缀} {i:4d}  {指令.操作码.name}")
        return "\n".join(行)
