from langchain.agents import create_agent
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.tools import  tool

@tool(description="查询天气")
def get_weather() ->str:
    return "晴天"

agent = create_agent(
    model=ChatTongyi(model="qwen3.7-max"),    #智能体模型大脑
    tools=[get_weather],                    #提供工具
    system_prompt="你是一个聊天助手，可以回答用户问题。",
)

res = agent.invoke(
    {
        "messages":[
            {"role":"user","content":"明天宜春的天气如何？"},
        ]
    }
)

for msg in res["messages"]:
    print(type(msg),msg.content)