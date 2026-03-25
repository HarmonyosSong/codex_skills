#!/usr/bin/env python3
from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from textwrap import dedent


@dataclass(frozen=True)
class PhaseSpec:
    number: int
    slug: str
    title: str
    objective: str
    prerequisites: list[str]
    concepts: list[str]
    example_title: str
    example_code: str
    common_mistakes: list[str]
    warmups: list[str]
    core_exercises: list[str]
    challenge: str
    self_checks: list[str]
    exit_criteria: list[str]
    langchain_link: str


PHASES = {
    1: PhaseSpec(
        number=1,
        slug="python-data-and-flow",
        title="Python 数据与流程控制",
        objective="读懂并写出包含变量、基本类型、条件判断和循环的小脚本。",
        prerequisites=["无需前置知识。"],
        concepts=[
            "变量和赋值",
            "int、float、str、bool",
            "if / elif / else",
            "for / while",
            "input() 和类型转换",
            "缩进决定代码块",
        ],
        example_title="根据年龄判断票价等级",
        example_code=dedent(
            """
            age_text = input("请输入年龄: ")
            age = int(age_text)

            if age < 6:
                price = 0
            elif age < 18:
                price = 30
            else:
                price = 60

            for label in ["年龄", "票价"]:
                print(label)

            print(f"最终票价: {price}")
            """
        ).strip(),
        common_mistakes=[
            "把 `=` 和 `==` 混用。",
            "忘记缩进，导致条件或循环体不属于预期代码块。",
            "直接把输入的字符串拿去做数字比较。",
        ],
        warmups=[
            "写一个脚本，输入一个分数，输出“及格”或“不及格”。",
            "写一个循环，打印 1 到 10 的平方。",
        ],
        core_exercises=[
            "输入 5 个数字，统计其中大于 10 的个数。",
            "实现一个简单菜单：输入 `1` 输出 `开始`，输入 `2` 输出 `退出`，否则输出 `无效选择`。",
        ],
        challenge="做一个“本周消费统计”小脚本，循环录入每天的消费金额，最后输出总金额和平均金额。",
        self_checks=[
            "我能看懂 if/elif/else 的执行路径。",
            "我能说清楚变量里存的是什么值。",
            "我知道为什么输入通常要先做类型转换。",
        ],
        exit_criteria=[
            "独立写出带条件分支和循环的小程序。",
            "读代码时不会再被缩进和基本类型卡住。",
            "知道变量、比较、循环分别在做什么。",
        ],
        langchain_link="LangChain 代码外层仍然是普通 Python。先把流程控制看顺，后面读框架代码时才不会每一行都陌生。",
    ),
    2: PhaseSpec(
        number=2,
        slug="functions-modules-files-exceptions",
        title="函数、模块、文件与异常",
        objective="把代码拆成可复用函数，能读写文本和 JSON 文件，并处理常见输入错误。",
        prerequisites=["完成第 1 阶段，或已经能写基本条件和循环。"],
        concepts=[
            "def、参数、返回值",
            "模块和 import",
            "with open(...)",
            "文本文件与 JSON 文件",
            "try / except / finally",
        ],
        example_title="读取 JSON 资料并更新年龄",
        example_code=dedent(
            """
            import json

            def load_profile(path):
                with open(path, "r", encoding="utf-8") as file:
                    return json.load(file)

            def save_profile(path, profile):
                with open(path, "w", encoding="utf-8") as file:
                    json.dump(profile, file, ensure_ascii=False, indent=2)

            profile = load_profile("profile.json")
            profile["age"] += 1
            save_profile("profile.json", profile)
            print(profile["age"])
            """
        ).strip(),
        common_mistakes=[
            "函数里只 `print()` 不 `return`，后续代码无法复用结果。",
            "打开文件后忘记关闭，或不使用 `with`。",
            "用 `except:` 把所有错误一把抓，定位问题变难。",
        ],
        warmups=[
            "写一个函数，接收两个数字并返回较大值。",
            "把一段重复的打印逻辑提取成函数。",
        ],
        core_exercises=[
            "创建 `math_utils.py`，实现加减乘除函数，并在另一个文件中导入使用。",
            "把一个字典写入 `student.json`，再读回来并修改其中一个字段。",
        ],
        challenge="做一个“学生资料管理”脚本：读取 JSON，新增一个技能字段，处理年龄输入错误，再把结果写回文件。",
        self_checks=[
            "我能区分 `print` 和 `return` 的用途。",
            "我知道什么时候该用文本文件，什么时候该用 JSON。",
            "我能用异常处理用户输入错误，而不是让程序直接崩溃。",
        ],
        exit_criteria=[
            "会把重复逻辑封装成函数。",
            "能在两个 Python 文件之间拆分和导入代码。",
            "能完成基本文件读写和异常处理。",
        ],
        langchain_link="框架代码经常把逻辑拆在多个模块里，还会读取配置文件和 JSON 数据。这一阶段是在补读框架代码最常见的地基。",
    ),
    3: PhaseSpec(
        number=3,
        slug="collections-and-data-transformations",
        title="容器、字符串与数据转换",
        objective="熟练操作列表、字典和字符串，把一种数据结构改造成另一种数据结构。",
        prerequisites=["完成第 2 阶段，或已经能写函数并读写 JSON。"],
        concepts=[
            "list、dict、set、tuple",
            "遍历嵌套数据",
            "切片和字符串方法",
            "列表推导式和字典推导式",
            "JSON 形状的数据转换",
        ],
        example_title="把消息列表整理成角色统计",
        example_code=dedent(
            """
            messages = [
                {"role": "system", "content": "You are helpful."},
                {"role": "user", "content": "Explain JSON."},
                {"role": "assistant", "content": "JSON is structured text."},
            ]

            counts = {}
            for message in messages:
                role = message["role"]
                counts[role] = counts.get(role, 0) + 1

            preview = [item["content"][:12] for item in messages]
            print(counts)
            print(preview)
            """
        ).strip(),
        common_mistakes=[
            "循环时搞混列表元素和字典键。",
            "修改列表的同时遍历同一个列表。",
            "不知道当前变量里是单个元素还是整个容器。",
        ],
        warmups=[
            "统计一个句子里每个单词出现的次数。",
            "把一个姓名列表转换成大写新列表。",
        ],
        core_exercises=[
            "给定一个学生列表，每个学生都有姓名和分数，输出平均分和最高分学生。",
            "给定嵌套字典，提取其中的城市和技能列表。",
        ],
        challenge="模拟一组聊天消息数据，提取每种角色数量、每条消息长度、以及最长消息的内容预览。",
        self_checks=[
            "我能快速判断某个变量当前是列表、字典还是字符串。",
            "我能用推导式简化简单的数据处理逻辑。",
            "我能读懂嵌套 JSON 的结构并取出需要的字段。",
        ],
        exit_criteria=[
            "能对列表和字典做中小规模的数据整理。",
            "不再害怕嵌套的 JSON 或配置数据。",
            "能把复杂数据拆开看清楚。",
        ],
        langchain_link="LangChain 里的 prompt、message、metadata、tool output，本质上大量都是列表和字典转换。",
    ),
    4: PhaseSpec(
        number=4,
        slug="classes-and-abstractions",
        title="类与可复用抽象",
        objective="读懂和编写基础类代码，理解对象如何保存状态并暴露行为。",
        prerequisites=["完成第 3 阶段，或已经能熟练处理函数和数据结构。"],
        concepts=[
            "class 和 __init__",
            "实例属性与实例方法",
            "self 的含义",
            "组合优先于继承",
            "小型状态对象设计",
        ],
        example_title="实现一个简单的聊天记录容器",
        example_code=dedent(
            """
            class ChatHistory:
                def __init__(self):
                    self.messages = []

                def add(self, role, content):
                    self.messages.append({"role": role, "content": content})

                def latest(self):
                    if not self.messages:
                        return None
                    return self.messages[-1]

            history = ChatHistory()
            history.add("user", "What is LangChain?")
            history.add("assistant", "A framework for LLM workflows.")
            print(history.latest())
            """
        ).strip(),
        common_mistakes=[
            "忘记在方法参数里写 `self`。",
            "把类属性和实例属性混为一谈。",
            "为了简单需求也强行上继承，导致结构更绕。",
        ],
        warmups=[
            "把一个“图书”字典改写成 `Book` 类。",
            "写一个 `Counter` 类，支持 `add()` 和 `reset()`。",
        ],
        core_exercises=[
            "实现一个 `BankAccount` 类，支持存款、取款和余额查询。",
            "实现一个 `PromptBuilder` 类，接收模板并生成最终字符串。",
        ],
        challenge="做一个 `TaskManager` 类，内部保存任务列表，提供新增任务、标记完成、列出未完成任务的方法。",
        self_checks=[
            "我能解释一个对象内部保存了什么状态。",
            "我能从类代码里看懂数据是在哪个方法里被修改的。",
            "我知道什么时候用类比只写函数更合适。",
        ],
        exit_criteria=[
            "能写出一个小型状态类。",
            "能读懂简单类的初始化、调用和状态变化。",
            "不再把 `self` 当成神秘语法。",
        ],
        langchain_link="很多框架 API 都是“配置一个对象，再调用它的方法”。读懂类，才能读懂框架对象。",
    ),
    5: PhaseSpec(
        number=5,
        slug="framework-style-python",
        title="框架常见 Python 特性",
        objective="看懂让库代码显得更“密”的那些 Python 特性。",
        prerequisites=["完成第 4 阶段，或已经能读懂普通类代码。"],
        concepts=[
            "装饰器",
            "*args 和 **kwargs",
            "迭代器与生成器",
            "上下文管理器",
            "typing 和 dataclass",
        ],
        example_title="用装饰器记录函数调用",
        example_code=dedent(
            """
            from dataclasses import dataclass
            from typing import Callable

            def log_call(fn: Callable):
                def wrapper(*args, **kwargs):
                    print(f"calling {fn.__name__}")
                    return fn(*args, **kwargs)
                return wrapper

            @dataclass
            class Message:
                role: str
                content: str

            @log_call
            def build_message(role, content):
                return Message(role=role, content=content)

            print(build_message("user", "Explain decorators"))
            """
        ).strip(),
        common_mistakes=[
            "把类型提示误以为运行时强校验。",
            "分不清 `yield` 和 `return`。",
            "看到 `*args`、`**kwargs` 就停止跟踪参数流向。",
        ],
        warmups=[
            "阅读一个带类型提示的函数，解释每个参数和返回值的含义。",
            "写一个生成器，逐个返回列表中的元素平方值。",
        ],
        core_exercises=[
            "实现一个装饰器，为任意函数打印开始和结束日志。",
            "把一个普通数据类改写成 `@dataclass`。",
        ],
        challenge="实现一个上下文管理器，进入时打印“开始记录”，退出时打印“结束记录”，并在 `with` 代码块里执行一段业务逻辑。",
        self_checks=[
            "我能把装饰器还原成“函数包函数”的模型。",
            "我能解释 `*args` 和 `**kwargs` 只是参数打包方式。",
            "我能读懂基础类型提示，不再直接跳过。",
        ],
        exit_criteria=[
            "能基本读懂带装饰器和类型提示的代码。",
            "能解释生成器、上下文管理器的大致用途。",
            "看到 dataclass、Callable、list[str] 这类写法不会卡住。",
        ],
        langchain_link="框架源码里最容易让初学者停下来的，往往不是业务逻辑，而是这些 Python 语言特性。",
    ),
    6: PhaseSpec(
        number=6,
        slug="project-plumbing",
        title="项目结构、配置与应用胶水代码",
        objective="理解真实 Python 项目如何组织、配置、调用外部服务，并做基础测试。",
        prerequisites=["完成第 5 阶段，或已经能读懂大多数单文件 Python 代码。"],
        concepts=[
            "脚本与包结构",
            "虚拟环境和 pip",
            "环境变量",
            "HTTP / JSON 基础",
            "logging 和 pytest",
            "sync / async 基础认识",
        ],
        example_title="从环境变量读取配置并准备请求体",
        example_code=dedent(
            """
            import json
            import os

            api_key = os.getenv("DEMO_API_KEY", "missing")
            payload = {
                "model": "demo-model",
                "messages": [{"role": "user", "content": "hello"}],
            }

            print("api key loaded:", api_key != "missing")
            print(json.dumps(payload, ensure_ascii=False, indent=2))
            """
        ).strip(),
        common_mistakes=[
            "把密钥直接写进代码。",
            "分不清脚本入口和可复用模块。",
            "看到 async/await 就当成完全不同的语言。",
        ],
        warmups=[
            "解释一个项目里 `requirements.txt` 或 `pyproject.toml` 的作用。",
            "写一个脚本，从环境变量里读取用户名并打印欢迎语。",
        ],
        core_exercises=[
            "把当前小练习拆成包结构，至少包含一个 `utils` 模块和一个入口文件。",
            "为一个函数写 2 到 3 个 pytest 用例，覆盖正常输入和异常输入。",
        ],
        challenge="做一个“假想 LLM API 请求准备器”：从环境变量读取 key，组装消息列表和请求体，记录日志，再把请求体保存到 JSON 文件。",
        self_checks=[
            "我知道为什么配置项不应该硬编码。",
            "我能说明一个目录为什么是包、一个文件为什么是入口。",
            "我能大概读懂 sync 和 async 函数的区别。",
        ],
        exit_criteria=[
            "能理解小型 Python 项目的基本目录结构。",
            "能处理环境变量、配置和基础测试。",
            "能读懂与外部服务交互的胶水代码。",
        ],
        langchain_link="LangChain 项目通常不只有框架代码，还会掺杂配置、模型参数、网络调用、日志和测试。",
    ),
    7: PhaseSpec(
        number=7,
        slug="langchain-reading-bridge",
        title="LangChain 阅读桥接",
        objective="把已经学过的 Python 概念映射到 LangChain 常见概念上，能读懂简单示例的输入、处理和输出流。",
        prerequisites=["完成第 6 阶段，或已经能读懂多文件 Python 项目并理解常见类型提示。"],
        concepts=[
            "Prompt 只是模板和字符串格式化",
            "Message 只是有结构的数据对象",
            "Runnable / chain 只是把多个步骤串起来",
            "Parser 是输出后处理",
            "Retriever 是“取上下文”的角色",
            "Callbacks / tracing 是观察执行过程的工具",
        ],
        example_title="用普通 Python 模拟 prompt -> model -> parser 流程",
        example_code=dedent(
            """
            def format_prompt(topic: str) -> str:
                return f"请用三句话解释 {topic}"

            def fake_model(prompt: str) -> str:
                return f"模型收到: {prompt}"

            def parse_output(raw: str) -> list[str]:
                return raw.split(":", maxsplit=1)

            prompt = format_prompt("LangChain Runnable")
            raw = fake_model(prompt)
            result = parse_output(raw)
            print(result)
            """
        ).strip(),
        common_mistakes=[
            "把框架 API 看成“魔法”，不去追踪输入和输出。",
            "分不清哪部分是普通 Python，哪部分是库封装。",
            "只看函数名，不看数据类型在每一步怎么变化。",
        ],
        warmups=[
            "给一段 LangChain 风格的示例代码，先只画出数据流，不急着理解全部 API。",
            "把一个 prompt -> model -> parser 过程用普通函数手写一遍。",
        ],
        core_exercises=[
            "阅读一个简化的链式调用示例，标出输入、处理中间态、输出。",
            "把消息列表、prompt 模板、模型调用结果分别用你熟悉的 Python 数据结构表示出来。",
        ],
        challenge="选一个真实 LangChain Quickstart 例子，写一份注释版拆解：哪部分是模板、哪部分是模型、哪部分是输出处理、哪部分仍然只是 Python。",
        self_checks=[
            "我能用普通 Python 语言解释一个简单 LangChain 例子的执行过程。",
            "我能指出框架 API 之外的普通 Python 部分。",
            "我知道继续深入时该优先看什么：数据流、类型、配置、调用顺序。",
        ],
        exit_criteria=[
            "能大致看懂简单 LangChain 教程和示例代码。",
            "看到链式调用时，能还原成多个普通 Python 步骤。",
            "知道后续继续深挖源码时该如何拆解阅读。",
        ],
        langchain_link="这一阶段就是本路线的目标本身：把“看不懂框架”拆回“看得懂的普通 Python + 少量新 API 概念”。",
    ),
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate per-phase study markdown for the Python-to-LangChain roadmap."
    )
    parser.add_argument("--phase", type=int, required=True, choices=sorted(PHASES))
    parser.add_argument(
        "--output-root",
        default="langchain-study",
        help="Directory that will contain 学习路线总览.md and phase folders.",
    )
    parser.add_argument(
        "--goal",
        default="按阶段学习 Python，最终能大致看懂 LangChain 的教程、示例代码和常见源码结构。",
        help="Overall study goal shown in 学习路线总览.md.",
    )
    parser.add_argument(
        "--focus",
        default="",
        help="Optional custom focus for the current stage.",
    )
    parser.add_argument(
        "--learner-notes",
        default="",
        help="Optional notes about current weaknesses, mistakes, or constraints.",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing markdown files if they already exist.",
    )
    return parser.parse_args()


