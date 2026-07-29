import gradio as gr

from app.services.chat_service import ChatService


class ChatUI:
    """
    Gradio user interface.

    Responsible only for:
    - Receiving user input
    - Calling the LLM client
    - Returning the response

    It should NOT contain any business logic.
    """

    def __init__(self):
        self.chat_service = ChatService()

    def chat(self, message, history):
        response = self.chat_service.ask(message)
        return response["answer"]

    def launch(self):
        demo = gr.ChatInterface(
            fn=self.chat,
            title="Enterprise AI Assistant",
            description="Enterprise AI Evaluation Chatbot"
        )

        demo.launch(share=True)

if __name__ == "__main__":
    ui = ChatUI()
    ui.launch()