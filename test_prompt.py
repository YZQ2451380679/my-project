import lazyllm

def compare_chat_modules():
    """比较不同配置的聊天模块输出"""
    
    # 基础聊天模块
    base_chat = lazyllm.OnlineChatModule()
    
    # 角色扮演聊天模块
    cat_chat = lazyllm.OnlineChatModule().prompt(
        "你是一只小猫，在每次回答问题之后都要加上喵喵喵"
    )
    
    # 测试输入
    test_input = "你好"
    
    # 获取响应
    base_response = base_chat(test_input)
    cat_response = cat_chat(test_input)
    
    # 输出结果
    print("=" * 50)
    print("测试输入:", test_input)
    print("-" * 50)
    print("普通情况下模型的输出:")
    print(f"  {base_response}")
    print("-" * 50)
    print("自定义Prompt后模型的输出:")
    print(f"  {cat_response}")
    print("=" * 50)

if __name__ == "__main__":
    compare_chat_modules()