def build_optional_section(title: str, content: str) -> str:
    if not content.strip():
        return ""
    return f"\n\n## {title}\n\n{content.strip()}\n"


def bullet_list(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items)


def numbered_list(items: list[str]) -> str:
    return "\n".join(f"{index}. {item}" for index, item in enumerate(items, start=1))


def build_teaching_md(spec: PhaseSpec, focus: str, learner_notes: str) -> str:
    content = (
        f"# 第 {spec.number} 阶段教学：{spec.title}\n\n"
        "## 本阶段目标\n\n"
        f"{spec.objective}\n\n"
        "## 前置知识\n\n"
        f"{bullet_list(spec.prerequisites)}\n\n"
        "## 核心知识点\n\n"
        f"{bullet_list(spec.concepts)}\n\n"
        "## 示例代码\n\n"
        f"### {spec.example_title}\n\n"
        f"```python\n{spec.example_code}\n```\n\n"
        "建议学习方式：\n\n"
        "1. 先逐行读代码，不急着运行。\n"
        "2. 说清楚每个变量里是什么数据。\n"
        "3. 修改一两个值，观察输出如何变化。\n\n"
        "## 常见错误\n\n"
        f"{bullet_list(spec.common_mistakes)}\n\n"
        "## 和 LangChain 的关系\n\n"
        f"{spec.langchain_link}\n\n"
        "## 完成标准\n\n"
        f"{bullet_list(spec.exit_criteria)}"
    )
    return content + build_optional_section("本阶段定制重点", focus) + build_optional_section(
        "学员当前备注", learner_notes
    )


