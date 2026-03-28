import sys
sys.path.insert(0, 'C:/Users/24513/Desktop/LazyLLM')

import lazyllm
from lazyllm import bind

API_KEY = 'sk-cp-T1f79aR0uCnJG2pzoBfQ1Nlu7qwYFeMTLvWc6Ng1foMGDG1XspB1QpZXm8cOO-hqAqBgucQApYeBVvpvmH80VGHfX3EdlZqHUIczhiOCZB-JIenPVDIzmmI'

# 文档加载
documents = lazyllm.Document(dataset_path="C:/Users/24513/Desktop/LazyLLM/data_kb")

prompt = ('You will act as an AI question-answering assistant and complete a dialogue task. '
          'In this task, you need to provide your answers based on the given context and questions.')

# 使用 pipeline
with lazyllm.pipeline() as ppl:
    ppl.retriever = lazyllm.Retriever(
        doc=documents,
        group_name="CoarseChunk",
        similarity="bm25_chinese",
        topk=3
    )

    ppl.formatter = (
        lambda nodes, query: {
            "query": query,
            "context_str": "".join([node.get_content() for node in nodes])
        }
    ) | bind(query=ppl.input)

    ppl.llm = lazyllm.OnlineChatModule(
        source="minimax",
        model="MiniMax-M2.7",
        base_url="https://api.minimaxi.com/v1/",
        api_key=API_KEY
    ).prompt(
        lazyllm.ChatPrompter(instruction=prompt, extra_keys=['context_str'])
    )

    # 保存 pipeline 以便后续使用
    rag_pipeline = ppl

print("Pipeline 创建成功!")
print(f"Pipeline: {rag_pipeline}")

# 测试 pipeline 是否能直接调用
print("\n测试 pipeline 直接调用...")
result = rag_pipeline("北京有什么景点")
print(f"结果: {result}")

print("\n启动 WebModule...")
# 使用 pipeline 创建 WebModule
web = lazyllm.WebModule(rag_pipeline, port=23466)
web.start().wait()
