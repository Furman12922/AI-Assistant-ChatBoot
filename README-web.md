# Iron Man AI Assistant - Web Interface

A modern web interface for the Iron Man AI Assistant with voice commands, chat interface, and AI integration.

![Iron Man Web Assistant](https://i.imgur.com/4PUVyhE.png)

## Features

- **Beautiful UI**: Modern, responsive Iron Man-themed interface
- **Voice Commands**: Speak directly to your assistant through your browser
- **Text Commands**: Type commands and questions with real-time responses
- **Quick Commands**: One-click buttons for common actions
- **Help System**: Built-in guide for available commands
- **AI Integration**: Connects to the Python backend for intelligent responses

## Getting Started

### Prerequisites

- Python 3.6+ with pip
- Modern web browser (Chrome, Firefox, Edge recommended for best speech support)
- All requirements from the main assistant

### Installation

1. Install the Flask web server and CORS support:
   ```
   pip install flask flask-cors
   ```

2. Make sure all dependencies from the main assistant are installed:
   ```
   pip install -r requirements.txt
   ```

### Running the Web Interface

1. Start the backend server:
   ```
   python server.py
   ```

2. Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

3. Enjoy your Iron Man Assistant in the browser!

## Using the Interface

### Text Commands

1. Type your command in the input box at the bottom
2. Press Enter or click the Send button
3. View the response in the chat area

### Voice Commands

1. Click the microphone button or press Alt+V
2. Speak your command clearly
3. The interface will automatically process your command
4. To stop voice mode, say "text" or click the microphone again

### Quick Commands

Use the buttons at the top for common actions:
- **Time**: Get the current time
- **Date**: Get the current date
- **Tasks**: View your task list
- **Screenshot**: Take a screenshot
- **Clear**: Clear the chat history

### Additional Features

- Press F1 or click the Help button to see all available commands
- Press Esc or click the Stop button to stop voice output
- Press Ctrl+L to clear the chat

## Integration with Backend

The web interface connects to the Python backend (assistant.py) via a Flask server,
maintaining all the functionality of the original assistant:

- AI responses via Groq
- Task management
- Wikipedia searches
- Web searches
- Image generation (requires Stability AI API key)

## Browser Compatibility

Speech features work best in:
- Chrome
- Edge
- Firefox (may require enabling speech recognition)

Safari has limited speech support.

## Troubleshooting

- **Voice recognition not working**: Make sure your browser has permission to use your microphone
- **Backend connection issues**: Check that server.py is running and no firewall is blocking port 5000
- **Missing features**: Some system-level features (like screenshots) may be limited in the web interface

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Built with HTML5, CSS3, and JavaScript
- Backend powered by Flask and assistant.py
- Icons from Material Icons
- Fonts from Google Fonts 