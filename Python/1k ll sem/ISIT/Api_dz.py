import requests
import pandas as pd
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk, messagebox

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather Data Fetcher")
        
        self.api_key = "7c7d88f99b826e4dacd82eca1a330b01"
        
        self.create_widgets()
    
    def create_widgets(self):
        ttk.Label(self.root, text="City:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.city_entry = ttk.Entry(self.root, width=30)
        self.city_entry.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(self.root, text="Country Code (e.g., US):").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.country_entry = ttk.Entry(self.root, width=30)
        self.country_entry.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(self.root, text="API Key:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.api_entry = ttk.Entry(self.root, width=30)
        self.api_entry.insert(0, self.api_key)
        self.api_entry.grid(row=2, column=1, padx=5, pady=5)
        
        self.fetch_button = ttk.Button(self.root, text="Fetch Weather Data", command=self.fetch_weather_data)
        self.fetch_button.grid(row=3, column=0, columnspan=2, pady=10)
        
        self.result_text = tk.Text(self.root, height=15, width=60, state="disabled")
        self.result_text.grid(row=4, column=0, columnspan=2, padx=5, pady=5)
        
        self.weather_data = None
        self.forecast_df = None
    
    def fetch_weather_data(self):
        city = self.city_entry.get()
        country = self.country_entry.get()
        api_key = self.api_entry.get() or self.api_key
        
        if not city:
            messagebox.showerror("Error", "Please enter a city name")
            return
        
        base_url = "http://api.openweathermap.org/data/2.5/forecast"
        params = {
            'q': f"{city},{country}",
            'appid': api_key,
            'units': 'metric'
        }
        
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        
        data = response.json()
        self.weather_data = data
        
        forecast_list = []
        for forecast in data['list']:
            forecast_dict = {
                'datetime': forecast['dt_txt'],
                'temp': forecast['main']['temp'],
                'temp_min': forecast['main']['temp_min'],
                'temp_max': forecast['main']['temp_max'],
                'humidity': forecast['main']['humidity'],
                'pressure': forecast['main']['pressure'],
                'weather': forecast['weather'][0]['main'],
                'wind_speed': forecast['wind']['speed']
            }
            forecast_list.append(forecast_dict)
        
        self.forecast_df = pd.DataFrame(forecast_list)
        
        self.display_results(data)
    
    def display_results(self, data):
        self.result_text['state'] = 'normal'
        self.result_text.delete(1.0, tk.END)
        
        try:
            city = data['city']['name']
            country = data['city']['country']
            self.result_text.insert(tk.END, f"Weather forecast for {city}, {country}\n\n")
            
            for i, forecast in enumerate(data['list'][:5]):
                date = forecast['dt_txt']
                temp = forecast['main']['temp']
                weather = forecast['weather'][0]['description']
                self.result_text.insert(tk.END, f"{date}: {temp}°C, {weather}\n")
            
            if self.forecast_df is not None:
                avg_temp = self.forecast_df['temp'].mean()
                max_temp = self.forecast_df['temp'].max()
                min_temp = self.forecast_df['temp'].min()
                
                self.result_text.insert(tk.END, f"\nSummary:\n")
                self.result_text.insert(tk.END, f"Average temperature: {avg_temp:.1f}°C\n")
                self.result_text.insert(tk.END, f"Max temperature: {max_temp:.1f}°C\n")
                self.result_text.insert(tk.END, f"Min temperature: {min_temp:.1f}°C\n")
        
        except KeyError as e:
            self.result_text.insert(tk.END, f"Error displaying data: missing key {str(e)}")
        
        self.result_text['state'] = 'disabled'

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()