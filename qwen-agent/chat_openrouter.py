#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
基于model_demo.py改造的OpenRouter多轮对话脚本
支持后退键删除字符操作
"""

import os
import sys
from typing import List, Dict, Generator

# 将Qwen-Agent-main添加到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'Qwen-Agent-main'))

from qwen_agent.agents import Assistant
from qwen_agent.llm.schema import Message
from prompt_toolkit import prompt
from prompt_toolkit.history import InMemoryHistory


def main():
    """运行OpenRouter多轮对话"""
    # OpenRouter模型配置 - 使用正确的格式
    # 方法1: 直接使用model_server作为完整URL
    llm_config = {
        'model': 'arcee-ai/trinity-large-preview:free',
        'api_key': os.environ.get("OPENROUTER_API_KEY"),
        'model_server': 'https://openrouter.ai/api/v1',  # 完整URL，以http开头
        'generate_cfg': {
            'extra_headers': {
                "HTTP-Referer": os.environ.get("YOUR_SITE_URL", ""),
                "X-Title": os.environ.get("YOUR_SITE_NAME", "")
            }
        }
    }
    
    # 初始化Agent
    agent = Assistant(llm=llm_config)
    
    # 对话历史
    messages = []
    history = InMemoryHistory()
    
    print("🤖 OpenRouter多轮对话系统")
    print("✅ 支持后退键删除字符")
    print("✅ 需要设置 OPENROUTER_API_KEY 环境变量")
    print("✅ 输入 'quit' 退出")
    print("-" * 40)
    
    # 检查API密钥
    if not os.environ.get("OPENROUTER_API_KEY"):
        print("⚠️  请先设置 OPENROUTER_API_KEY 环境变量")
        print("   Windows: set OPENROUTER_API_KEY=your_api_key")
        print("   Linux/Mac: export OPENROUTER_API_KEY=your_api_key")
        return
    
    while True:
        try:
            # 获取用户输入（支持后退键）
            user_input = prompt("👤 你: ", history=history).strip()
            
            if user_input.lower() == 'quit':
                print("👋 再见！")
                break
                
            if not user_input:
                continue
            
            # 添加用户消息
            messages.append({"role": "user", "content": user_input})
            
            # 获取并显示助手回复
            print("🤖 助手: ", end='', flush=True)
            full_response = ""
            
            for response in agent.run(messages=messages):
                if response:
                    current_content = response[-1]["content"]
                    new_part = current_content[len(full_response):]
                    print(new_part, end='', flush=True)
                    full_response = current_content
            
            print()  # 换行
            messages.append({"role": "assistant", "content": full_response})
            
        except (KeyboardInterrupt, EOFError):
            print("\n👋 再见！")
            break
        except Exception as e:
            print(f"\n❌ 错误: {e}")
            continue


if __name__ == "__main__":
    main()