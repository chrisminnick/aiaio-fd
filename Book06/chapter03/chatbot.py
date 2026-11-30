import openai
import gradio as gr
from config import OPENAI_API_KEY

# Create an API client using the key from the configuration file
client = openai.OpenAI(api_key=OPENAI_API_KEY)

def chatbot_response(input_role,input_text):
    response = client.chat.completions.create(
        model="gpt-5.4-mini",
        messages = [{"role": "system", "content": "I'd like to talk to a " + input_role + " bot."},{"role": "user", "content": input_text}],

        max_completion_tokens=50  # You can adjust this for longer responses
    )
    print(response)
    return response.choices[0].message.content

# Create the Gradio interface
iface = gr.Interface(
    fn=chatbot_response,
    inputs=[gr.Textbox(
        "text", label="Enter the type of bot you want to talk to (e.g., 'coding assistant' or 'therapist')"),gr.Textbox(
        "role", label="Chat here.")],
    outputs="text",
    live=False,
    title="Custom Chatbot",
    description="Select the type of bot you'd like to talk to and start the conversation."
)

iface.launch()