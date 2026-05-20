# 中语 / ZhongYu

> A Chinese programming language with Python-like features, supporting both interpreter and bytecode VM execution.
>
> 一种类 Python 的中文编程语言，支持解释器和字节码虚拟机两种执行模式。

![Version](https://img.shields.io/badge/version-0.1.0-blue)
![Python](https://img.shields.io/badge/python-3.10+-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

---

## 简介 / Introduction

**中文：** 中语是一门全中文的编程语言，语法简洁、动态类型、缩进敏感。支持闭包、类与继承、异常处理、标准库等现代编程语言特性。提供解释器和字节码编译器两种执行方式，同一源码可在两种模式下交叉验证。

**English:** ZhongYu is a fully Chinese programming language with clean syntax, dynamic typing, and indentation-based scoping. It supports closures, classes with inheritance, exception handling, and a standard library. Two execution modes—tree-walking interpreter and stack-based bytecode VM—allow cross-validation of the same source code.

---

## 特性 / Features

| Feature | Description |
|---|---|
| 全中文关键字 | All-Chinese keywords |
| 缩进语法 | Indentation-based syntax, like Python |
| 动态类型 | Dynamic typing |
| 闭包与高阶函数 | Closures and higher-order functions |
| 类与单继承 | Classes with single inheritance |
| 异常处理 | Exception handling: 尝试/捕获/抛出 |
| 标准库 | Standard library: math, random, time |
| 双执行模式 | Dual execution modes: interpreter + bytecode VM |
| 文件 I/O 沙箱 | Sandboxed file I/O |
| 调用深度限制 | Call depth limit: 500 |
| 资源限制 | Resource limits on collections, string operations, exponentiation |

---

## 快速开始 / Quick Start

### 安装 / Installation

```bash
git clone https://github.com/xic73091-tech/zhongyu.git
cd zhongyu
# Requires Python 3.10+
```

### 运行示例 / Run Examples

```bash
# 解释器模式 / Interpreter mode
python zhongyu.py 示例/你好世界.中

# 字节码模式 / Bytecode mode
python zhongyu.py --字节码 示例/你好世界.中

# 交互式命令行 / Interactive REPL
python zhongyu.py --交互

# 沙箱模式 / Sandbox mode (restrict file I/O)
python zhongyu.py --沙箱 ./sandbox 示例/排序.中
```

---

## 关键字对照表 / Keyword Reference

| 类别 / Category | 中语 / ZhongYu | Python |
|---|---|---|
| 变量 / Variable | `定义` / `让` | `let` / `var` |
| 条件 / Conditional | `如果` / `否则如果` / `否则` | `if` / `elif` / `else` |
| 循环 / Loop | `当` / `对于` / `在...中` / `从...到` | `while` / `for` / `in` / `range` |
| 函数 / Function | `函数` / `返回` | `def` / `return` |
| 逻辑 / Logic | `并且` / `或者` / `非` | `and` / `or` / `not` |
| 比较 / Compare | `等于` / `不等于` / `大于` / `小于` | `==` / `!=` / `>` / `<` |
| 布尔 / Boolean | `真` / `假` / `空` | `True` / `False` / `None` |
| 流控 / Flow | `断` / `继续` | `break` / `continue` |
| 异常 / Exception | `尝试` / `捕获` / `抛出` | `try` / `except` / `raise` |
| 类 / Class | `类` / `继承` | `class` / `extends` |

---

## 架构 / Architecture

```
源码 (.中) / Source (.中)
    │
    ▼
词法分析器 / Lexer (词法分析器.py)
    │
    ▼
语法分析器 / Parser (语法分析器.py)
    │
    ▼
AST (AST节点.py)
    ├──▶ 解释器 / Interpreter (解释器.py) ──▶ 直接执行 / Direct execution
    │
    └──▶ 字节码编译器 / Bytecode Compiler (字节码编译器.py)
              │
              ▼
         虚拟机 / VM (虚拟机.py) ──▶ 栈式执行 / Stack-based execution
```

---

## 示例代码 / Example Code

### 你好世界 / Hello World

```
打印("你好，世界！")
```

### 斐波那契 / Fibonacci

```
函数 斐波那契(n):
    如果 n 小于等于 1:
        返回 n
    返回 斐波那契(n - 1) + 斐波那契(n - 2)

对于 i 在 范围(10) 中:
    打印("斐波那契(", i, ") =", 斐波那契(i))
```

### 类与继承 / Classes and Inheritance

```
类 形状:
    函数 初始化(self, 名称):
        self.名称 = 名称

    函数 描述(self):
        打印("我是", self.名称)

类 圆 形状:
    函数 初始化(self, 半径):
        继承.初始化(self, "圆")
        self.半径 = 半径
```

---

## 安全特性 / Security Features

- **沙箱文件 I/O** / Sandboxed file I/O: `读文件`/`写文件` 限制在指定目录内
- **调用深度限制** / Call depth limit: 500 层，防止无限递归
- **资源限制** / Resource limits: 字符串乘法、集合操作、幂运算均有上限
- **标准库不可变** / Immutable standard library: FrozenDict 防止运行时篡改
- **可调用白名单** / Callable whitelist: 只有内置函数和用户函数可被调用
- **常量池限制** / Constant pool limit: 100,000 条目上限

---

## 项目结构 / Project Structure

```
zhongyu/
├── zhongyu.py           # 主入口 / Main entry point
├── 词法分析器.py         # 词法分析器 / Lexer
├── 语法分析器.py         # 语法分析器 / Parser
├── AST节点.py            # AST 节点定义 / AST node definitions
├── 解释器.py             # 树遍历解释器 / Tree-walking interpreter
├── 字节码.py             # 字节码定义 / Bytecode definitions
├── 字节码编译器.py       # 字节码编译器 / Bytecode compiler
├── 虚拟机.py             # 栈式虚拟机 / Stack-based VM
├── 运行环境.py           # 运行环境 / Runtime environment
├── 内置函数.py           # 内置函数 / Built-in functions
├── 标准库.py             # 标准库 / Standard library
├── 错误处理.py           # 错误处理 / Error handling
├── 示例/                 # 示例程序 / Examples
│   ├── 你好世界.中       # Hello World
│   ├── 斐波那契.中       # Fibonacci
│   ├── 排序.中           # Sorting
│   ├── 猜数字.中         # Number guessing game
│   ├── 类示例.中         # Classes demo
│   ├── 函数式.中         # Functional programming
│   └── 异常处理.中       # Exception handling
└── 测试/                 # 测试 / Tests
    ├── 测试词法.py       # Lexer tests
    └── 测试解释器.py     # Interpreter tests
```

---

## 许可证 / License

[MIT License](LICENSE) - Copyright (c) 2026 ZhongYu Contributors
