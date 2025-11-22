# Iron Man AI Assistant

A versatile AI assistant with both CLI and GUI interfaces, voice recognition capabilities, and advanced AI features.

![Iron Man Assistant](https://i.imgur.com/4PUVyhE.png)

## Features

- **Dual Interface**: Choose between a command-line interface or a modern GUI
- **Voice Recognition**: Control the assistant using voice commands
- **Hybrid Interaction**: Seamlessly switch between voice and text input modes
- **Multilingual Support**: Includes Urdu language support
- **Advanced AI Integration**: Powered by Groq AI for intelligent responses
- **Image Generation**: Create images using Stability AI (requires API key)
- **Productivity Tools**: Task management, screenshots, web search, and more

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/iron-man-assistant.git
   cd iron-man-assistant
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

   Or let the launcher handle dependency installation automatically.

3. Configure API keys:
   - Groq API key in `assistant.py`
   - Stability AI API key in `assistant.py` (for image generation)

## Usage

Start the application using the launcher:

```
python launcher.py
```

This will open a launcher window where you can choose between CLI and GUI modes.

### Alternatively, launch specific modes directly:

For CLI mode:
```
python launcher.py cli
```

For GUI mode:
```
python launcher.py gui
```

## Available Commands

- **hello**: Get a welcome message
- **play music**: Play random music from YouTube
- **say time**: Get current time
- **say date**: Get current date
- **new task [task]**: Add a new task to todo list
- **speak task**: Read out all tasks
- **show work**: Show notification with tasks
- **open [app/website]**: Open specified application or website
- **screenshot**: Take a screenshot
- **wikipedia [topic]**: Search Wikipedia
- **search google [query]**: Search Google
- **generate image / create image**: Generate an image with AI
- **ask ai [question]**: Ask AI a question
- **text**: Switch to text input mode
- **voice**: Switch to voice command mode
- **stop**: Stop the voice output
- **clear chat**: Clear the chat history
- **help**: Show the help message
- **exit / quit**: Exit the program

## Mode Switching

- Say or type "voice" to switch to voice command mode
- Say or type "text" to switch to text input mode
- Say "stop" anytime to interrupt voice output

## Requirements

- Python 3.6+
- Required packages (installed automatically by launcher):
  - pyttsx3
  - SpeechRecognition
  - plyer
  - pyautogui
  - Pillow
  - wikipedia
  - pywhatkit
  - requests
  - groq
  - mtranslate
  - pyaudio (for voice recognition)

## Troubleshooting

- **Voice recognition issues**: Ensure you have PyAudio installed properly
- **API errors**: Verify your API keys for Groq and Stability AI
- **Interface issues**: Try switching between text and voice modes

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Built with Python and Tkinter
- AI features powered by Groq
- Image generation via Stability AI
- Special thanks to the open-source community for various libraries used # AI-Assistant-ChatBoot
# AI-Assistant-ChatBoot
