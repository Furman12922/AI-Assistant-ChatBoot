import pyttsx3
import speech_recognition as sr
import random
import webbrowser
import datetime
from plyer import notification
import pyautogui
import time
import os
from PIL import Image
import wikipedia
import pywhatkit as pwk
import requests
import base64
import threading
import json
from typing import Dict, List, Optional
import sys

from groq import Groq

# Initialize the Groq client with your API key
client = Groq(api_key="change your own API key")
# For API key
# Search your Chroom, Grog Cloud ( First you need login(Free)) API key press first link and enter the create API..
# Enter the name of project and generate api key and copy past to above.

# Add Stability AI API key for image generation
# STABILITY_API_KEY = "your-stability-api-key"  # Replace with your actual API key

engine = pyttsx3.init()
voices = engine.getProperty('voices')  # getting details of current voice
engine.setProperty('voice', voices[1].id)
engine.setProperty("rate", 150)  # set volume speed

# Flag to control voice output
stop_speaking = False

# Global variable for todo list (assuming it was meant to be persistent)
todo_list = []
#voicce command
# Command suggestions system
# When you can switch Voice Command mode, You just Say, Underscore hello, Underscore, Play music ett
# This is just Demo..........
class CommandSuggestions:
    def __init__(self):
        self.commands = {
            "hello": "Get a welcome message",
            "play music": "Play random music from YouTube",
            "say time": "Get current time",
            "say date": "Get current date",
            "new task": "Add a new task to todo list",
            "speak task": "Read out all tasks",
            "show work": "Show notification with tasks",
            "open": "Open specified application or website",
            "screenshot": "Take a screenshot",
            "wikipedia": "Search Wikipedia",
            "search google": "Search Google",
            "generate image": "Generate an image with AI",
            "ask ai": "Ask AI a question",
            "text": "Switch to text input mode",
            "voice": "Switch to voice command mode",
            "stop": "Stop the voice output",
            "help": "Show help message",
            "exit": "Exit the program"
        }
    
    def get_suggestions(self, partial_command):
        suggestions = []
        for cmd in self.commands:
            if partial_command.lower() in cmd.lower():
                suggestions.append(cmd)
        return suggestions[:5]  # Return top 5 suggestions

# Initialize suggestions
command_suggestions = CommandSuggestions()

# Update the speak function
def speak(audio, text_output_func=None):
    global stop_speaking
    stop_speaking = False
    
    if text_output_func:
        text_output_func(audio)
    else:
        print(audio)
    
    # Split the text into sentences to allow interruption
    sentences = audio.split('.')
    
    for sentence in sentences:
        if sentence.strip() and not stop_speaking:
            engine.say(sentence.strip())
            engine.runAndWait()
            
            if stop_speaking:
                break

def stop_voice():
    global stop_speaking
    stop_speaking = True
    engine.stop()

def listen_for_stop():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for 'stop' command...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source, phrase_time_limit=2)
    
    try:
        command = r.recognize_google(audio, language='en-pk').lower()
        if "stop" in command:
            return True
    except:
        pass
    return False

def command():
    content = " "
    while content == " ":
        # obtain audio from the microphone
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Say something!")
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source)
            
        # recognize speech using Google Speech Recognition
        try:
            content = r.recognize_google(audio, language='en-pk')
            print("You said..........." + content)
            
            # Check if the command is to stop speaking
            if "stop" in content.lower():
                stop_voice()
                return "stop"
                
        except Exception as e:
            print("Please try again...")
    return content

def whatsapp_message(output_func=speak):
    output_func("Opening WhatsApp")
    webbrowser.open("https://web.whatsapp.com/")
    time.sleep(10)  # Give time for WhatsApp to load
    
    # Click on the first chat (you might need to adjust coordinates)
    pyautogui.click(x=200, y=200)  # Adjust these coordinates based on your screen
    
    # Read the last few messages
    output_func("Would you like me to read the last messages?")
    response = command().lower()
    if "yes" in response:
        # This is a simplified version - in reality you'd need to capture screen text with OCR
        # For demonstration, we'll just simulate reading messages
        output_func("The last messages are: Hello, How are you? I'm fine, thank you.")
    
    # Ask if user wants to send a message
    output_func("Would you like to send a message?")
    response = command().lower()
    if "yes" in response:
        output_func("What message would you like to send?")
        message = command()
        output_func(f"You want to send: {message}. Should I proceed?")
        confirmation = command().lower()
        if "yes" in confirmation:
            pyautogui.typewrite(message)
            pyautogui.press('enter')
            output_func("Message sent successfully")
        else:
            output_func("Message not sent")

