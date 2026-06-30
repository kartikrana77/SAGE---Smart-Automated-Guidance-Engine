import os
from loguru import logger

class Memory:
    def __init__(self):
        self.history = []
        self.conversation_history = []
        os.makedirs('data',exist_ok=True)
    
    def save_history(self,text: str):
        try:
            filepath = os.path.join('data',"history.txt")
            with open(filepath,"a",encoding="utf-8") as f:
                f.write(text + "\n")
            self.history.append(text)
            logger.info(f"Saved to history: {text[:50]}...")
        except Exception as e:
            logger.error(f"Failed to save history: {e}")
    
    def save_conv_history(self,role,content):
        try:
            filepath = os.path.join("data","conversation_history.txt")
            with open(filepath, "a", encoding="utf-8") as f:
                f.write(f"{role}: {content}\n")

            self.conversation_history.append({
              "role": role,
              "content": content
              })
        except Exception as e:
          logger.error(f"Failed to save conversation: {e}")