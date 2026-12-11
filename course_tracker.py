"""网课进度追踪器

记录「5 门网课看到第几集」，数据存在同目录下的 courses.json 里。

运行：python course_tracker.py
"""

import json
from pathlib import Path
from datetime import date
import math

# 数据文件固定在「这个 .py 所在的文件夹」，不受工作目录影响
DATA = Path(__file__).parent / "courses.json"


# =====================================================================
# 数据层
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

def load_data():
    if not DATA.exists():
        print("（还没有 courses.json，先用一份初始数据；保存之后才会真正建文件）")
        return default_data()
    try:
        return json.loads(DATA.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        print("（警告：courses.json 内容坏了，当成空数据）")
        return default_data()

def save_data(data:dict):
    data["updated"] = date.today().isoformat()
    DATA.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")

# =====================================================================
# 业务层
# =====================================================================
def print_menu() -> None:
    print("\n===== 网课进度追踪器 =====")
    print("1. 列出所有课程")
    print("2. 更新进度")
    print("3. 总览统计")
    print("4. 保存并退出")
    print("==========================")

def show_list(data:dict):
    courses = data["courses"]
    print(f"{'课程':<10}{'已看':>4}{'总集':>6}{'进度':>7}{'剩余':>6}")
    print("-" * 46)
    for key , info in courses.items():
        total:int = info["total"]
        watched:int = info["watched"]
        pct = watched/total * 100 if total else 0
        rest = total - watched
        mark = " ***" if info["required"] else ""

        print(f"{info['name']:<12}{watched:>6}{total:>8}{pct:>8.1f}%{rest:>8}{mark}")

def show_stat(data :dict):
    courses = data["courses"]
    print("=======总览=======")
    goal : int = data["weekly_goal"]
    req_need = 0
    all_need = 0

    req_watched = 0
    all_watched = 0
    for key,info in courses.items():
        all_need += info["total"]
        all_watched += info["watched"]
        if info["required"]:
            req_need += info["total"]
            req_watched += info["watched"]

    all_rest = all_need - all_watched
    req_rest = req_need - req_watched

    try:
        req_speed = math.ceil(req_rest / goal)
        all_speed = math.ceil(all_rest / goal)
    except ZeroDivisionError:
        print("请先设置每周目标")
        return

    print(f"全部：{all_need}集，已看{all_watched}集，剩余{all_rest}集")
    print(f"tips:按照每周{goal}集看，还需{all_speed}周")
    print(f"必看：{req_need}集，已看{req_watched}集，剩余{req_rest}集")
    print(f"tips:按照每周{goal}集看，还需{req_speed}周")

def update_course(data: dict, key: str, value: str):
    courses = data["courses"]
    if key not in courses:
        print("没有这个课")
        return
    old = courses[key]["watched"]
    if value.startswith('+'):
        new_num = old + int(value[1:])
    else:
        new_num = int(value)
    new_num = max(0, min(new_num, courses[key]["total"]))
    courses[key]["watched"] = new_num
    print(f"已更新：{old} → {new_num} 集")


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
