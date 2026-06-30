import webbrowser
import pyautogui
import re
from loguru import logger
from config import Config
from services.weather import WeatherService
from services.news import NewsService

class CommandHandler:
    def __init__(self,memory):
        self.memory = memory
        self.music_lib = {}

    def can_handle(self, command: str):
        if not command:
            return False
        
        c = command.lower()
        
        keywords = [
        "open",
        "play",
        "close",
        "next tab",
        "previous tab",
        "switch tab",
        "pause",
        "resume",
        "skip",
        "back",
        "volume",
        "mute",
        "weather",
        "news",
        ]
        return any(keyword in c for keyword in keywords)
    
    def process_command(self,command:str):
        if not command:
            return 'ai'
        
        c = command.lower().strip()
        logger.info(f'Processing command: {c}')

        if "close tab" in c:
            pyautogui.hotkey("ctrl",'w')
            logger.success("Closed tab")
            return "Closing the tab."
        
        elif "close browser" in c:
            pyautogui.hotkey("alt",'f4')
            logger.success("Closed browser")
            return "Closing the browser."
        
        elif "next tab" in c or "switch tab" in c:
            pyautogui.hotkey('ctrl', 'tab')
            logger.success("Switched to next tab")
            return "Switching to the next tab."
        
        elif "previous tab" in c:
            pyautogui.hotkey('ctrl', 'shift', 'tab')
            logger.success("Switched to previous tab")
            return "Switching to the previous tab."
        
        elif "pause" in c or "resume" in c:
            pyautogui.press('space')
            logger.success("Play/Pause toggled")
            return "Done."
        
        elif "skip" in c:
            pyautogui.press('right')
            logger.success("skip forward 5 sec")
            return "Skipping ahead."
        
        elif "back" in c:
            pyautogui.press('left')
            logger.success("skiped back 5 sec")
            return "Going back."
        
        elif "volume up" in c or "increase volume" in c:
             match = re.search(r"\d+", c)
             steps = int(match.group()) if match else 5
             for _ in range(steps):
                 pyautogui.press("volumeup")
             return f"Increasing volume by {steps} steps."
        
        elif "volume down" in c or "decrease volume" in c:
            match = re.search(r"\d+", c)
            steps = int(match.group()) if match else 5
            for _ in range(steps):
                pyautogui.press("volumedown")
            return f"Decreasing volume by {steps} steps."
        
        elif "mute" in c:
            pyautogui.press('volumemute')
            logger.success("Muted")
            return "Muted."
        
        elif "weather" in c:
            city = "Delhi"
            words = c.split()
            if "in" in words:
                index = words.index("in")
                city = " ".join(words[index + 1:])
            return WeatherService.get_weather(city)
        
        elif "news" in c:
            return NewsService.get_news()

        elif 'open' in c:
                site = c.replace("open", "").strip()
                sites = {
                    "youtube": "https://youtube.com",
                    "google": "https://google.com",
                    "instagram": "https://instagram.com",
                    "linkedin": "https://linkedin.com",
                    "github": "https://github.com",
                    "ott": "https://www.1shows.org/", 
                }
                if site in sites:
                    webbrowser.open(sites[site])
                    logger.success(f"Opened {site}")
                    return f"Opening {site}."
                else:
                    webbrowser.open(f"https://www.google.com/search?q={site}")
                    return f"Searching Google for {site}."
        
        elif "play" in c:

            query = c.replace("play", "").strip()

            if self.play_youtube(query):
                return f"Playing {query}."
            return "I couldn't find that video."
        
        else:
            return "ai"
    
    def play_youtube(self, query):
        try:
            import yt_dlp
            ydl_opts ={
                'quiet': True,
                'no_warnings': True,
                'extract_flat': True,
                'skip_download': True,
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                result = ydl.extract_info(f"ytsearch1:{query}",download=False)
                
                if result and 'entries' in result and result['entries']:
                    video = result['entries'][0]
                    video_url = f"https://www.youtube.com/watch?v={video['id']}"
                    webbrowser.open(video_url)
                    logger.success(f"Playing: {video['title']}")
                    return True
                
                logger.warning("No video found")
                return False

        except Exception as e:
            logger.error(f"YouTube play failed: {e}")
            return False
            
                