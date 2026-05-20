# 中语 (ZhongYu) 编程语言 - 错误处理模块 / Error Handling
# 定义所有中文异常类层次 / Defines the Chinese exception class hierarchy


class 中语错误(Exception):
    """所有中语错误的基类"""

    def __init__(self, 消息: str, 行号: int = 0, 列号: int = 0):
        self.行号 = 行号
        self.列号 = 列号
        if 行号 > 0:
            super().__init__(f"第{行号}行 第{列号}列: {消息}")
        else:
            super().__init__(消息)


class 词法错误(中语错误):
    """词法分析阶段的错误"""
    pass


class 语法错误(中语错误):
    """语法分析阶段的错误"""
    pass


class 名称错误(中语错误):
    """变量名未定义"""
    pass


class 类型错误(中语错误):
    """类型不匹配"""
    pass


class 值错误(中语错误):
    """值不合法"""
    pass


class 索引错误(中语错误):
    """索引越界"""
    pass


class 零除错误(中语错误):
    """除以零"""
    pass


class 属性错误(中语错误):
    """属性不存在"""
    pass


class 参数错误(中语错误):
    """函数参数错误"""
    pass


class 运行时错误(中语错误):
    """运行时错误"""
    pass


# 控制流信号（不是错误，用于实现控制流）
class 返回信号(Exception):
    """函数返回信号"""

    def __init__(self, 值=None):
        self.值 = 值


class 断信号(Exception):
    """循环中断信号"""
    pass


class 继续信号(Exception):
    """循环继续信号"""
    pass
