"""网课进度追踪器

记录「5 门网课看到第几集」，数据存在同目录下的 courses.json 里。

运行：python course_tracker.py
"""

import json
from datetime import date
from pathlib import Path

# 数据文件固定在「这个 .py 所在的文件夹」，不受工作目录影响
DATA = Path(__file__).parent / "courses.json"


# =====================================================================
# 数据层（已经写好了，你只要看懂）
# =====================================================================

def default_data() -> dict:
    """一份初始结构：5 门课，都还没开始看。"""
    return {
        "weekly_goal": 9,
        "updated": "2026-12-09",
        "courses": {
            "mysql": {"name": "MySQL", "total": 195, "watched": 0, "required": True},
            "fastapi": {"name": "FastAPI", "total": 68, "watched": 0, "required": True},
            "rag": {"name": "RAG 实战", "total": 67, "watched": 0, "required": True},
            "agent": {"name": "Agent 旅行", "total": 95, "watched": 0, "required": False},
            "langgraph": {"name": "LangGraph", "total": 193, "watched": 0, "required": False},
        },
    }


def load_data() -> dict:
    """读数据。文件不存在、或者内容坏了，都返回默认结构，绝不崩。"""
    if not DATA.exists():
        print("（还没有 courses.json，先用一份初始数据；保存之后才会真正建文件）")
        return default_data()

    try:
        return json.loads(DATA.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        print("（警告：courses.json 内容坏了，当成空数据）")
        return default_data()


def save_data(data: dict) -> None:
    """写回文件。"""
    # 保存时把日期刷成今天，不然 updated 永远停在写死的那天
    data["updated"] = date.today().isoformat()
    DATA.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


# =====================================================================
# 业务层（这三个要你自己写）
# =====================================================================

def show_list(data: dict) -> None:
    """列出所有课和进度。

    建议的表格形状（不用完全一样）：

        课程            已看    总集      进度    剩余
        ------------------------------------------------
        MySQL              0     195      0.0%     195  *必看
        FastAPI            0      68      0.0%      68  *必看
        ...

    提示：
      · 课程在 data["courses"] 里，用 .items() 遍历
      · 百分比 = watched / total * 100，注意 total 为 0 的情况
      · 剩余 = total - watched
      · required 为 True 的后面加个标记
      · 中文字符占两个显示宽度，用 {x:>6} 不会完全对齐 —— 先不纠结
    """
    print("【TODO】show_list 还没写")
    print("       data['courses'] 里共有", len(data["courses"]), "门课")


def update_course(data: dict, key: str, value: str) -> None:
    """更新进度。

    参数：
        key   —— 课程键名，比如 "rag"
        value —— 可能是 "+5"（加 5 集），也可能是 "30"（直接设成 30）

    要做的事：
        1. 课程不存在 -> 提示一句，直接 return
        2. value 以 '+' 开头 -> 取后面部分转 int，累加
           否则 -> 直接 int(value)，覆盖
        3. 结果不能小于 0，也不能超过 total（用 max / min 卡住）
        4. 写进 data，但**先别存盘**（main 里统一存）

    提示：
        if value.startswith("+"):
            n = int(value[1:])          # 去掉 '+' 再转
            new = courses[key]["watched"] + n
        else:
            new = int(value)
    """
    print("【TODO】update_course 还没写")
    print(f"       收到了 key={key!r}, value={value!r}")


def show_stat(data: dict) -> None:
    """总览统计。

    要算出来的东西：
        · 全部：总集数、已看、剩余
        · 只算必看（required 为 True）的：总集数、已看、剩余
        · 按 weekly_goal 算：必看剩余还要几周（向上取整）

    提示：
        · 累加用循环，别手写五个加法
        · 向上取整：import math; math.ceil(x)
          或者 (a + b - 1) // b
        · weekly_goal 为 0 时别除以零
    """
    print("【TODO】show_stat 还没写")
    print("       weekly_goal =", data["weekly_goal"])


# =====================================================================
# 界面层（已经写好了）
# =====================================================================

def print_menu() -> None:
    print("\n===== 网课进度追踪器 =====")
    print("1. 列出所有课程")
    print("2. 更新进度")
    print("3. 总览统计")
    print("4. 保存并退出")
    print("==========================")


def main() -> None:
    data = load_data()

    while True:
        print_menu()
        choice = input("选择：").strip()

        if choice == "1":
            show_list(data)

        elif choice == "2":
            key = input("课程键名（mysql / fastapi / rag / agent / langgraph）：").strip()
            value = input("进度（+5 表示加 5 集，或直接输入集数）：").strip()
            update_course(data, key, value)

        elif choice == "3":
            show_stat(data)

        elif choice == "4":
            save_data(data)
            print("已保存，再见。")
            break

        else:
            print("没有这个选项。")


if __name__ == "__main__":
    main()
