import json
import os

from openai import OpenAI
from dotenv import load_dotenv

from prompts import SYSTEM_PROMPT
from tools import read_pdf, web_search

load_dotenv()

# 通义千问 OpenAI 兼容模式
client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

# Tool schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "read_pdf",
            "description": "Read and extract text from a PDF file",
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "Path to the PDF file"
                    }
                },
                "required": ["file_path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search information from the web",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query"
                    }
                },
                "required": ["query"]
            }
        }
    }
]

messages = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
]

while True:

    user_input = input("User: ")

    if user_input.lower() == "exit":
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    # Iterative Agent Loop
    while True:

        response = client.chat.completions.create(
            model="qwen2.5-7b-instruct",
            messages=messages,
            tools=tools
        )

        message = response.choices[0].message

        # If tool calls exist
        if message.tool_calls:

            messages.append(message)

            for tool_call in message.tool_calls:

                tool_name = tool_call.function.name

                arguments = json.loads(
                    tool_call.function.arguments
                )

                print(f"\n[Tool Called] {tool_name}")
                print(f"[Arguments] {arguments}")

                # Execute tools

                if tool_name == "read_pdf":

                    result = read_pdf(
                        arguments["file_path"]
                    )

                elif tool_name == "web_search":

                    result = web_search(
                        arguments["query"]
                    )

                else:

                    result = "Unknown tool"

                # Append tool result

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result
                })

        else:

            final_reply = message.content

            print("\nAgent:", final_reply)

            messages.append({
                "role": "assistant",
                "content": final_reply
            })

            break