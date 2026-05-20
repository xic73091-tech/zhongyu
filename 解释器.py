# 中语 (ZhongYu) 编程语言 - 树遍历解释器 / Tree-Walking Interpreter
# 直接对AST求值执行 / Directly evaluates and executes the AST

from __future__ import annotations
from AST节点 import *
from 运行环境 import 运行环境
from 内置函数 import 内置函数表, 内置函数, _字符串方法
from 错误处理 import *
from 标准库 import 标准库模块


class 中语函数:
    """用户定义的函数（闭包）"""

    def __init__(self, 参数: list[str], 体: list, 闭包环境: 运行环境, 名称: str = "<匿名>"):
        self.参数 = 参数
        self.体 = 体
        self.闭包环境 = 闭包环境
        self.名称 = 名称

    def __repr__(self):
        return f"<函数 {self.名称}>"


class 绑定方法:
    """绑定到实例的方法"""

    def __init__(self, 函数: 中语函数, 实例):
        self.函数 = 函数
        self.实例 = 实例

    def __repr__(self):
        return f"<方法 {self.函数.名称}>"


class 中语类:
    """用户定义的类"""

    def __init__(self, 名称: str, 父类: '中语类|None', 方法: dict[str, 中语函数]):
        self.名称 = 名称
        self.父类 = 父类
        self.方法 = 方法

    def 查找方法(self, 名称: str) -> 中语函数|None:
        if 名称 in self.方法:
            return self.方法[名称]
        if self.父类:
            return self.父类.查找方法(名称)
        return None

    def __repr__(self):
        return f"<类 {self.名称}>"


class 中语实例:
    """类的实例"""

    def __init__(self, 类: 中语类):
        self.类 = 类
        self.属性: dict = {}

    def __repr__(self):
        return f"<{self.类.名称} 实例>"


class _列表方法(内置函数):
    """列表方法的安全包装，通过白名单检查。"""
    def __init__(self, 名称, 列表, 方法, 参数数量):
        super().__init__(名称)
        self._列表 = 列表
        self._方法 = 方法
        self._参数数量 = 参数数量

    def __call__(self, *args):
        if len(args) != self._参数数量:
            raise 参数错误(f"'{self.名称}' 期望 {self._参数数量} 个参数，但得到 {len(args)} 个")
        return self._方法(*args)


# 比较运算符映射
比较运算映射 = {
    "等于": lambda a, b: a == b,
    "不等于": lambda a, b: a != b,
    "大于": lambda a, b: a > b,
    "小于": lambda a, b: a < b,
    "大于等于": lambda a, b: a >= b,
    "小于等于": lambda a, b: a <= b,
}


_最大调用深度 = 500