def build_exercise_md(spec: PhaseSpec, focus: str, learner_notes: str) -> str:
    content = (
        f"# 第 {spec.number} 阶段练习：{spec.title}\n\n"
        "## 热身练习\n\n"
        f"{numbered_list(spec.warmups)}\n\n"
        "## 核心练习\n\n"
        f"{numbered_list(spec.core_exercises)}\n\n"
        "## 综合练习\n\n"
        f"1. {spec.challenge}\n\n"
        "## 自查标准\n\n"
        f"{bullet_list(spec.self_checks)}\n\n"
        "## 选做题\n\n"
        "- 找一段与你当前阶段相关的现有 Python 代码，逐行写注释，说明每一段在做什么。\n"
        "- 把本阶段示例代码重写一遍，变量名和输出文案自行调整，但逻辑保持正确。"
    )
    return content + build_optional_section("练习定制重点", focus) + build_optional_section(
        "练习注意事项", learner_notes
    )


def build_progress_md(spec: PhaseSpec) -> str:
    return (
        f"# 第 {spec.number} 阶段学习进度：{spec.title}\n\n"
        "## 当前状态\n\n"
        "- [ ] 未开始\n"
        "- [ ] 学习中\n"
        "- [ ] 已完成\n\n"
        "## 开始日期\n\n"
        "-\n\n"
        "## 完成日期\n\n"
        "-\n\n"
        "## 已掌握\n\n"
        f"{bullet_list([f'[ ] {item}' for item in spec.concepts])}\n\n"
        "## 待加强\n\n"
        "- [ ] 暂无\n\n"
        "## 练习完成情况\n\n"
        "- [ ] 热身练习完成\n"
        "- [ ] 核心练习完成\n"
        "- [ ] 综合练习完成\n\n"
        "## 卡住的问题\n\n"
        "- \n\n"
        "## 是否进入下一阶段\n\n"
        f"{bullet_list([f'[ ] {item}' for item in spec.exit_criteria])}\n\n"
        "## 下一次学习建议\n\n"
        "- 先复盘本阶段示例代码，再继续做一道综合练习或代码讲解题。\n"
        "- 如果仍卡住，优先回看“常见错误”和自己写下的卡点。"
    )


