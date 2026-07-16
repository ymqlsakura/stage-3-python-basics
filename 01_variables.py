"""
============================================================
第一课：变量和数据类型
============================================================
变量 = 一个有名字的"盒子"，里面可以放数据。
数据类型 = 盒子里放的是什么东西（文字？数字？真假？）

学完这节课，你会：
  - 创建变量，存不同的数据
  - 用 type() 查变量的类型
  - 用 input() 接收用户输入
  - 写出一个"年龄计算器"
============================================================
"""

# --- Windows 终端 UTF-8 编码修复（每个 Python 文件的标准开头）---
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


# ============================================================
# 第一部分：四种基本数据类型
# ============================================================

print("=" * 50)
print("📦 第一部分：四种基本数据类型")
print("=" * 50)

# 1️⃣ 字符串 str — 文字信息
#    特点：用引号包起来，单引号 '' 或双引号 "" 都可以
print("\n1️⃣  字符串（str）— 文字")

name = "樱漫清澜"          # 你的名字，存进变量 name
greeting = '你好！'         # 单引号也行
empty_string = ""           # 空字符串，什么都没有

print(f"   name 变量的值：{name}")
print(f"   name 的类型：{type(name)}")        # type() 查看变量的类型
print(f"   greeting 的值：{greeting}")
print(f"   empty_string 的值：'{empty_string}'（空字符串，看不到但存在）")


# 2️⃣ 整数 int — 整数数字
#    特点：没有小数点，可以是正数、负数、零
print("\n2️⃣  整数（int）— 没有小数点的数字")

age = 25                    # 年龄
year = 2026                 # 年份
negative = -10              # 负数也行
zero = 0                    # 零也是整数

print(f"   age 的值：{age}")
print(f"   age 的类型：{type(age)}")
print(f"   year 的值：{year}")
print(f"   negative 的值：{negative}")
print(f"   zero 的值：{zero}")


# 3️⃣ 浮点数 float — 带小数点的数字
#    特点：有小数点
print("\n3️⃣  浮点数（float）— 有小数点的数字")

pi = 3.14159                # 圆周率
height = 1.75               # 身高（米）
price = 9.99                # 价格
temperature = -2.5          # 负的也可以

print(f"   pi 的值：{pi}")
print(f"   pi 的类型：{type(pi)}")
print(f"   height 的值：{height}")
print(f"   temperature 的值：{temperature}")


# 4️⃣ 布尔值 bool — 真或假
#    只有两个值：True（真）和 False（假）
print("\n4️⃣  布尔值（bool）— 只有 True 或 False")

is_student = True           # 是学生吗？是
is_teacher = False          # 是老师吗？否
has_github = True           # 有 GitHub 吗？有！

print(f"   is_student 的值：{is_student}")
print(f"   is_student 的类型：{type(is_student)}")
print(f"   is_teacher 的值：{is_teacher}")


# ============================================================
# 第二部分：变量之间的运算
# ============================================================

print("\n" + "=" * 50)
print("🔧 第二部分：变量之间的运算")
print("=" * 50)

# 数字运算
print("\n📐 数学运算：")
a = 10
b = 3

print(f"   a = {a}, b = {b}")
print(f"   加法 a + b = {a + b}")        # 13
print(f"   减法 a - b = {a - b}")        # 7
print(f"   乘法 a * b = {a * b}")        # 30
print(f"   除法 a / b = {a / b}")        # 3.333...（注意：除法结果永远是 float！）
print(f"   整除 a // b = {a // b}")      # 3（去掉小数部分，向下取整）
print(f"   取余 a % b = {a % b}")        # 1（10 ÷ 3 = 3 余 1）
print(f"   幂 a ** b = {a ** b}")        # 1000（10 的 3 次方）

# 字符串运算
print("\n📝 字符串运算：")
first_name = "樱漫"
last_name = "清澜"

full_name = first_name + last_name       # + 号拼接字符串
print(f"   拼接：{first_name} + {last_name} = {full_name}")

repeated = "哈" * 5                      # * 号重复字符串
print(f"   重复：'哈' * 5 = {repeated}")

# ⚠️ 类型转换：不同类

# ⚠️ 类型转换：不同类型不能混用！
print("\n🔄 类型转换：")
num_str = "123"
# print(num_str + 1)          # ❌ 报错！字符串不能直接加数字

num_int = int(num_str)         # int() 把字符串转成整数
print(f"   int('123') = {num_int}，类型：{type(num_int)}")
print(f"   现在可以算了：{num_int} + 1 = {num_int + 1}")

float_num = float("3.14")      # float() 把字符串转成浮点数
print(f"   float('3.14') = {float_num}，类型：{type(float_num)}")

age_str = str(25)              # str() 把数字转成字符串
print(f"   str(25) = '{age_str}'，类型：{type(age_str)}")

truth = bool(1)                # bool() 把数字转成布尔值
print(f"   bool(1) = {truth}   # 0 是 False，非 0 是 True")
print(f"   bool(0) = {bool(0)}")
print(f"   bool('') = {bool('')}  # 空字符串是 False")
print(f"   bool('hello') = {bool('hello')}  # 非空字符串是 True")


# ============================================================
# 第三部分：f-string 格式化输出
# ============================================================

print("\n" + "=" * 50)
print("🎨 第三部分：f-string 格式化输出")
print("=" * 50)

# f-string = 在字符串前加 f，花括号 {} 里直接写变量名
# 这是 Python 最常用的输出方式，你已经见过很多次了

my_name = "樱漫清澜"
my_age = 25
my_height = 1.75

print(f"\n   我叫 {my_name}，今年 {my_age} 岁，身高 {my_height} 米。")

# 花括号里还可以做运算
print(f"   五年后我 {my_age + 5} 岁。")

# 控制小数位数：:.2f 表示保留 2 位小数
print(f"   圆周率保留 2 位：{pi:.2f}")
print(f"   圆周率保留 4 位：{pi:.4f}")


# ============================================================
# 🏆 挑战练习：年龄计算器
# ============================================================

print("\n" + "=" * 50)
print("🏆 挑战练习：年龄计算器")
print("=" * 50)
print()

# input() 函数：从终端接收用户输入，返回的值永远是字符串（str）
birth_year_str = input("   请输入你的出生年份：")
birth_year = int(birth_year_str)           # 转成整数才能做运算

current_year = 2026
your_age = current_year - birth_year

print(f"\n   今年是 {current_year} 年，你出生在 {birth_year} 年。")
print(f"   你的年龄是：{your_age} 岁 🎉")

# 额外：算一下到 2100 年你多大
future_age = 2100 - birth_year
print(f"   到 2100 年，你将是 {future_age} 岁！")

print("\n--- 第一课结束 ✅ ---")
print("你已经掌握了：变量、四种数据类型、类型转换、f-string、input() 输入")
