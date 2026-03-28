import sys
sys.path.insert(0, 'C:/Users/24513/Desktop/LazyLLM')

import lazyllm
from lazyllm import bind

API_KEY = 'sk-cp-T1f79aR0uCnJG2pzoBfQ1Nlu7qwYFeMTLvWc6Ng1foMGDG1XspB1QpZXm8cOO-hqAqBgucQApYeBVvpvmH80VGHfX3EdlZqHUIczhiOCZB-JIenPVDIzmmI'

# 1. 测试文档加载
print("1. 测试 Document...")
documents = lazyllm.Document(dataset_path="C:/Users/24513/Desktop/LazyLLM/data_kb")
print(f"文档加载成功: {documents}")

# 2. 测试检索
print("\n2. 测试 Retriever...")
retriever = lazyllm.Retriever(
    doc=documents,
    group_name="CoarseChunk",
    similarity="bm25_chinese",
    topk=3
)

print("检索 '北京'...")
results = retriever("北京")
print(f"检索结果数量: {len(results)}")
if results:
    print(f"第一条结果: {results[0].get_content()[:100]}...")

# 3. 测试 LLM
print("\n3. 测试 LLM...")
llm = lazyllm.OnlineChatModule(
    source="minimax",
    model="MiniMax-M2.7",
    base_url="https://api.minimaxi.com/v1/",
    api_key=API_KEY
)

prompt = ('You will act as an AI question-answering assistant and complete a dialogue task. '
          'In this task, you need to provide your answers based on the given context and questions.')
llm = llm.prompt(lazyllm.ChatPrompter(instruction=prompt, extra_keys=['context_str']))

# 4. 测试完整 RAG
print("\n4. 测试完整 RAG...")
query = "北京有什么景点"
context_str = "".join([node.get_content() for node in results])
print(f"Context 长度: {len(context_str)}")

print("发送请求到 LLM...")
res = llm({"query": query, "context_str": context_str})
print(f"RAG 结果: {res}")

print("\n所有测试完成!")
