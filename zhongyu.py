#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
中语 (ZhongYu) 编程语言 - 主入口 / Main Entry Point
用法 / Usage:
    python zhongyu.py 文件名.中           # 解释器模式运行 / Run in interpreter mode
    python zhongyu.py --字节码 文件名.中  # 字节码模式运行 / Run in bytecode mode
    python zhongyu.py --交互             # 交互式命令行 (REPL) / Interactive REPL
    python zhongyu.py --版本             # 显示版本信息 / Show version info
    python zhongyu.py --沙箱 目录 文件名.中  # 限制文件I/O在指定目录 / Restrict file I/O to specified directory
"""

from __future__ import annotations
import sys
import os
import traceback

# 将当前目录加入模块搜索路径
当前目录 = os.path.dirname(os.path.abspath(__file__))
if 当前目录 not in sys.path:
    sys.path.insert(0, 当前目录)

from 词法分析器 import 词法分析器
from 语法分析器 import 语法分析器
from 解释器 import 解释器
from 内置函数 import 设置沙箱目录
from 错误处理 import 中语错误

版本 = "0.1.0"


def 解释执行(源码: str):
    """使用解释器直接执行"""
    词法 = 词法分析器(源码)
    令牌列表 = 词法.分析()
    语法 = 语法分析器(令牌列表)
    程序 = 语法.解析()
    解 = 解释器()
    解.执行(程序)


def 字节码执行(源码: str):
    """编译为字节码后用虚拟机执行"""
    from 字节码编译器 import 字节码编译器
    from 虚拟机 import 虚拟机

    词法 = 词法分析器(源码)
    令牌列表 = 词法.分析()
    语法 = 语法分析器(令牌列表)
    程序 = 语法.解析()
    编译器 = 字节码编译器()
    字节码块 = 编译器.编译(程序)
    虚 = 虚拟机()
    虚.执行(字节码块)


def 交互模式():
    """交互式命令行 (REPL)"""
    print(f"中语 (ZhongYu) 交互式命令行 v{版本}")
    print("输入 '退出' 或按 Ctrl+C 退出")
    print()

    解 = 解释器()
    多行缓冲 = []
    缩进级别 = 0

    while True:
        try:
            if 缩进级别 > 0:
                提示 = "  " * 缩进级别 + "... "
            else:
                提示 = "中语> "

            行 = input(提示)

            # 退出命令
            if 行.strip() in ("退出", "quit", "exit") and 缩进级别 == 0:
                print("再见！")
                break

            # 空行在多行模式中表示结束
            if 行.strip() == "" and 多行缓冲:
                源码 = "\n".join(多行缓冲)
                多行缓冲 = []
                缩进级别 = 0
                try:
                    解释执行(源码)
                except 中语错误 as 错误:
                    print(f"错误: {错误}")
                continue

            多行缓冲.append(行)

            # 检查是否需要继续读取多行
            stripped = 行.strip()
            if stripped.endswith(":"):
                缩进级别 += 1
                continue

            # 如果不需要多行，立即执行
            if 缩进级别 == 0:
                源码 = "\n".join(多行缓冲)
                多行缓冲 = []
                try:
                    解释执行(源码)
                except 中语错误 as 错误:
                    print(f"错误: {错误}")
                except SystemExit:
                    raise
                except Exception:
                    print("错误: 执行过程中发生内部错误", file=sys.stderr)
                    traceback.print_exc(file=sys.stderr)

        except KeyboardInterrupt:
            print("\n再见！")
            break
        except EOFError:
            print("\n再见！")
            break


def 主函数():
    if len(sys.argv) < 2:
        print(__doc__)
        return

    参数 = sys.argv[1:]

    # 默认沙箱：限制文件I/O在脚本所在目录
    设置沙箱目录(当前目录)

    # 解析 --沙箱 选项
    if 参数[0] == "--沙箱":
        if len(参数) < 3:
            print("错误: --沙箱 需要指定目录和源文件")
            print("用法: python zhongyu.py --沙箱 目录 文件名.中")
            return
        设置沙箱目录(参数[1])
        参数 = 参数[1:]  # 移除 --沙箱，保留目录和后续参数

    if 参数[0] == "--版本":
        print(f"中语 (ZhongYu) v{版本}")
        return

    if 参数[0] == "--交互":
        交互模式()
        return

    if 参数[0] == "--字节码":
        if len(参数) < 2:
            print("错误: 请指定源文件")
            print("用法: python zhongyu.py --字节码 文件名.中")
            return
        文件名 = 参数[1]
        try:
            with open(文件名, encoding="utf-8") as f:
                源码 = f.read()
        except FileNotFoundError:
            print(f"错误: 找不到文件 '{文件名}'")
            return
        except Exception as e:
            print(f"错误: 读取文件失败 - {e}")
            return

        try:
            字节码执行(源码)
        except 中语错误 as 错误:
            print(f"错误: {错误}")
        except SystemExit:
            raise
        except Exception:
            print("错误: 执行过程中发生内部错误", file=sys.stderr)
            traceback.print_exc(file=sys.stderr)
        return

    # 默认：解释器模式
    文件名 = 参数[0]
    try:
        with open(文件名, encoding="utf-8") as f:
            源码 = f.read()
    except FileNotFoundError:
        print(f"错误: 找不到文件 '{文件名}'")
        return
    except Exception as e:
        print(f"错误: 读取文件失败 - {e}")
        return

    try:
        解释执行(源码)
    except 中语错误 as 错误:
        print(f"错误: {错误}")
    except SystemExit:
        raise
    except Exception:
        print("错误: 执行过程中发生内部错误", file=sys.stderr)
        traceback.print_exc(file=sys.stderr)


if __name__ == "__main__":
    主函数()
