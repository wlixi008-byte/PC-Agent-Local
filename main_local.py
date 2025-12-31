"""Local FunctionGemma model entry point for PC Agent.

This script runs PC Agent with a local FunctionGemma model instead of
remote API calls, enabling offline and private PC automation.
"""

import argparse
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent import PCAgent, AgentConfig
from model import FunctionGemmaClient, FunctionGemmaConfig


def main():
    parser = argparse.ArgumentParser(
        description="PC Agent with Local FunctionGemma Model",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python main_local.py "打开记事本"
  python main_local.py "打开浏览器并搜索天气" --model-path ./functiongemma-270m-it
  python main_local.py "创建一个名为test.txt的文件" --device cpu
        """
    )
    
    parser.add_argument(
        "task",
        type=str,
        help="任务描述（自然语言）"
    )
    
    parser.add_argument(
        "--model-path",
        type=str,
        default="../functiongemma-270m-it",
        help="FunctionGemma 模型路径（默认: ../functiongemma-270m-it）"
    )
    
    parser.add_argument(
        "--device",
        type=str,
        default="auto",
        choices=["auto", "cuda", "cpu"],
        help="运行设备（默认: auto，自动选择）"
    )
    
    parser.add_argument(
        "--dtype",
        type=str,
        default="auto",
        choices=["auto", "float16", "bfloat16", "float32"],
        help="模型数据类型（默认: auto）"
    )
    
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=256,
        help="最大生成 token 数（默认: 256）"
    )
    
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.7,
        help="采样温度（默认: 0.7）"
    )
    
    parser.add_argument(
        "--lang",
        type=str,
        default="cn",
        choices=["cn", "en"],
        help="语言（默认: cn）"
    )
    
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="启用详细输出"
    )
    
    parser.add_argument(
        "--max-steps",
        type=int,
        default=20,
        help="最大执行步数（默认: 20）"
    )
    
    args = parser.parse_args()
    
    # 打印配置
    print("=" * 60)
    print("🤖 PC Agent with Local FunctionGemma Model")
    print("=" * 60)
    print(f"📁 模型路径: {args.model_path}")
    print(f"💻 设备: {args.device}")
    print(f"📝 任务: {args.task}")
    print("=" * 60)
    
    # 配置 FunctionGemma
    model_config = FunctionGemmaConfig(
        model_path=args.model_path,
        device=args.device,
        dtype=args.dtype,
        max_new_tokens=args.max_tokens,
        temperature=args.temperature
    )
    
    # 创建客户端
    print("\n⏳ 正在加载模型...")
    client = FunctionGemmaClient(model_config)
    
    # 配置 Agent
    agent_config = AgentConfig(
        max_steps=args.max_steps,
        lang=args.lang,
        verbose=args.verbose
    )
    
    # 创建 Agent（使用自定义客户端）
    agent = PCAgent(agent_config=agent_config)
    agent.model_client = client  # 替换为本地模型客户端
    
    # 执行任务
    print("\n🚀 开始执行任务...")
    try:
        result = agent.run(args.task)
        print("\n" + "=" * 60)
        print("✅ 任务结果:")
        print(result)
        print("=" * 60)
    except KeyboardInterrupt:
        print("\n\n⚠️ 任务被用户中断")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ 任务执行失败: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


def interactive_mode():
    """Interactive mode for continuous task execution."""
    parser = argparse.ArgumentParser(description="PC Agent Interactive Mode")
    parser.add_argument("--model-path", type=str, default="../functiongemma-270m-it")
    parser.add_argument("--device", type=str, default="auto")
    args = parser.parse_args()
    
    print("=" * 60)
    print("🤖 PC Agent Interactive Mode")
    print("=" * 60)
    print("输入任务描述，按 Enter 执行。输入 'quit' 或 'exit' 退出。")
    print("=" * 60)
    
    # 加载模型
    print("\n⏳ 正在加载模型...")
    model_config = FunctionGemmaConfig(
        model_path=args.model_path,
        device=args.device
    )
    client = FunctionGemmaClient(model_config)
    
    agent_config = AgentConfig(max_steps=20, verbose=True)
    agent = PCAgent(agent_config=agent_config)
    agent.model_client = client
    
    print("✅ 模型加载完成！\n")
    
    while True:
        try:
            task = input("📝 请输入任务: ").strip()
            
            if task.lower() in ["quit", "exit", "q"]:
                print("👋 再见！")
                break
            
            if not task:
                continue
            
            print("\n🚀 执行中...")
            result = agent.run(task)
            print(f"\n✅ 结果: {result}\n")
            agent.reset()
            
        except KeyboardInterrupt:
            print("\n👋 再见！")
            break
        except Exception as e:
            print(f"\n❌ 错误: {e}\n")


if __name__ == "__main__":
    if len(sys.argv) == 1 or (len(sys.argv) == 2 and sys.argv[1] in ["-i", "--interactive"]):
        interactive_mode()
    else:
        main()
