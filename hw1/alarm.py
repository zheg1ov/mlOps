import time
import webbrowser
from datetime import datetime

import schedule


class YouTubeAlarm:
    def __init__(self):
        self.video_url = "https://www.youtube.com/watch?v=YlUKcNNmywk&list=RDYlUKcNNmywk&start_radio=1"  # Ваше видео
        self.alarm_time = "08:00"  # Время будильника (24-часовой формат)
    
    def wake_up(self):
        """Функция, которая запускается по будильнику"""
        current_time = datetime.now().strftime("%H:%M:%S")
        print(f"🔔 Доброе утро! Время: {current_time}")
        print("🎵 Запускаю ваш будильник...")
        
        # Открываем видео в браузере
        webbrowser.open(self.video_url)
        
        # Можно открыть в полноэкранном режиме (работает не во всех браузерах)
        # webbrowser.open(self.video_url + "&autoplay=1")
    
    def set_alarm(self, alarm_time):
        """Устанавливает время будильника"""
        self.alarm_time = alarm_time
        print(f"⏰ Будильник установлен на {alarm_time}")
    
    def run_scheduler(self):
        """Запускает планировщик"""
        schedule.every().day.at(self.alarm_time).do(self.wake_up)
        
        print(f"🚀 Будильник активен. Ожидаю {self.alarm_time}...")
        print("Для выхода нажмите Ctrl+C")
        
        try:
            while True:
                schedule.run_pending()
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n❌ Будильник остановлен")
        

# Использование
if __name__ == "__main__":
    alarm = YouTubeAlarm()
    alarm.set_alarm("07:00")  # Установите нужное время
    alarm.run_scheduler()
