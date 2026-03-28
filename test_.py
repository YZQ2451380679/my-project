# -*- coding: utf-8 -*-
"""基础 RAG 实现 - 使用本地知识库"""
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')
sys.path.insert(0, 'C:/Users/24513/Desktop/LazyLLM')

import lazyllm
from lazyllm import bind

# MiniMax API 配置
API_KEY = 'sk-cp-T1f79aR0uCnJG2pzoBfQ1Nlu7qwYFeMTLvWc6Ng1foMGDG1XspB1QpZXm8cOO-hqAqBgucQApYeBVvpvmH80VGHfX3EdlZqHUIczhiOCZB-JIenPVDIzmmI'

# 文档加载（使用本地知识库）
documents = lazyllm.Document(dataset_path="C:/Users/24513/Desktop/LazyLLM/data_kb")

prompt = ('You will act as an AI question-answering assistant and complete a dialogue task. '
          'In this task, you need to provide your answers based on the given context and questions.')

with lazyllm.pipeline() as ppl:
    # 检索组件定义 - 使用 bm25_chinese 不需要 embedding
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

    # 生成组件定义 - 使用 MiniMax
    ppl.llm = lazyllm.OnlineChatModule(
        source="minimax",
        model="MiniMax-M2.7",
        base_url="https://api.minimaxi.com/v1/",
        api_key=API_KEY
    ).prompt(
        lazyllm.ChatPrompter(instruction=prompt, extra_keys=['context_str'])
    )

# 启动 Web 服务
lazyllm.WebModule(ppl, port=23466).start().wait()
