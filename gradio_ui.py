import gradio as gr
import requests

api_url = "http://127.0.0.1:8000/chat"

def chat(message):
    response = requests.post(
        api_url,
        json={"question":message}
    )

    return response.json()["response"]

demo = gr.Interface(
    fn=chat,
    inputs="text",
    outputs="text",
    title="Customer Support AI Agent"
)

demo.launch()