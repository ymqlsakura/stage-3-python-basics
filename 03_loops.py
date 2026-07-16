"""
============================================================
第三课：循环 for 和 while
============================================================
循环 = 重复做一件事，直到满足条件才停。

Python 有两种循环：
  - for 循环：知道要重复多少次（遍历）
  - while 循环：不知道次数，满足条件就一直做

学完这节课，你会：
  - 用 for 遍历数字、字符串、列表
  - 用 while 做条件循环
  - 用 break / continue 控制循环
  - 写出一个"猜数字游戏"
============================================================
"""

import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


# ============================================================
# 第一部分：for 循环 — 一个一个取出来
# ============================================================

print("=" * 50)
print("🔁 第一部分：for 循环")
print("=" * 50)

# for 循环遍历"可迭代对象"——翻译成人话就是：
# "把一堆东西里的每一个，挨个拿出来看看"

# 1️⃣ range(n)：生成 0 到 n-1 的数字序列
print("\n1️⃣  range(5) — 从 0 到 4：")
for i in range(5):
    print(f"      第 {i} 次循环")

# range(start, stop)：从 start 开始，到 stop-1 结束
print("\n   range(1, 6) — 从 1 到 5：")
for i in range(1, 6):
    print(f"      数字：{i}")

# range(start, stop, step)：加步长
print("\n   range(0, 10, 2) — 0 到 9，步长 2：")
for i in range(0, 10, 2):
    print(f"      偶数：{i}")

# 2️⃣ 遍历字符串 — 把字符串的每个字符取出来
print("\n2️⃣  遍历字符串：")
name = "樱漫清澜"
for char in name:
    print(f"      字符：{char}")

# 3️⃣ 遍历列表 — 把一个列表的每个元素取出来
print("\n3️⃣  遍历列表：")
fruits = ["🍎 苹果", "🍌 香蕉", "🍊 橘子", "🍇 葡萄"]
for fruit in fruits:
    print(f"      水果：{fruit}")

# 4️⃣ enumerate() — 同时拿到序号和内容
print("\n4️⃣  enumerate() — 带序号遍历：")
for index, fruit in enumerate(fruits):
    print(f"      第 {index} 号：{fruit}")

# 注意：序号从 0 开始！计算机的习惯


# ============================================================
# 第二部分：while 循环 — 条件为真就一直做
# ============================================================

print("\n" + "=" * 50)
print("🔄 第二部分：while 循环")
print("=" * 50)

# 语法：
# while 条件:
#     (缩进) 循环体——条件为 True 就一直重复
#
# ⚠️ 必须有办法让条件变成 False，否则就是"死循环"，停不下来！
#    你在 ai_chat.py 里已经见过 while True 了，那就是死循环——用 break 退出

# 简单示例：数数
print("\n📊 简单计数：")
count = 1
while count <= 5:
    print(f"      第 {count} 次")
    count = count + 1   # 每次 +1，最终 count 变成 6，条件 6 <= 5 为 False，退出
print("   循环结束！")

# 再一个：倒计时
print("\n🚀 倒计时：")
timer = 5
while timer > 0:
    print(f"      倒计时：{timer}...")
    timer = timer - 1           # timer 每次减 1
print("   💥 发射！")


# ============================================================
# 第三部分：break 和 continue
# ============================================================

print("\n" + "=" * 50)
print("🛑 第三部分：break 和 continue")
print("=" * 50)

# break：立即跳出循环，不管条件是否还满足
# continue：跳过本次循环的剩余代码，直接开始下一次

# break 示例
print("\n🛑 break — 强行退出循环：")
for i in range(1, 11):
    if i == 5:
        print(f"      找到 {i}，退出！")
        break                       # 找到 5 就不找了，直接退出
    print(f"      检查：{i}")

# continue 示例
print("\n⏭️  continue — 跳过本次：")
for i in range(1, 8):
    if i % 2 == 0:                  # i 是偶数？
        continue                    # 跳过偶数，不打印
    print(f"      奇数：{i}")

# 你在 ai_chat.py 中已经用过它们！
# break → 退出 while True 死循环（比如 /exit）
# continue → 跳过本次，开始下一轮（比如空输入不发给 API）


# ============================================================
# 第四部分：for 和 while 怎么选？
# ============================================================

print("\n" + "=" * 50)
print("🤔 第四部分：for 还是 while？")
print("=" * 50)

print("""
   选 for，当你知道要重复多少次：
      - 打印 1 到 100
      - 遍历列表里所有水果
      - 对每个字符做处理

   选 while，当你不知道要重复多少次：
      - 用户输入 /exit 之前一直聊天（ai_chat.py）
      - 猜数字猜到对为止
      - 等某个条件变为 True

   经验法则：能确定次数 → for；不能 → while
""")


# ============================================================
# 🏆 挑战练习：猜数字游戏
# ============================================================

print("\n" + "=" * 50)
print("🏆 挑战练习：猜数字游戏")
print("=" * 50)

# 规则：
#   1. 程序心里想一个 1-100 的随机数
#   2. 用户输入猜测
#   3. 程序告诉用户：大了、小了、还是猜对了
#   4. 猜对后显示猜了几次

import random  # 导入随机数模块

# 程序心里想一个数（先固定，后面可以改成 random.randint(1, 100)）
secret_number = random.randint(1, 100)
guess_count = 0

print("\n   🎲 我想了一个 1 到 100 之间的数字，你能猜到吗？\n")

# --- 用固定数字方便理解，先注释掉随机版 ---
# 如果不想用随机，把上面 secret_number 改成 42 就行

while True:
    guess_str = input("   你猜的数字：")
    guess = int(guess_str)
    guess_count = guess_count + 1

    if guess < secret_number:
        print("   📈 太小了，往大猜！\n")
    elif guess > secret_number:
        print("   📉 太大了，往小猜！\n")
    else:
        print(f"\n   🎉 恭喜！你猜对了！答案就是 {secret_number}！")
        print(f"   你一共猜了 {guess_count} 次。")
        break        # 猜对了，退出循环

print("\n--- 第三课结束 ✅ ---")
print("你已经掌握了：for/range、while、break/continue、猜数字游戏")
