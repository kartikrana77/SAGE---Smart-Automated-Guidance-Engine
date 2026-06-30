import asyncio
import time
import speech_recognition as sr
import sounddevice as sd
from scipy.io.wavfile import write
import tempfile
import os
import edge_tts
from dotenv import load_dotenv

from config import Config
from memory.memory import Memory
from utils.logger import logger
from commands.handler import CommandHandler
from ai.ollama_client import OllamaClient

load_dotenv()

memory = Memory()
recognizer = sr.Recognizer()

SAMPLE_RATE = Config.SAMPLE_RATE

def record_audio(duration = 4):
    try:
        logger.info(f"Recording for {duration} seconds...")
        audio_data = sd.rec(
            int(duration*SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype= "int16"
        )
        sd.wait()
        return audio_data
    except Exception as e:
        logger.error(f"Recording failed: {e}")
        return None
    
def recognize_speech(audio_data):
    if audio_data is None:
        return ""
    
    temp_file = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    temp_filename = temp_file.name
    temp_file.close()

    try:
        write(temp_filename, SAMPLE_RATE, audio_data)
        with sr.AudioFile(temp_filename) as source:
            audio = recognizer.record(source)
        text = recognizer.recognize_google(audio)
        logger.success(f'Speech recognized: {text}')
        return text.strip()
    
    except Exception as e:
        logger.warning(f'Speech recognition failed: {e}')
        return ""
    finally:
        if os.path.exists(temp_filename):
            os.remove(temp_filename)


async def speak_async(text):
    try:
        file = "voice.mp3"
        communicate = edge_tts.Communicate(text, Config.TTS_VOICE)
        await communicate.save(file)

        from playsound import playsound
        playsound(file)

        if os.path.exists(file):
            os.remove(file)

        logger.success(f"Spoken: {text[:60]}...")
    except Exception as e:
        logger.error(f"Speaking failed: {e}")
        print(f"[VOICE] {text}")  


async def speak(text):
    await speak_async(text)


async def main():
    logger.info("=== Sage Assistant Starting ===")
    await speak("Initializing Sage... Sage is online... How may I help you Master Kartik?")

    active_mode = False
    last_active_time = 0
    handler = CommandHandler(memory)
    aihandler = OllamaClient(memory)
    while True:
        try:
            if not active_mode:
                logger.info("Listening for wake word 'Sage")
                audio_data = record_audio()
                word = recognize_speech(audio_data)

                if word and 'sage' in word.lower():
                    active_mode = True
                    last_active_time = time.time()
                    logger.success("Wake word detected!")
                    await speak("Yes")
            else:
                logger.info("Listening for command...")
                audio_data = record_audio()
                command = recognize_speech(audio_data)

                if command:
                    logger.info(f"Command received: {command}")
                    memory.save_history(command)
                    last_active_time = time.time()

                    if handler.can_handle(command):
                        reply = handler.process_command(command)
                    else:
                        reply = aihandler.ask(command)
                    
                    if reply:
                        await speak(reply)
                
                if time.time() - last_active_time > Config.IDLE_TIMEOUT:
                    logger.info("Going to sleep...")
                    await speak("Going to sleep")
                    active_mode = False

        except Exception as e:
            logger.error(f"Error in main loop:{e}")
            await asyncio.sleep(1)

if __name__ == "__main__":
    asyncio.run(main())

