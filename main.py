from langchain_openai import ChatOpenAI
from langchain.agents import create_react_agent, AgentExecutor
from langchain.agents import load_tools
from langchain import hub  # 用于拉取最新的ReAct提示词模板
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    temperature=0,
    model='gpt-3.5-turbo',
)

# 1. 加载工具
tools = load_tools(['serpapi', 'llm-math'], llm=llm)

# 2. 从LangChain Hub拉取最新的ReAct提示词模板
prompt = hub.pull("hwchase17/react-agent")

# 3. 创建ReAct智能体
agent = create_react_agent(llm, tools, prompt)

# 4. 创建执行器来运行智能体
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# 5. 运行智能体
result = agent_executor.invoke({"input": "用中文回答我中国现任主席是谁"})
print(result["output"])