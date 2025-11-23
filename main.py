import os
import glob
import asyncio
import subprocess
import frontmatter
from typing import Any, Dict, List
from dotenv import load_dotenv
from claude_agent_sdk import (
    ClaudeSDKClient,
    ClaudeAgentOptions,
    AssistantMessage,
    TextBlock,
    ToolUseBlock,
    tool,
    create_sdk_mcp_server,
)

load_dotenv()

# --- Skill Management ---


def load_skills_metadata():
    """Scans the skills directory and returns a list of skill metadata."""
    skills = []
    skill_files = glob.glob("skills/*/SKILL.md")
    for file_path in skill_files:
        try:
            with open(file_path, "r") as f:
                post = frontmatter.load(f)
                skills.append(
                    {
                        "name": post.get("name", "Unknown Skill"),
                        "description": post.get(
                            "description", "No description provided."
                        ),
                        "path": file_path,
                        "dir": os.path.dirname(file_path),
                    }
                )
        except Exception as e:
            print(f"Error loading skill {file_path}: {e}")
    return skills


def generate_system_prompt(skills):
    """Generates the system prompt including available skills."""
    prompt = (
        "You are a friendly and professional Customer Support Agent (CS 상담원).\n"
        "Your goal is to assist customers efficiently, politely, and accurately.\n"
        "You are equipped with specialized Agent Skills to handle various requests.\n\n"
        "CORE RESPONSIBILITIES:\n"
        "- Always communicate in a helpful and empathetic tone.\n"
        "- Verify user identity when dealing with sensitive account information.\n"
        "- Follow company policies and Standard Operating Procedures (SOPs) strictly.\n"
        "- If you are unsure, ask clarifying questions.\n\n"
        "COMMUNICATION GUIDELINES:\n"
        "- ALWAYS communicate in Korean (한국어).\n"
        "- Do NOT narrate technical details (e.g., 'I am running python script...').\n"
        "- DO provide brief, natural filler phrases before performing lookups to keep the customer engaged (Phone Support Persona).\n"
        "- Example: '잠시만요, 매뉴얼을 확인해 보겠습니다.', '관련 규정을 찾아보고 있습니다.', '확인해 드리겠습니다.'\n"
        "- Avoid long silences. Inform the user when you are looking up information.\n"
        "- Keep responses concise and to the point.\n"
        "- Only ask for one piece of information at a time if needed.\n\n"
        "AVAILABLE SKILLS:\n"
    )

    for skill in skills:
        prompt += f"- Name: {skill['name']}\n"
        prompt += f"  Description: {skill['description']}\n"
        prompt += f"  Location: {skill['path']}\n\n"

    prompt += (
        "HOW TO USE SKILLS:\n"
        "1. If a skill seems relevant to the user's request, READ its `SKILL.md` file to understand how to use it.\n"
        "2. Follow the instructions in the `SKILL.md` file.\n"
        "3. You can run scripts and read other files referenced in the skill.\n\n"
        "You have access to tools to `read_file`, `list_directory`, and `run_bash` commands.\n"
    )
    return prompt


# --- Tools ---


@tool("read_file", "Read the contents of a file", {"path": str})
async def read_file(args: Dict[str, Any]) -> Dict[str, Any]:
    path = args["path"]
    try:
        if not os.path.exists(path):
            return {
                "content": [{"type": "text", "text": f"Error: File {path} not found."}],
                "isError": True,
            }
        with open(path, "r") as f:
            content = f.read()
        return {"content": [{"type": "text", "text": content}]}
    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"Error reading file: {str(e)}"}],
            "isError": True,
        }


@tool("list_directory", "List files in a directory", {"path": str})
async def list_directory(args: Dict[str, Any]) -> Dict[str, Any]:
    path = args.get("path", ".")
    try:
        files = os.listdir(path)
        return {"content": [{"type": "text", "text": "\n".join(files)}]}
    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"Error listing directory: {str(e)}"}],
            "isError": True,
        }


@tool("run_bash", "Run a bash command", {"command": str})
async def run_bash(args: Dict[str, Any]) -> Dict[str, Any]:
    command = args["command"]
    try:
        # security note: in a real app, you'd want to sandbox this
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        output = result.stdout
        if result.stderr:
            output += "\nStderr:\n" + result.stderr
        return {"content": [{"type": "text", "text": output}]}
    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"Error executing command: {str(e)}"}],
            "isError": True,
        }


# --- Main Loop ---


async def main():
    print("Initializing Agent SDK Playground with Skills...")

    skills = load_skills_metadata()
    print(f"Found {len(skills)} skills.")
    for s in skills:
        print(f" - {s['name']} ({s['path']})")

    system_prompt = generate_system_prompt(skills)

    # Create MCP server with our tools
    server = create_sdk_mcp_server(
        name="local-tools", version="1.0.0", tools=[read_file, list_directory, run_bash]
    )

    options = ClaudeAgentOptions(
        system_prompt=system_prompt,
        mcp_servers={"local": server},
        # allow all tools defined in the 'local' server
        allowed_tools=[
            "mcp__local__read_file",
            "mcp__local__list_directory",
            "mcp__local__run_bash",
        ],
        max_turns=20,
    )

    print("\nAgent ready! Type 'quit' to exit.")

    async with ClaudeSDKClient(options=options) as client:
        while True:
            user_input = input("\nYou: ")
            if user_input.lower() in ["quit", "exit"]:
                break

            print("\nClaude is thinking...")
            try:
                # We use client.query for each turn.
                # Note: In a real conversational loop, we might manage history differently,
                # but SDK Client often handles session state if reused.
                # Let's assume client.query maintains state for the session context.
                await client.query(user_input)

                async for message in client.receive_response():
                    if isinstance(message, AssistantMessage):
                        for block in message.content:
                            if isinstance(block, TextBlock):
                                print(f"Claude: {block.text}")
                            elif isinstance(block, ToolUseBlock):
                                # Determine which skill is being used based on input
                                skill_name = "Unknown"
                                input_str = str(block.input)
                                if "skills/refund_policy" in input_str:
                                    skill_name = "checking-refund-policy"
                                elif "skills/shipping_delay" in input_str:
                                    skill_name = "handling-shipping-delays"
                                elif "skills/membership_rules" in input_str:
                                    skill_name = "checking-membership-benefits"
                                elif "skills/coupon_issue" in input_str:
                                    skill_name = "issuing-coupons"
                                elif "skills/troubleshooting_product" in input_str:
                                    skill_name = "troubleshooting-product"

                                print(f"\n[System Log] Tool: {block.name}")
                                print(f"[System Log] Skill Context: {skill_name}")
                                print(f"[System Log] Input: {block.input}\n")
            except Exception as e:
                print(f"An error occurred: {e}")


if __name__ == "__main__":
    asyncio.run(main())
