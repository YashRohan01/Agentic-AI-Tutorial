from langchain_core.messages import AIMessage, HumanMessage

messages = [AIMessage(content="Hi", name= "AI")]
messages.append(HumanMessage(content="Human Message", name= "Yash"))

from typing import 