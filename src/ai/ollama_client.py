import ollama
from loguru import logger
from memory.memory import Memory


class OllamaClient:
    def __init__(self, memory: Memory):
        self.memory = memory
        self.model = 'gemma3:1b'
        self.system_prompt = """
        You are Sage.

        You are a conversational voice assistant made by Kartik Rana.

        Answer in one or two natural spoken sentences.

        Avoid lists unless asked.

        Avoid markdown.

        If you don't know something, say so.

        Remember previous messages in this conversation.

        Never say things like "As an AI language model."
        """

    def ask(self, question: str):
        try:

            self.memory.save_conv_history("user", question)

            response = ollama.chat(
                model=self.model,
                messages=[
                    {'role': 'system', 'content': self.system_prompt
                     },
                    *self.memory.conversation_history[-20:]
                ]
            )

            reply = response['message']['content']

            self.memory.save_conv_history("assistant", reply)

            logger.success("AI replied")
            return reply

        except Exception as e:
            logger.error(f'Ollama error {e}')
            return "Sorry, I'm having trouble thinking right now."