def take_screenshot(output_func=speak):
    output_func("Taking screenshot")
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"screenshot_{timestamp}.png"
    
    # Create screenshots directory if it doesn't exist
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")
    
    # Take screenshot
    screenshot = pyautogui.screenshot()
    screenshot.save(f"screenshots/{filename}")
    output_func(f"Screenshot saved as {filename}")
# This line of code is advance based.......
# def generate_image(prompt, output_func=speak):
#     """Generate an image using Stability AI API based on text prompt"""
#     output_func("Generating image based on your prompt")
    
#     try:
#         # Create the output directory if it doesn't exist
#         if not os.path.exists("generated_images"):
#             os.makedirs("generated_images")
            
#         # Stability AI API endpoint
#         url = "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image"
        
#         headers = {
#             "Accept": "application/json",
#             "Content-Type": "application/json",
#             "Authorization": f"Bearer {STABILITY_API_KEY}",
#         }
        
#         body = {
#             "text_prompts": [
#                 {
#                     "text": prompt,
#                     "weight": 1.0
#                 }
#             ],
#             "cfg_scale": 7,
#             "height": 1024,
#             "width": 1024,
#             "samples": 1,
#             "steps": 30,
#         }
        
#         response = requests.post(url, headers=headers, json=body)
        
#         if response.status_code != 200:
#             output_func(f"Error generating image: {response.text}")
#             return False
            
#         data = response.json()
#         timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
#         image_path = f"generated_images/image_{timestamp}.png"
        
#         # Save the image
#         for i, image in enumerate(data["artifacts"]):
#             with open(image_path, "wb") as f:
#                 f.write(base64.b64decode(image["base64"]))
        
#         output_func(f"Image generated and saved as {image_path}")
        
#         # Open the image
#         img = Image.open(image_path)
#         img.show()
        
#         return True
    
#     except Exception as e:
#         output_func(f"Error generating image: {str(e)}")
#         return False

# Updated AI response function
def ai_get_response(query, output_func=None):
    if output_func is None:
        output_func = speak # By default, use speak function for output
    try:
        # If `query` is a list of messages (chat format), pass it directly
        if isinstance(query, list):
            response = client.chat.completions.create(
                messages=query,
                model="llama3-70b-8192"  # Replace with your specific model name
            )
        else:
            # If `query` is a string, wrap it in a chat format
            response = client.chat.completions.create(
                messages=[
                    {"role": "user", "content": query}
                ],
                model="llama3-70b-8192"
            )
        
        # Extract the response content
        response_message = response.choices[0].message.content.strip()
        output_func(response_message)
        return response_message
    except Exception as e:
        output_func(f"Error generating AI response: {e}")
        return f"Error generating AI response: {e}"

def text_input():
    """Get input from text instead of voice"""
    try:
        user_input = input("Type your command: ")
        return user_input.lower()
    except Exception as e:
        print(f"Error with text input: {e}")
        return " "

def text_output(text):
    """Print text to console without speaking it"""
    print(text)
    return
# Text command
# when you switch text mode, you just write, "hello, "ply music, etc.........
# This is just Demo You can chane your own command
def show_help(output_func):
    """Display available commands and functionalities"""
    output_func("Available commands:")
    output_func("hello Get a welcome message")
    output_func("play music Play random music from YouTube")
    output_func("say time Get current time")
    output_func("say date Get current date")
    output_func("new task  Add a new task to todo list")
    output_func("speak task Read out all tasks")
    output_func("show work Show notification with tasks")
    output_func("open [app/website] Open specified application or website")
    output_func("screenshot Take a screenshot")
    output_func("wikipedia [topic]: Search Wikipedia")
    output_func("search google [query]: Search Google")
    output_func("generate image / create image: Generate an image with AI")
    output_func("ask ai [question] Ask AI a question")
    output_func("text Switch to text input mode")
    output_func("voice Switch to voice command mode")
    output_func("stop Stop the voice output")
    output_func("help Show this help message")
    output_func("exit / quit Exit the program")

# Add new commands for settings management
def handle_settings_command(request: str, output_func):
    if "set voice speed" in request:
        try:
            speed = int(request.split("set voice speed")[1].strip())
            output_func(f"Voice speed set to {speed}")
        except:
            output_func("Please provide a valid number for voice speed")
    
    elif "set language" in request:
        lang = request.split("set language")[1].strip()
        output_func(f"Language set to {lang}")
    
    elif "set theme" in request:
        theme = request.split("set theme")[1].strip()
        output_func(f"Theme set to {theme}")
    
    elif "show settings" in request:
        output_func("Current settings:")
        output_func(f"Voice speed: {engine.getProperty('rate')}")
        output_func(f"Language: {engine.getProperty('voice')[0].id}")
        output_func(f"Theme: {engine.getProperty('voice')[1]}")
    
    elif "add alias" in request:
        try:
            alias, command = request.split("add alias")[1].strip().split(" to ")
            output_func(f"Alias '{alias}' added for command '{command}'")
        except:
            output_func("Please use format: add alias [alias] to [command]")

