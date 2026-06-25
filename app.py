#importing libraries
import os
from dotenv import load_dotenv
from groq import Groq

#connect with api key
load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

print("Connection successful! The bridge is ready.")

#
def planner_agent(user_task):
    print(f"\n--- [PLANNER] Breaking down the task... ---")
    
    
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system", 
                "content": "You are a professional project planner. Break the user's request into exactly 3 clear, ordered steps. Provide ONLY the list of steps, one per line, no extra text."
            },
            {
                "role": "user", 
                "content": user_task
            }
        ]
    )
    
    plan = response.choices[0].message.content
    return plan

def specialized_agent(role_name, instructions, task_input):
    print(f"\n--- [{role_name}] is working... ---")
    
    # FAILURE HANDLING: We use 'try' to catch any errors
    try:
        # STREAMING: We tell Groq to send the answer in small pieces
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": instructions},
                {"role": "user", "content": task_input}
            ],
            stream=True  # This turns on streaming!
        )
        
        full_response = ""
        # We loop through each piece (chunk) of the answer as it arrives
        for chunk in response:
            if chunk.choices[0].delta.content:
                text = chunk.choices[0].delta.content
                print(text, end="", flush=True) # This prints word-by-word
                full_response += text
        
        print("\n") # New line after finishing
        return full_response

    except Exception as e:
        # This is 'Meaningful Failure Handling'
        print(f"\n[ERROR] {role_name} failed: {e}")
        return "I encountered an error but I am continuing to the next step..."

# --- THE PIPELINE ---

# 1. Ask the user for the task
user_request = input("\nEnter a complex task: ")

# 2. The Planner breaks it down
plan = planner_agent(user_request)
print("\nPLAN GENERATED:\n", plan)

# 3. The Retriever gets the info (Step 1 of the plan)
retrieved_info = specialized_agent(
    "RETRIEVER", 
    "You are a Research Expert. Find facts and details about the provided topic.", 
    plan
)
print("\nRETRIEVER OUTPUT:\n", retrieved_info)

# 4. The Analyzer thinks about the info
analysis = specialized_agent(
    "ANALYZER", 
    "You are a Data Analyst. Explain why the facts provided are important for students.", 
    retrieved_info
)
print("\nANALYZER OUTPUT:\n", analysis)

# 5. The Writer creates the final summary
final_report = specialized_agent(
    "WRITER", 
    "You are a Professional Writer. Write a 2-paragraph summary based on the analysis.", 
    analysis
)

print("\n--- FINAL RESULT ---")
print(final_report)




