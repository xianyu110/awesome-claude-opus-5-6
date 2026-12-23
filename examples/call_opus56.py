#!/usr/bin/env python3
"""用 OpenAI 兼容接口调用 claude-opus-5-6。

环境变量：
    TRYALLAPI_KEY=你的 TryAllAPI 密钥
    TRYALLAPI_BASE_URL=https://tryallapi.com/v1   # 国内节点：https://api.tryallapi.com/v1

说明：实际扣费 = unit_price × 令牌分组倍率，请以模型实测专页与调用当日页面为准。
"""
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["TRYALLAPI_KEY"],
    base_url=os.environ.get("TRYALLAPI_BASE_URL", "https://tryallapi.com/v1"),
)

resp = client.chat.completions.create(
    model="claude-opus-5-6",
    messages=[
        {"role": "system", "content": "你是严谨、可验证的技术助手，输出要给出依据。"},
        {"role": "user", "content": '用 Python 写一个可编辑参数的程序，渲染 10 秒「从森林推进到一片针叶」的连续镜头，并说明如何修改参数重新渲染'},
    ],
)
print(resp.choices[0].message.content)