def build_overview_md(goal: str, current_phase: int) -> str:
    rows = []
    for number, spec in PHASES.items():
        status = "当前阶段" if number == current_phase else "待学习"
        rows.append(f"| {number} | {spec.title} | {status} |")
    rows_text = "\n".join(rows)

    return (
        "# 学习路线总览\n\n"
        "## 总目标\n\n"
        f"{goal}\n\n"
        "## 当前阶段\n\n"
        f"第 {current_phase} 阶段：{PHASES[current_phase].title}\n\n"
        "## 路线图表格\n\n"
        "| 阶段 | 主题 | 状态 |\n"
        "| --- | --- | --- |\n"
        f"{rows_text}\n\n"
        "## 已完成阶段\n\n"
        "- 暂未填写\n\n"
        "## 当前阻塞点\n\n"
        "- 暂未填写\n\n"
        "## 下一阶段建议\n\n"
        "- 完成当前阶段的 `教学.md`、`练习.md`、`学习进度.md` 后，再决定是否进入下一阶段。"
    )


def write_text(path: Path, content: str, overwrite: bool) -> None:
    if path.exists() and not overwrite:
        print(f"[SKIP] {path}")
        return
    path.write_text(content + "\n", encoding="utf-8")
    print(f"[OK] {path}")


def main() -> None:
    args = parse_args()
    spec = PHASES[args.phase]

    output_root = Path(args.output_root).expanduser().resolve()
    output_root.mkdir(parents=True, exist_ok=True)

    phase_dir = output_root / f"phase-{spec.number:02d}-{spec.slug}"
    phase_dir.mkdir(parents=True, exist_ok=True)

    overview_path = output_root / "学习路线总览.md"
    teaching_path = phase_dir / "教学.md"
    exercise_path = phase_dir / "练习.md"
    progress_path = phase_dir / "学习进度.md"

    write_text(overview_path, build_overview_md(args.goal, spec.number), args.overwrite)
    write_text(teaching_path, build_teaching_md(spec, args.focus, args.learner_notes), args.overwrite)
    write_text(exercise_path, build_exercise_md(spec, args.focus, args.learner_notes), args.overwrite)
    write_text(progress_path, build_progress_md(spec), args.overwrite)


if __name__ == "__main__":
    main()
