#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
猜数字游戏
一个适合初学者的简单 Python 游戏
"""

import random


def guess_number_game():
    """主游戏函数"""
    print("=" * 40)
    print("欢迎来到猜数字游戏！")
    print("=" * 40)
    print("\n游戏规则：")
    print("我想了一个 1 到 100 之间的数字")
    print("你需要猜出这个数字是多少")
    print("每次猜测后，我会告诉你猜大了还是猜小了\n")
    
    # 生成一个随机数
    secret_number = random.randint(1, 100)
    attempts = 0
    
    while True:
        try:
            # 获取用户输入
            guess = input("请输入你的猜测 (1-100): ")
            
            # 检查是否想退出
            if guess.lower() in ['q', 'quit', 'exit']:
                print(f"\n游戏结束！正确答案是 {secret_number}")
                break
            
            # 转换为整数
            guess = int(guess)
            
            # 检查范围
            if guess < 1 or guess > 100:
                print("⚠️  请输入 1 到 100 之间的数字！\n")
                continue
            
            attempts += 1
            
            # 判断猜测结果
            if guess < secret_number:
                print("📈 太小了！再试一次\n")
            elif guess > secret_number:
                print("📉 太大了！再试一次\n")
            else:
                print("\n" + "=" * 40)
                print(f"🎉 恭喜你！猜对了！")
                print(f"答案是 {secret_number}")
                print(f"你总共猜了 {attempts} 次")
                
                # 根据尝试次数给出评价
                if attempts <= 5:
                    print("评价：太厉害了！🌟🌟🌟")
                elif attempts <= 10:
                    print("评价：不错哦！🌟🌟")
                else:
                    print("评价：继续努力！🌟")
                print("=" * 40)
                break
                
        except ValueError:
            print("⚠️  请输入有效的数字！(输入 q 退出游戏)\n")
        except KeyboardInterrupt:
            print(f"\n\n游戏被中断！正确答案是 {secret_number}")
            break


def main():
    """程序入口"""
    while True:
        guess_number_game()
        
        # 询问是否再玩一次
        play_again = input("\n还想再玩一次吗？(y/n): ").lower()
        if play_again not in ['y', 'yes', '是']:
            print("\n谢谢游玩！再见！👋")
            break
        print("\n" + "=" * 40 + "\n")


if __name__ == "__main__":
    main()
