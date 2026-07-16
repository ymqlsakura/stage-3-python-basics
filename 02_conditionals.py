"""
============================================================
第二课：条件判断 if / elif / else
============================================================
条件判断 = 如果 A 成立，做 X；否则如果 B 成立，做 Y；否则做 Z。

你已经在 ai_chat.py 里见过它了——判断用户输入的命令。
这节课把它彻底搞懂。

学完这节课，你会：
  - 用比较运算符判断大小
  - 用 if / elif / else 分支处理不同情况
  - 写出一个"成绩评级"程序
============================================================
"""

import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


# ============================================================
# 第一部分：比较运算符 — 产生 True / False
# ============================================================

print("=" * 50)
print("⚖️  第一部分：比较运算符")
print("=" * 50)

# 比较运算符返回布尔值（True 或 False）
# 就是"问一个问题，回答是或否"

a = 10
b = 5
c = 10

print(f"\n   a = {a}, b = {b}, c = {c}\n")

print(f"   a == b   ({a} 等于 {b} 吗？)  → {a == b}")     # False
print(f"   a == c   ({a} 等于 {c} 吗？)  → {a == c}")     # True
print(f"   a != b   ({a} 不等于 {b} 吗？) → {a != b}")    # True
print(f"   a > b    ({a} 大于 {b} 吗？)  → {a > b}")      # True
print(f"   a < b    ({a} 小于 {b} 吗？)  → {a < b}")      # False
print(f"   a >= c   ({a} 大于等于 {c} 吗？) → {a >= c}")  # True
print(f"   a <= b   ({a} 小于等于 {b} 吗？) → {a <= b}")  # False

# ⚠️ 注意：== 是比较，= 是赋值，完全不同的两个东西！
# x = 5    ← 把 5 放进 x
# x == 5   ← 问：x 等于 5 吗？


# ============================================================
# 第二部分：if 语句 — 最基本的条件判断
# ============================================================

print("\n" + "=" * 50)
print("🚦 第二部分：if — 如果条件成立，就执行")
print("=" * 50)

# 语法结构：
# if 条件:
#     (缩进 4 格) 条件为 True 时执行的代码
#
# ⚠️ Python 靠缩进来判断代码块的范围，必须严格对齐！

weather = "晴天"

print(f"\n   今天天气：{weather}")

if weather == "晴天":
    print("   ☀️  带墨镜出门！")       # 条件成立，执行这行

if weather == "下雨":
    print("   🌧️  带伞出门！")        # 条件不成立，跳过这行

print("   出发啦！")                    # 不管条件成不成立，都会执行


# 再看看数字的判断
score = 85
print(f"\n   你的分数：{score}")

if score >= 60:
    print("   ✅ 及格了！")

if score >= 90:
    print("   🌟 优秀！")              # 这条不会执行，因为 85 < 90


# ============================================================
# 第三部分：if / else — 二选一
# ============================================================

print("\n" + "=" * 50)
print("🔀 第三部分：if / else — 二选一")
print("=" * 50)

# 语法：
# if 条件:
#     条件为 True → 走这里
# else:
#     条件为 False → 走这里
# （两个分支必走一个，不会都不走）

age = 16
print(f"\n   年龄：{age} 岁")

if age >= 18:
    print("   🍺 可以买酒")
else:
    print("   🧃 只能买饮料")

# 再试一个
has_ticket = False
print(f"\n   有票吗？{has_ticket}")

if has_ticket:
    print("   🎬 请进电影院")
else:
    print("   🚫 先去买票吧")


# ============================================================
# 第四部分：if / elif / else — 多选一
# ============================================================

print("\n" + "=" * 50)
print("🎯 第四部分：if / elif / else — 多选一")
print("=" * 50)

# 语法：
# if 条件A:
#     走这里
# elif 条件B:
#     走这里
# elif 条件C:
#     走这里
# else:          ← 可选的"兜底"
#     都不满足 → 走这里
#
# ⚠️ 从上到下依次检查，第一个为 True 的就执行，后面的跳过

time_of_day = 14  # 下午 2 点

print(f"\n   现在时间：{time_of_day}:00")

if time_of_day < 6:
    print("   🌙 凌晨好")
elif time_of_day < 12:
    print("   🌅 上午好")
elif time_of_day < 14:
    print("   ☀️  中午好")
elif time_of_day < 18:
    print("   🌤️  下午好")
else:
    print("   🌙 晚上好")

# 跟着走一遍：
# time_of_day = 14
# 第一个 if: 14 < 6?  False → 跳过
# 第二个 elif: 14 < 12? False → 跳过
# 第三个 elif: 14 < 14? False → 跳过
# 第四个 elif: 14 < 18? True → 执行 "下午好"，后面的 else 不执行


# ============================================================
# 第五部分：嵌套和组合
# ============================================================

print("\n" + "=" * 50)
print("🧩 第五部分：组合条件")
print("=" * 50)

# and：两边都为 True 才为 True
# or ：任意一边为 True 就为 True
# not：取反，True 变 False，False 变 True

temperature = 28
is_raining = False

print(f"\n   温度：{temperature}°C，下雨：{is_raining}")

# and 示例：两个条件都要满足
if temperature > 25 and not is_raining:
    print("   🏊 又热又不下雨——去游泳！")

# or 示例：一个条件满足就行
has_umbrella = True
if is_raining or has_umbrella:
    print("   ☂️  下雨或者有伞——能出门")

# not 示例：取反
door_locked = False
if not door_locked:
    print("   🚪 门没锁，可以进")


# ============================================================
# 🏆 挑战练习：成绩评级
# ============================================================

print("\n" + "=" * 50)
print("🏆 挑战练习：成绩评级器")
print("=" * 50)
print()

# 评级规则：
#   90-100  → A（优秀）
#   80-89   → B（良好）
#   70-79   → C（中等）
#   60-69   → D（及格）
#   0-59    → F（不及格）
#
# 你的任务：把下面的 ?? 条件补全，让程序能正确评级

# --- 先运行看看正确的版本 ---
score_str = input("   请输入你的分数（0-100）：")
score = int(score_str)

print(f"\n   你的分数：{score}")

if score >= 90:
    print("   评级：A — 优秀 🌟")
elif score >= 80:
    print("   评级：B — 良好 👍")
elif score >= 70:
    print("   评级：C — 中等 📚")
elif score >= 60:
    print("   评级：D — 及格 ✅")
else:
    print("   评级：F — 不及格，继续加油 💪")

# 🤔 思考题：为什么 elif score >= 80 不用写成 elif score >= 80 and score < 90？
# 答案：因为 if score >= 90 已经把 ≥90 的情况"拦截"了！
# 能走到 elif score >= 80 的，分数一定 < 90，所以不需要重复写 and score < 90

print("\n--- 第二课结束 ✅ ---")
print("你已经掌握了：比较运算符、if/elif/else、and/or/not 组合")
