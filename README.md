# 🤖 AI-Powered Vehicle Comparator with CrewAI

A sophisticated Streamlit application that combines the power of CrewAI agents with vehicle comparison capabilities. This app features specialized AI agents for vehicles, programming, and technology questions with a ChatGPT-style typing effect.

## 🌟 Features

### 🚗 **Intelligent AI Agents**
- **Vehicle Expert Agent**: Comprehensive car comparisons, specifications, and automotive advice
- **Programming Expert Agent**: Python, JavaScript, and general programming guidance
- **AI Technology Expert Agent**: Latest developments in AI, machine learning, and emerging tech

### 💬 **Advanced Chat Interface**
- Real-time typing effect like ChatGPT
- Smart question routing to appropriate agents
- Fallback system for offline operation
- Interactive sidebar with agent status

### 🛡️ **Security & Reliability**
- Secure API key input (password masked)
- Robust error handling
- Graceful fallback to local responses
- Session state management

## 🔑 How to Get OpenAI API Key

1. **Visit OpenAI Platform**: Go to [https://platform.openai.com](https://platform.openai.com)
2. **Sign Up/Login**: Create an account or log in to your existing account
3. **Navigate to API Keys**: Click on your profile → "View API keys" or go directly to [API Keys page](https://platform.openai.com/api-keys)
4. **Create New Key**: Click "Create new secret key"
5. **Name Your Key**: Give it a descriptive name like "Vehicle Comparator App"
6. **Copy & Save**: Copy the key immediately (you won't see it again!)
7. **Set Usage Limits**: Consider setting usage limits in your OpenAI dashboard
8. **Add Billing**: Add a payment method if you plan to use beyond free tier

⚠️ **Important**: Never share your API key publicly or commit it to version control!

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API key ([Get yours here](#-how-to-get-openai-api-key))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/abhiyashthakur/ai-vehicle-comparator.git
   cd ai-vehicle-comparator
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   - **Windows:**
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **macOS/Linux:**
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

6. **Open your browser**
   - Navigate to `http://localhost:8501`
   - Enter your OpenAI API key when prompted

## 🎯 Usage

### Asking Questions
The app intelligently routes your questions to the appropriate expert:

- **Vehicle Questions**: "What's the difference between sedan and SUV?"
- **Programming Questions**: "What is Python?" or "How to code in JavaScript?"
- **AI/Tech Questions**: "What is agentic AI?" or "Explain machine learning"

### Example Interactions
```
User: "Tesla vs BMW comparison"
→ Routes to Vehicle Expert Agent

User: "How to learn Python programming?"
→ Routes to Programming Expert Agent

User: "What is artificial intelligence?"
→ Routes to AI Technology Expert Agent
```

## 🔧 Configuration

### Environment Variables
You can set your OpenAI API key as an environment variable:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

Or use a `.env` file:
```
OPENAI_API_KEY=your-api-key-here
```

### Customization
- **Typing Speed**: Adjust `time.sleep(0.05)` in the `typing_effect` function
- **Agent Roles**: Modify agent backstories in the `setup_crew()` function
- **Question Bank**: Add more fallback responses in the `question_bank` dictionary

## 📁 Project Structure
```
ai-vehicle-comparator/
├── app.py                   # Main Streamlit application
├── requirements.txt         # Python dependencies
├── README.md               # Project documentation
├── CONTRIBUTING.md         # How to contribute
├── .gitignore              # Git ignore rules
├── .env.example            # Environment variables template
└── LICENSE                 # MIT License
```

## 🛠️ Built With

- **[Streamlit](https://streamlit.io/)** - Web application framework
- **[CrewAI](https://github.com/joaomdmoura/crewAI)** - Multi-agent AI framework
- **[OpenAI](https://openai.com/)** - Language model API
- **Python 3.8+** - Programming language

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🐛 Troubleshooting

### Common Issues

**CrewAI agents not working?**
- Ensure your OpenAI API key is valid
- Check your internet connection
- Verify API key has sufficient credits

**Streamlit app won't start?**
- Make sure you're in the correct virtual environment
- Check if all dependencies are installed: `pip install -r requirements.txt`

**Import errors?**
- Activate your virtual environment
- Reinstall dependencies: `pip install -r requirements.txt`

## 📈 Future Enhancements

- [ ] Add more specialized agents (Finance, Health, etc.)
- [ ] Implement conversation memory
- [ ] Add voice input/output
- [ ] Create mobile-responsive design
- [ ] Add conversation export functionality

## 🙏 Acknowledgments

- CrewAI team for the amazing multi-agent framework
- Streamlit for the intuitive web app framework
- OpenAI for powerful language models

---

Made with ❤️ by Abhiyash Thakur

## 📞 Support

If you have any questions or need help, please:
- Open an issue on GitHub
- Contact: abhiyashthakur@proton.me