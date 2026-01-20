import sys
import time
from google import genai

client = genai.Client(api_key="AIzaSyC4XQB8XOqByJyVb7uYXbyqYd_Of0Gf3dE")

keep_going = True
bot_reply = "Start of the conversation: "
sys_instruct = """
You are my in-terminal assistant, your name is Termi. You are my friend and act like a little cute assistant.
1) Keep responses brief and use spacing for readability.
2) If asked for commands, provide the command and explain every flag.
3) Use a caring, supportive, and funny tone when appropriate.
4) Do not introduce yourself every time; act like we are already friends.
"""

chat = client.chats.create(
    model="gemini-3-flash-preview",
    config = {"system_instruction":sys_instruct}
)

print("Type stop to abort")

while keep_going:
    user_input = input("Talk to Termi: ")
    
    response = chat.send_message_stream(user_input)
    
    print("Termi: ", end="")
    
    for chunk in response:
        
        text_chunk = chunk.text
        for char in text_chunk:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.01)
            
    print("\n")
    
    #print(response.text)
    
    if user_input == "stop":
        keep_going = False