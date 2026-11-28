from langchain.agents import create_agent
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.tools import  tool

@tool(description="获取查询，传入股票名称，返回字符串信息")
def get_price(name:str) ->str:
    return f"股票{name}的价格是20"

@tool(description="获取股票信息，传入股票名称，返回字符串信息")
def get_info(name:str) ->str:
    return f"股票{name},是一加it公司"

agent = create_agent(
    model=ChatTongyi(model="qwen3.7-max"),    #智能体模型大脑
    tools=[get_price,get_info],                    #提供工具
    system_prompt="你是一个聊天助手，可以回答用户问题。并告知我思考过程",
)

for chunk in agent.stream(
    {"messages":[{"role":"user","content":"传智股票股价多少"}]},
    stream_mode="values"
):
    latest_message = chunk["messages"][-1]

    if latest_message.content:
        print(type(latest_message).__name__,latest_message.content)

    try:
        if latest_message.tool_calls:
            print(f"工具调用:{[tc['name'] for tc in latest_message.tool_calls]}")
    except AttributeError as e:
        pass