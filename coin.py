#!/usr/bin/env python3
"""抛硬币模拟器 — 命令行版"""

import random
import sys

def toss(n: int = 1):
    """抛 n 次硬币，返回结果列表"""
    return [random.choice(["正面 🪙", "反面 🪙"]) for _ in range(n)]

def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    if count < 1 or count > 100:
        print("请输入 1-100 之间的次数")
        sys.exit(1)

    results = toss(count)
    heads = results.count("正面 🪙")

    print(f"\n🎲 抛 {count} 次硬币结果：\n")
    for i, r in enumerate(results, 1):
        print(f"  第 {i:>2} 次: {r}")

    print(f"\n📊 统计: 正面 {heads} 次 | 反面 {count - heads} 次")
    print(f"   正面率: {heads / count * 100:.1f}%\n")

if __name__ == "__main__":
    main()