class 解释器:
    """树遍历解释器"""

    def __init__(self):
        self.全局环境 = 运行环境()
        self._调用深度 = 0
        self._注册内置函数()

    def _注册内置函数(self):
        # 注册内置函数
        for 名称, 函数 in 内置函数表.items():
            self.全局环境.定义变量(名称, 函数)

        # 注册标准库模块（作为特殊变量）
        for 模块名, 模块 in 标准库模块.items():
            self.全局环境.定义变量(模块名, 模块)

    def 执行(self, 程序: 程序节点):
        """执行整个程序"""
        try:
            for 语句 in 程序.语句:
                self.执行语句(语句, self.全局环境)
        except (返回信号, 断信号, 继续信号):
            pass

    def 执行语句(self, 语句: 语句节点, 环境: 运行环境):
        """执行单条语句"""
        if isinstance(语句, 定义语句节点):
            self._执行定义(语句, 环境)
        elif isinstance(语句, 赋值语句节点):
            self._执行赋值(语句, 环境)
        elif isinstance(语句, 增强赋值语句节点):
            self._执行增强赋值(语句, 环境)
        elif isinstance(语句, 如果语句节点):
            self._执行如果(语句, 环境)
        elif isinstance(语句, 当循环节点):
            self._执行当循环(语句, 环境)
        elif isinstance(语句, 对于循环节点):
            self._执行对于循环(语句, 环境)
        elif isinstance(语句, 对于范围循环节点):
            self._执行对于范围循环(语句, 环境)
        elif isinstance(语句, 函数定义节点):
            self._执行函数定义(语句, 环境)
        elif isinstance(语句, 返回语句节点):
            self._执行返回(语句, 环境)
        elif isinstance(语句, 类定义节点):
            self._执行类定义(语句, 环境)
        elif isinstance(语句, 表达式语句节点):
            self.求值(语句.表达式, 环境)
        elif isinstance(语句, 导入语句节点):
            self._执行导入(语句, 环境)
        elif isinstance(语句, 尝试捕获节点):
            self._执行尝试捕获(语句, 环境)
        elif isinstance(语句, 抛出语句节点):
            self._执行抛出(语句, 环境)
        elif isinstance(语句, 断语句节点):
            raise 断信号()
        elif isinstance(语句, 继续语句节点):
            raise 继续信号()

    # ============================================================
    # 语句执行
    # ============================================================

    def _执行定义(self, 节点: 定义语句节点, 环境: 运行环境):
        值 = None
        if 节点.初始值:
            值 = self.求值(节点.初始值, 环境)
        环境.定义变量(节点.名称, 值)

    def _执行赋值(self, 节点: 赋值语句节点, 环境: 运行环境):
        值 = self.求值(节点.值, 环境)
        目标 = 节点.目标

        if isinstance(目标, 标识符节点):
            环境.设置变量(目标.名称, 值)
        elif isinstance(目标, 索引访问节点):
            对象 = self.求值(目标.对象, 环境)
            索引 = self.求值(目标.索引, 环境)
            对象[索引] = 值
        elif isinstance(目标, 属性访问节点):
            对象 = self.求值(目标.对象, 环境)
            if isinstance(对象, 中语实例):
                对象.属性[目标.属性] = 值
            elif isinstance(对象, dict):
                对象[目标.属性] = 值
            else:
                raise 属性错误(f"无法设置属性 '{目标.属性}'", 节点.行号)
        else:
            raise 语法错误("无效的赋值目标", 节点.行号)

    def _执行增强赋值(self, 节点: 增强赋值语句节点, 环境: 运行环境):
        值 = self.求值(节点.值, 环境)
        目标 = 节点.目标

        if isinstance(目标, 标识符节点):
            旧值 = 环境.获取变量(目标.名称)
        elif isinstance(目标, 索引访问节点):
            对象 = self.求值(目标.对象, 环境)
            索引 = self.求值(目标.索引, 环境)
            旧值 = 对象[索引]
        else:
            raise 语法错误("无效的赋值目标", 节点.行号)

        运算符 = 节点.运算符
        if 运算符 == "+=":
            新值 = 旧值 + 值
        elif 运算符 == "-=":
            新值 = 旧值 - 值
        elif 运算符 == "*=":
            新值 = 旧值 * 值
        elif 运算符 == "/=":
            新值 = 旧值 / 值
        else:
            raise 运行时错误(f"未知的增强赋值运算符: {运算符}", 节点.行号)

        if isinstance(目标, 标识符节点):
            环境.设置变量(目标.名称, 新值)
        elif isinstance(目标, 索引访问节点):
            对象[索引] = 新值

    def _执行如果(self, 节点: 如果语句节点, 环境: 运行环境):
        条件值 = self.求值(节点.条件, 环境)
        if 条件值:
            新环境 = 运行环境(环境)
            for 语句 in 节点.真分支:
                self.执行语句(语句, 新环境)
            return

        for 否则如果条件, 否则如果体 in 节点.否则如果列表:
            条件值 = self.求值(否则如果条件, 环境)
            if 条件值:
                新环境 = 运行环境(环境)
                for 语句 in 否则如果体:
                    self.执行语句(语句, 新环境)
                return

        if 节点.否则分支:
            新环境 = 运行环境(环境)
            for 语句 in 节点.否则分支:
                self.执行语句(语句, 新环境)

    def _执行当循环(self, 节点: 当循环节点, 环境: 运行环境):
        while self.求值(节点.条件, 环境):
            新环境 = 运行环境(环境)
            try:
                for 语句 in 节点.体:
                    self.执行语句(语句, 新环境)
            except 断信号:
                break
            except 继续信号:
                continue

    def _执行对于循环(self, 节点: 对于循环节点, 环境: 运行环境):
        可迭代 = self.求值(节点.可迭代, 环境)
        if not hasattr(可迭代, '__iter__'):
            raise 类型错误(f"'{类型函数(可迭代)}' 不可迭代", 节点.行号)

        for 元素 in 可迭代:
            环境.定义变量(节点.变量, 元素)
            try:
                新环境 = 运行环境(环境)
                for 语句 in 节点.体:
                    self.执行语句(语句, 新环境)
            except 断信号:
                break
            except 继续信号:
                continue

    def _执行对于范围循环(self, 节点: 对于范围循环节点, 环境: 运行环境):
        起始 = self.求值(节点.起始, 环境)
        结束 = self.求值(节点.结束, 环境)

        if not isinstance(起始, int) or not isinstance(结束, int):
            raise 类型错误("范围的起始和结束必须是整数", 节点.行号)

        for i in range(起始, 结束):
            环境.定义变量(节点.变量, i)
            try:
                新环境 = 运行环境(环境)
                for 语句 in 节点.体:
                    self.执行语句(语句, 新环境)
            except 断信号:
                break
            except 继续信号:
                continue

    def _执行函数定义(self, 节点: 函数定义节点, 环境: 运行环境):
        函数 = 中语函数(节点.参数, 节点.体, 环境, 节点.名称)
        环境.定义变量(节点.名称, 函数)

    def _执行返回(self, 节点: 返回语句节点, 环境: 运行环境):
        值 = None
        if 节点.值:
            值 = self.求值(节点.值, 环境)
        raise 返回信号(值)

    def _执行类定义(self, 节点: 类定义节点, 环境: 运行环境):
        父类 = None
        if 节点.父类:
            父类值 = 环境.获取变量(节点.父类)
            if not isinstance(父类值, 中语类):
                raise 类型错误(f"'{节点.父类}' 不是类", 节点.行号)
            父类 = 父类值

        方法表 = {}
        for 方法节点 in 节点.方法:
            方法 = 中语函数(方法节点.参数, 方法节点.体, 环境, 方法节点.名称)
            方法表[方法节点.名称] = 方法

        类对象 = 中语类(节点.名称, 父类, 方法表)
        环境.定义变量(节点.名称, 类对象)

    def _执行导入(self, 节点: 导入语句节点, 环境: 运行环境):
        模块名 = 节点.模块
        if 模块名 in 标准库模块:
            环境.定义变量(模块名, 标准库模块[模块名])
        else:
            raise 值错误(f"找不到模块 '{模块名}'", 节点.行号)

    def _执行尝试捕获(self, 节点: 尝试捕获节点, 环境: 运行环境):
        try:
            新环境 = 运行环境(环境)
            for 语句 in 节点.尝试体:
                self.执行语句(语句, 新环境)
        except (返回信号, 断信号, 继续信号):
            raise
        except 中语错误 as 错误:
            捕获环境 = 运行环境(环境)
            if 节点.捕获变量:
                捕获环境.定义变量(节点.捕获变量, str(错误))
            for 语句 in 节点.捕获体:
                self.执行语句(语句, 捕获环境)

    def _执行抛出(self, 节点: 抛出语句节点, 环境: 运行环境):
        值 = self.求值(节点.值, 环境)
        raise 运行时错误(str(值), 节点.行号)

    # ============================================================
    # 表达式求值
    # ============================================================

    def 求值(self, 节点: 表达式节点, 环境: 运行环境):
        """对表达式求值，返回结果"""
        if isinstance(节点, 整数字面量):
            return 节点.值
        elif isinstance(节点, 浮点数字面量):
            return 节点.值
        elif isinstance(节点, 字符串字面量):
            return 节点.值
        elif isinstance(节点, 布尔字面量):
            return 节点.值
        elif isinstance(节点, 空字面量):
            return None
        elif isinstance(节点, 标识符节点):
            return 环境.获取变量(节点.名称)
        elif isinstance(节点, 二元运算节点):
            return self._求值二元运算(节点, 环境)
        elif isinstance(节点, 一元运算节点):
            return self._求值一元运算(节点, 环境)
        elif isinstance(节点, 比较运算节点):
            return self._求值比较运算(节点, 环境)
        elif isinstance(节点, 逻辑运算节点):
            return self._求值逻辑运算(节点, 环境)
        elif isinstance(节点, 函数调用节点):
            return self._求值函数调用(节点, 环境)
        elif isinstance(节点, 索引访问节点):
            return self._求值索引访问(节点, 环境)
        elif isinstance(节点, 属性访问节点):
            return self._求值属性访问(节点, 环境)
        elif isinstance(节点, 列表字面量节点):
            return [self.求值(元素, 环境) for 元素 in 节点.元素]
        elif isinstance(节点, 字典字面量节点):
            return {self.求值(键, 环境): self.求值(值, 环境) for 键, 值 in 节点.键值对}
        elif isinstance(节点, 函数定义节点):
            return 中语函数(节点.参数, 节点.体, 环境, 节点.名称)
        else:
            raise 运行时错误(f"未知的表达式类型: {type(节点).__name__}")

    def _求值二元运算(self, 节点: 二元运算节点, 环境: 运行环境):
        左 = self.求值(节点.左, 环境)
        右 = self.求值(节点.右, 环境)

        try:
            if 节点.运算符 == "+":
                return 左 + 右
            elif 节点.运算符 == "-":
                return 左 - 右
            elif 节点.运算符 == "*":
                if isinstance(左, str) and isinstance(右, int) and 右 > 1_000_000:
                    raise 值错误(f"字符串乘法次数过大: {右}", 节点.行号)
                if isinstance(右, str) and isinstance(左, int) and 左 > 1_000_000:
                    raise 值错误(f"字符串乘法次数过大: {左}", 节点.行号)
                return 左 * 右
            elif 节点.运算符 == "/":
                if 右 == 0:
                    raise 零除错误("除以零", 节点.行号)
                return 左 / 右
            elif 节点.运算符 == "//":
                if 右 == 0:
                    raise 零除错误("除以零", 节点.行号)
                return 左 // 右
            elif 节点.运算符 == "%":
                if 右 == 0:
                    raise 零除错误("除以零", 节点.行号)
                return 左 % 右
            elif 节点.运算符 == "**":
                if isinstance(右, int) and 右 > 10000:
                    raise 值错误(f"指数过大: {右}，最大允许 10000", 节点.行号)
                if isinstance(左, int) and isinstance(右, int) and 左 > 1 and 右 > 0:
                    # 预估结果位数，防止内存爆炸
                    import math
                    位数 = 右 * math.log10(左) if 左 > 0 else 0
                    if 位数 > 1_000_000:
                        raise 值错误(f"幂运算结果过大（约 {位数:.0f} 位数）", 节点.行号)
                return 左 ** 右
            else:
                raise 运行时错误(f"未知的运算符: {节点.运算符}", 节点.行号)
        except 零除错误:
            raise
        except 中语错误:
            raise
        except TypeError as e:
            raise 类型错误(str(e), 节点.行号)

    def _求值一元运算(self, 节点: 一元运算节点, 环境: 运行环境):
        操作数 = self.求值(节点.操作数, 环境)
        if 节点.运算符 == "-":
            return -操作数
        elif 节点.运算符 == "非":
            return not 操作数
        else:
            raise 运行时错误(f"未知的一元运算符: {节点.运算符}", 节点.行号)

    def _求值比较运算(self, 节点: 比较运算节点, 环境: 运行环境):
        左 = self.求值(节点.左, 环境)
        右 = self.求值(节点.右, 环境)
        运算函数 = 比较运算映射.get(节点.运算符)
        if 运算函数:
            return 运算函数(左, 右)
        raise 运行时错误(f"未知的比较运算符: {节点.运算符}", 节点.行号)

    def _求值逻辑运算(self, 节点: 逻辑运算节点, 环境: 运行环境):
        左 = self.求值(节点.左, 环境)
        if 节点.运算符 == "并且":
            if not 左:
                return 左
            return self.求值(节点.右, 环境)
        elif 节点.运算符 == "或者":
            if 左:
                return 左
            return self.求值(节点.右, 环境)
        raise 运行时错误(f"未知的逻辑运算符: {节点.运算符}", 节点.行号)

    def _求值函数调用(self, 节点: 函数调用节点, 环境: 运行环境):
        函数 = self.求值(节点.函数, 环境)
        参数 = [self.求值(arg, 环境) for arg in 节点.参数]

        if self._调用深度 >= _最大调用深度:
            raise 运行时错误(f"调用深度超过限制 ({_最大调用深度})，可能存在无限递归", 节点.行号)
        self._调用深度 += 1

        try:
            if isinstance(函数, 中语函数):
                # 用户定义的函数
                if len(参数) != len(函数.参数):
                    raise 参数错误(
                        f"函数 '{函数.名称}' 期望 {len(函数.参数)} 个参数，但得到 {len(参数)} 个",
                        节点.行号
                    )
                函数环境 = 运行环境(函数.闭包环境)
                for i, 参数名 in enumerate(函数.参数):
                    函数环境.定义变量(参数名, 参数[i])
                try:
                    for 语句 in 函数.体:
                        self.执行语句(语句, 函数环境)
                    return None
                except 返回信号 as 信号:
                    return 信号.值

            elif isinstance(函数, 绑定方法):
                # 绑定方法：自动传入self
                方法 = 函数.函数
                实例 = 函数.实例
                if len(参数) != len(方法.参数):
                    raise 参数错误(
                        f"方法 '{方法.名称}' 期望 {len(方法.参数)} 个参数，但得到 {len(参数)} 个",
                        节点.行号
                    )
                方法环境 = 运行环境(方法.闭包环境)
                方法环境.定义变量("自身", 实例)
                for i, 参数名 in enumerate(方法.参数):
                    方法环境.定义变量(参数名, 参数[i])
                try:
                    for 语句 in 方法.体:
                        self.执行语句(语句, 方法环境)
                    return None
                except 返回信号 as 信号:
                    return 信号.值

            elif isinstance(函数, 中语类):
                # 类的构造：创建实例
                实例 = 中语实例(函数)
                初始化方法 = 函数.查找方法("初始化")
                if 初始化方法:
                    if len(参数) != len(初始化方法.参数):
                        raise 参数错误(
                            f"初始化方法期望 {len(初始化方法.参数)} 个参数，但得到 {len(参数)} 个",
                            节点.行号
                        )
                    初始化环境 = 运行环境(初始化方法.闭包环境)
                    初始化环境.定义变量("自身", 实例)
                    for i, 参数名 in enumerate(初始化方法.参数):
                        初始化环境.定义变量(参数名, 参数[i])
                    try:
                        for 语句 in 初始化方法.体:
                            self.执行语句(语句, 初始化环境)
                    except 返回信号:
                        pass
                return 实例

            elif isinstance(函数, 内置函数):
                # 内置函数（安全包装）
                try:
                    return 函数(*参数)
                except (中语错误, 返回信号, 断信号, 继续信号):
                    raise
                except Exception as e:
                    raise 运行时错误(f"内置函数调用失败", 节点.行号)

            else:
                raise 类型错误(f"'{类型(函数).__name__}' 不可调用", 节点.行号)

        finally:
            self._调用深度 -= 1

    def _求值索引访问(self, 节点: 索引访问节点, 环境: 运行环境):
        对象 = self.求值(节点.对象, 环境)
        索引 = self.求值(节点.索引, 环境)

        try:
            return 对象[索引]
        except KeyError:
            raise 值错误(f"键 '{索引}' 不存在", 节点.行号)
        except IndexError:
            raise 索引错误(f"索引 {索引} 越界", 节点.行号)
        except TypeError:
            raise 类型错误(f"'{对象}' 不支持索引访问", 节点.行号)

    def _求值属性访问(self, 节点: 属性访问节点, 环境: 运行环境):
        对象 = self.求值(节点.对象, 环境)

        if isinstance(对象, 中语实例):
            if 节点.属性 in 对象.属性:
                return 对象.属性[节点.属性]
            方法 = 对象.类.查找方法(节点.属性)
            if 方法:
                return 绑定方法(方法, 对象)
            raise 属性错误(f"'{对象.类.名称}' 没有属性 '{节点.属性}'", 节点.行号)

        elif isinstance(对象, dict):
            if 节点.属性 in 对象:
                return 对象[节点.属性]
            raise 属性错误(f"字典没有键 '{节点.属性}'", 节点.行号)

        elif isinstance(对象, 中语类):
            方法 = 对象.查找方法(节点.属性)
            if 方法:
                return 方法
            raise 属性错误(f"'{对象.名称}' 没有属性 '{节点.属性}'", 节点.行号)

        elif isinstance(对象, list):
            # 列表方法
            if 节点.属性 == "追加":
                return _列表方法("追加", 对象, lambda x: 对象.append(x), 1)
            elif 节点.属性 == "插入":
                return _列表方法("插入", 对象, lambda i, x: 对象.insert(i, x), 2)
            elif 节点.属性 == "移除":
                return _列表方法("移除", 对象, lambda x: 对象.remove(x), 1)
            elif 节点.属性 == "弹出":
                return _列表方法("弹出", 对象, lambda: 对象.pop(), 0)
            elif 节点.属性 == "长度":
                return len(对象)
            raise 属性错误(f"列表没有属性 '{节点.属性}'", 节点.行号)

        elif isinstance(对象, str):
            # 字符串方法
            if 节点.属性 == "长度":
                return len(对象)
            elif 节点.属性 == "大写":
                return 对象.upper()
            elif 节点.属性 == "小写":
                return 对象.lower()
            elif 节点.属性 == "去空白":
                return 对象.strip()
            elif 节点.属性 == "分割":
                return _字符串方法("分割", lambda sep=None: 对象.split(sep), None)
            elif 节点.属性 == "替换":
                return _字符串方法("替换", lambda old, new: 对象.replace(old, new), 2)
            elif 节点.属性 == "包含":
                return _字符串方法("包含", lambda sub: sub in 对象, 1)
            elif 节点.属性 == "开头":
                return _字符串方法("开头", lambda prefix: 对象.startswith(prefix), 1)
            elif 节点.属性 == "结尾":
                return _字符串方法("结尾", lambda suffix: 对象.endswith(suffix), 1)
            elif 节点.属性 == "连接":
                return _字符串方法("连接", lambda lst: 对象.join(lst), 1)
            raise 属性错误(f"字符串没有属性 '{节点.属性}'", 节点.行号)

        else:
            raise 属性错误(f"'{对象}' 没有属性 '{节点.属性}'", 节点.行号)


# 类型函数（用于错误信息）
def 类型函数(值):
    if 值 is None:
        return "空"
    if isinstance(值, bool):
        return "布尔"
    if isinstance(值, int):
        return "整数"
    if isinstance(值, float):
        return "浮点数"
    if isinstance(值, str):
        return "字符串"
    if isinstance(值, list):
        return "列表"
    if isinstance(值, dict):
        return "字典"
    if callable(值):
        return "函数"
    return type(值).__name__
