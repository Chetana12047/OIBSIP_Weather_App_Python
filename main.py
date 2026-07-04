import os
from dotenv import load_dotenv
import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO

# ---------------- API KEY ---------------- #

load_dotenv()
API_KEY = os.getenv("API_KEY")

# ---------------- GET WEATHER FUNCTION ---------------- #
# ---------------- AUTO LOCATION DETECTION ---------------- #

def detect_location():

    try:

        response = requests.get("https://ipinfo.io/json")

        data = response.json()

        city = data["city"]

        city_entry.delete(0, tk.END)

        city_entry.insert(0, city)

        get_weather()

    except:

        result_label.config(
            text="Unable to detect location.",
            fg="red"
        )

def get_weather():

    city = city_entry.get().strip()

    if city == "":

        result_label.config(
            text="Please enter a city name.",
            fg="red"
        )

        return

    url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"q={city}&appid={API_KEY}&units=metric"
    )

    try:

        response = requests.get(url)

        data = response.json()

        if data["cod"] != 200:

            result_label.config(
                text="City not found.",
                fg="red"
            )

            return

        # WEATHER DATA

        city_name = data["name"]

        country = data["sys"]["country"]

        temperature_c = data["main"]["temp"]

        temperature_f = (temperature_c * 9/5) + 32

        humidity = data["main"]["humidity"]

        condition = data["weather"][0]["description"]

        wind_speed = data["wind"]["speed"]
        # WEATHER ICON

        icon_code = data["weather"][0]["icon"]
        
        icon_url = (
            f"https://openweathermap.org/img/wn/"
            f"{icon_code}@2x.png"
        )
        
        icon_response = requests.get(icon_url)
        
        icon_image = Image.open(
            BytesIO(icon_response.content)
        )
        
        icon_photo = ImageTk.PhotoImage(icon_image)
        
        weather_icon_label.config(image=icon_photo)
        
        weather_icon_label.image = icon_photo

        # DISPLAY RESULT

        weather_text = (
            f"📍 {city_name}, {country}\n\n"
            f"🌡 Temperature: {temperature_c} °C "
            f"({round(temperature_f, 2)} °F)\n\n"
            f"💧 Humidity: {humidity}%\n\n"
            f"☁ Condition: {condition.title()}\n\n"
            f"🌬 Wind Speed: {wind_speed} m/s"
        )

        result_label.config(
            text=weather_text,
            fg="#222222"
        )

    except requests.exceptions.ConnectionError:

        result_label.config(
            text="Network error. Check internet connection.",
            fg="red"
        )

    except requests.exceptions.Timeout:

        result_label.config(
            text="Request timed out.",
            fg="red"
        )

    except Exception as e:

        result_label.config(
            text=f"Error: {str(e)}",
            fg="red"
        )

# ---------------- CLEAR FUNCTION ---------------- #

def clear_fields():

    city_entry.delete(0, tk.END)

    result_label.config(text="")

# ---------------- GUI WINDOW ---------------- #

window = tk.Tk()

window.title("Advanced Weather App")

window.geometry("700x650")

window.config(bg="#DFF6FF")

# ---------------- HEADING ---------------- #

heading = tk.Label(
    window,
    text="Advanced Weather App",
    font=("Arial", 28, "bold"),
    bg="#DFF6FF",
    fg="#222222"
)

heading.pack(pady=25)

# ---------------- SUBHEADING ---------------- #

subheading = tk.Label(
    window,
    text="Get real-time weather updates",
    font=("Arial", 14),
    bg="#DFF6FF",
    fg="#555555"
)

subheading.pack()

# ---------------- CITY LABEL ---------------- #

city_label = tk.Label(
    window,
    text="Enter City Name",
    font=("Arial", 15, "bold"),
    bg="#DFF6FF"
)

city_label.pack(pady=(30, 10))

# ---------------- CITY ENTRY ---------------- #

city_entry = tk.Entry(
    window,
    font=("Arial", 16),
    width=28,
    justify="center",
    relief="solid",
    bd=2
)

city_entry.pack(ipady=8)

# ---------------- GET WEATHER BUTTON ---------------- #
# ---------------- AUTO LOCATION BUTTON ---------------- #

location_button = tk.Button(
    window,
    text="Use Current Location",
    font=("Arial", 13, "bold"),
    bg="#81C784",
    fg="black",
    activebackground="#66BB6A",
    activeforeground="black",
    width=20,
    height=2,
    relief="raised",
    bd=3,
    cursor="hand2",
    command=detect_location
)

location_button.pack(pady=10)

weather_button = tk.Button(
    window,
    text="Get Weather",
    font=("Arial", 15, "bold"),
    bg="#4FC3F7",
    fg="black",
    activebackground="#29B6F6",
    activeforeground="black",
    width=20,
    height=2,
    relief="raised",
    bd=3,
    cursor="hand2",
    command=get_weather
)

weather_button.pack(pady=30)
# ---------------- WEATHER ICON ---------------- #

weather_icon_label = tk.Label(
    window,
    bg="#DFF6FF"
)

weather_icon_label.pack()

# ---------------- RESULT LABEL ---------------- #

result_label = tk.Label(
    window,
    text="",
    font=("Arial", 16),
    bg="#DFF6FF",
    wraplength=550,
    justify="center"
)

result_label.pack(pady=20)

# ---------------- CLEAR BUTTON ---------------- #

clear_button = tk.Button(
    window,
    text="Clear",
    font=("Arial", 15, "bold"),
    bg="#EF5350",
    fg="black",
    activebackground="#E53935",
    activeforeground="black",
    width=20,
    height=2,
    relief="raised",
    bd=3,
    cursor="hand2",
    command=clear_fields
)

clear_button.pack(pady=20)

# ---------------- FOOTER ---------------- #

footer = tk.Label(
    window,
    text="Built with Python, Tkinter and OpenWeatherMap API",
    font=("Arial", 11),
    bg="#DFF6FF",
    fg="#666666"
)

footer.pack(side="bottom", pady=15)

# ---------------- OPEN WINDOW IN FRONT ---------------- #

window.update_idletasks()

window.deiconify()

window.attributes("-topmost", True)

window.lift()

window.focus_force()

window.after(
    800,
    lambda: window.attributes("-topmost", False)
)

# ---------------- RUN WINDOW ---------------- #

window.mainloop()