
# ==========================================
# FRIDAY AI ASSISTANT
# AgentScope 2.0.12 + Google Gemini
# Python 3.13
# ==========================================

# 1. Import libraries

import asyncio
import os

from dotenv import load_dotenv

from agentscope.agent import Agent
from agentscope.credential import GeminiCredential
from agentscope.message import UserMsg
from agentscope.model import GeminiChatModel
from agentscope.tool import Toolkit


# 2. Load environment variables

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")


# 3. Check API key

if not api_key:
    raise ValueError(
        "Gemini API key not found! "
        "Please check your .env file."
    )


# 4. Configure Gemini model

gemini_model = GeminiChatModel(
    credential=GeminiCredential(
        api_key=api_key
    ),
    model="gemini-3.8-flash",
    stream=False
)


# 5. Create AI Agent

agent = Agent(

    name="Friday",

    system_prompt="""
    You are Friday, a helpful AI assistant.

    Your responsibilities:
    1. Answer user questions clearly.
    2. Explain technical concepts in easy language.
    3. Help with Python programming.
    4. Help users understand AI and Machine Learning.
    5. Be polite, accurate and informative.
    """,

    model=gemini_model,

    toolkit=Toolkit()
)


# 6. Main conversation function

async def main():

    print("\n================================")
    print("       FRIDAY AI ASSISTANT")
    print("================================")

    print("Gemini Model Connected!")
    print("Type 'exit' to stop chatting.\n")

    # 7. Continuous conversation

    while True:

        try:

            # Get input from user

            user_input = input("You: ").strip()

            # Exit condition

            if user_input.lower() == "exit":

                print("\nFriday: Goodbye! Have a nice day.")
                break

            # Handle empty input

            if not user_input:

                print("Please enter a message.\n")
                continue

            # 8. Create user message

            user_msg = UserMsg(
                name="user",
                content=user_input
            )

            # 9. Send message to AI Agent

            reply_msg = await agent.reply(user_msg)

            # 10. Extract response

            response = reply_msg.get_text_content()

            # 11. Display response

            print("\nFriday:", response or "No text response received.")
            print()

        except KeyboardInterrupt:

            print("\nFriday: Chat interrupted. Goodbye!")
            break

        except Exception as error:

            print("\nSomething went wrong!")
            print("Error:", type(error).__name__)
            print("Details:", error)
            print("Please check your API key and internet connection.\n")


# 12. Run the application

if __name__ == "__main__":

    asyncio.run(main())
