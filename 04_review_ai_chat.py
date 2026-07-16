"""
============================================================
第四课：回顾 ai_chat.py — 用语法课的眼光看老代码
============================================================
这节课不是写新代码，而是把你之前写的 ai_chat.py 拿出来，
用今天学的语法知识，逐段认出每一行是什么、为什么这样写。

你不需要动代码，只需要跟着注释看一遍，回答几个问题。
============================================================
"""

import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("=" * 60)
print("🔍 回顾 ai_chat.py — 你写的每一行，现在能认全了")
print("=" * 60)

# 我们逐段回顾 ai_chat.py 的结构。
# 你可以在终端里用 cat 命令查看原文件：
#   cat "d:/ai agent2/ai-agent-learning/stage-2-ai-chat/ai_chat.py"

print("""
┌─────────────────────────────────────────────────────────┐
│ 第 1 段：导入模块                                        │
├─────────────────────────────────────────────────────────┤
│ import os                          # 导入 os 模块         │
│ from openai import OpenAI          # 导入 OpenAI 类       │
│ from dotenv import load_dotenv     # 导入 .env 加载器     │
│ import sys, io                     # 导入系统工具         │
│                                    # 为什么需要这些？      │
│ sys.stdout = io.TextIOWrapper(...) # UTF-8 编码修复      │
│                                    # 这是"坑1"的解决方案   │
│ load_dotenv()                      # 函数调用——加载 .env  │
│                                    # 函数 = 有名字的代码块  │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ 第 2 段：创建客户端和消息列表                              │
├─────────────────────────────────────────────────────────┤
│ client = OpenAI(                    # 创建 OpenAI 客户端  │
│     api_key=os.getenv("..."),       # str 类型：API Key  │
│     base_url="https://api.deepseek.com"  # str：API 地址 │
│ )                                                         │
│                                                           │
│ messages = [                        # list 类型：消息列表  │
│     {"role": "system", "content": "你是小樱喵..."},  ← dict │
│ ]                                                         │
│                                                           │
│ 这里用了三种数据类型：                                      │
│   - client → OpenAI 对象（复杂的自定义类型）                │
│   - 各种字符串 → str                                       │
│   - messages → list，里面每个元素是 dict（字典）            │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ 第 3 段：主循环 while True                                │
├─────────────────────────────────────────────────────────┤
│ while True:                         # 死循环——永远为真    │
│     user_input = input("🧑 你：")   # 接收用户输入（str）  │
│                                     # 等用户按回车        │
│                                                           │
│     # 命令检测——if / elif / else                          │
│     if user_input == "/exit":       # == 比较运算符       │
│         print("👋 再见！")                               │
│         break                       # 退出 while 循环     │
│                                                           │
│     elif user_input == "/clear":    # 第二个分支          │
│         messages = [保留 system prompt]  # 重置消息列表   │
│         print("🗑️ 对话已清空")                          │
│         continue                    # 跳过本次，开始下一轮 │
│                                                           │
│     elif user_input == "/history":  # 第三个分支          │
│         for msg in messages:        # for 遍历列表！       │
│             print(f"{role}: {content[:50]}...")          │
│         continue                    # 跳过 API 调用       │
│                                                           │
│ 看到了吗？你之前写的每一行，现在都能用"语法课"的话解释：    │
│   while True → while 循环                                │
│   if/elif → 条件判断                                      │
│   for msg in messages → for 遍历 list                    │
│   break/continue → 循环控制                               │
│   f"{变量}" → f-string 格式化                            │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ 第 4 段：调用 API                                          │
├─────────────────────────────────────────────────────────┤
│ messages.append({"role": "user", "content": user_input}) │
│   # list.append() → 往列表末尾加一个元素（dict）          │
│                                                           │
│ response = client.chat.completions.create(               │
│     model="deepseek-v4-flash",       # str：模型名        │
│     messages=messages,               # list：传给 API     │
│ )                                                         │
│   # 这是一个函数调用，参数用逗号分隔                        │
│                                                           │
│ reply = response.choices[0].message.content              │
│   # 从 response 对象里层层取出文字内容                     │
│   # .choices 是 list，[0] 取第一个元素                    │
│   # .message 是对象，.content 是 str                     │
│                                                           │
│ messages.append({"role": "assistant", "content": reply}) │
│   # 把 AI 的回复也存进 messages，下次继续聊               │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ 第 5 段：显示回复                                          │
├─────────────────────────────────────────────────────────┤
│ print(f"🤖 小樱喵：{reply}")  # f-string 带变量          │
│ print()                       # 空行——更好看              │
└─────────────────────────────────────────────────────────┘
""")

print("=" * 60)
print("✅ 你已经能认出 ai_chat.py 里每一行代码的类型和作用了！")
print("=" * 60)
print()

# 小测验
print("📝 小测验——回答下面 5 个问题：\n")

questions = [
    ("Q1", "ai_chat.py 里 while True 为什么不会永远跑下去？"),
    ("Q2", "messages 是什么数据类型？里面每个元素是什么？"),
    ("Q3", "user_input == '/exit' 中的 == 是什么意思？"),
    ("Q4", "break 和 continue 有什么区别？"),
    ("Q5", "for msg in messages 中的 msg 是什么类型的变量？"),
]

answers = [
    ("A1", "因为有 break！用户输入 /exit 时 break 会跳出 while 循环，程序结束。"),
    ("A2", "messages 是 list（列表），里面每个元素是 dict（字典），字典有 role 和 content 两个键。"),
    ("A3", "== 是比较运算符，判断 user_input 的值是否等于字符串 '/exit'，结果是 True 或 False。"),
    ("A4", "break = 彻底退出循环，不再执行。continue = 跳过本次循环剩余部分，开始下一次循环。"),
    ("A5", "msg 是 dict（字典），因为 messages 列表里每个元素都是字典。"),
]

for (q_num, question), (a_num, answer) in zip(questions, answers):
    input(f"{q_num}：{question}\n   （按 Enter 查看答案）")
    print(f"   {a_num}：{answer}\n")

print("--- 第四课结束 ✅ ---")
print("你已经能够：用语法课的眼光看懂自己写的 ai_chat.py 🎉")