def handle_command(request: str, output_func):
    # Apply command aliases first
    aliases = command_suggestions.commands
    for alias, command in aliases.items():
        if request.startswith(alias):
            request = request.replace(alias, command, 1)
            break

    if "hello" in request:
        output_func("Welcome, How can I help you?")
    elif "play music" in request:
        output_func("Playing music")
        song = random.randint(1, 3)
        if song == 1:
            webbrowser.open("https://www.youtube.com/watch?v=vW7sbaVWYqE")
        elif song == 2:
            webbrowser.open("https://www.youtube.com/watch?v=wzaJALHPyzE")
        elif song == 3:
            webbrowser.open("https://www.youtube.com/watch?v=quNfN3M6CKU")
    elif "say time" in request:
        now_time = datetime.datetime.now().strftime("%H:%M")
        output_func("Current time is " + str(now_time))
    elif "say date" in request:
        now_time = datetime.datetime.now().strftime("%d:%m")
        output_func("Current date is " + str(now_time))
    elif "new task" in request:
        task = request.replace("new task", "").strip()
        if task:
            todo_list.append(task)
            output_func(f"Task '{task}' added to your to-do list.")
        else:
            output_func("Please specify a task to add.")
    elif "speak task" in request:
        if todo_list:
            output_func("Your tasks are:")
            for i, task in enumerate(todo_list):
                output_func(f"Task {i+1}. {task}")
        else:
            output_func("You have no tasks.")
    elif "show work" in request:
        if todo_list:
            notification_title = "Your Tasks"
            notification_message = "\n".join(todo_list)
            notification.notify(
                title = notification_title,
                message = notification_message,
                app_name = "Olexa AI Assistant"
            )
            output_func("Tasks displayed as a notification.")
        else:
            output_func("You have no tasks to show.")
    elif "open" in request:
        app_or_website = request.replace("open", "").strip()
        output_func(f"Attempting to open {app_or_website}")
        try:
            webbrowser.open(app_or_website)
        except Exception as e:
            output_func(f"Could not open {app_or_website}: {e}")
    elif "screenshot" in request:
        take_screenshot(output_func)
    elif "wikipedia" in request:
        search_query = request.replace("wikipedia", "").strip()
        if search_query:
            output_func(f"Searching Wikipedia for {search_query}...")
            try:
                summary = wikipedia.summary(search_query, sentences=2)
                output_func(f"Wikipedia: {summary}")
            except wikipedia.exceptions.DisambiguationError as e:
                output_func(f"Wikipedia found multiple results for {search_query}. Please be more specific. Options: {e.options[:5]}")
            except wikipedia.exceptions.PageError:
                output_func(f"Could not find anything on Wikipedia for {search_query}.")
        else:
            output_func("Please provide a topic to search on Wikipedia.")
    elif "search google" in request:
        query = request.replace("search google", "").strip()
        if query:
            output_func(f"Searching Google for {query}")
            search_url = f"https://www.google.com/search?q={query}"
            webbrowser.open(search_url)
        else:
            output_func("Please provide a query to search on Google.")
    # elif "generate image" in request or "create image" in request:
    #     prompt = request.replace("generate image", "").replace("create image", "").strip()
    #     if prompt:
    #         output_func(f"Generating image with prompt: {prompt}")
    #         generate_image(prompt, output_func)
    #     else:
    #         output_func("Please provide a prompt for image generation.")
    # elif "help" in request:
    #     show_help(output_func)
    # elif "exit" in request or "quit" in request:
    #     output_func("Goodbye!")
    #     sys.exit()
    # else:
    #     output_func("Sorry, I don't understand that command. Type 'help' for available commands.")

def main_process():
    print("\n===== Olexa AI Assistant =====")
    print("Type 'help' for available commands or 'exit' to quit.")
    print("You can use both text and voice commands.")
    print("Type 'voice' to switch to voice mode, 'text' to switch to text mode.")
    
    # Initialize input mode (default to text)
    input_mode = "text"
    
    while True:
        try:
            if input_mode == "text":
                user_input = input("\nEnter command: ").strip().lower()
            else:  # voice mode
                print("\nListening for voice command...")
                user_input = command()
            
            if user_input == "exit" or user_input == "quit":
                speak("Goodbye!")
                break
            elif user_input == "voice":
                input_mode = "voice"
                speak("Switched to voice command mode")
                continue
            elif user_input == "text":
                input_mode = "text"
                speak("Switched to text command mode")
                continue
                
            # Process the command
            handle_command(user_input, speak)
            
        except KeyboardInterrupt:
            speak("Goodbye!")
            break
        except Exception as e:
            print(f"Error: {str(e)}")
            speak(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main_process()