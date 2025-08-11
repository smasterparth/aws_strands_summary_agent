# AWS Strands Summary Agent

A powerful AI agent built with the Strands framework that can read, understand, and summarize files using Anthropic's Claude model. This agent provides automated document processing capabilities with optional text-to-speech functionality.

## 🚀 Features

- **File Operations**: Read and write files with intelligent content processing
- **AI-Powered Summarization**: Uses Claude 3.7 Sonnet for high-quality text summarization
- **Markdown Output**: Automatically formats summaries in clean Markdown
- **Text-to-Speech**: Optional speech synthesis using pyttsx3
- **Directory Management**: Automatically creates output directories as needed
- **Flexible Model Support**: Configurable to work with different AI models (Anthropic, OpenAI, AWS Bedrock)

## 📋 Prerequisites

- Python 3.10 or higher
- Anthropic API key
- [UV package manager](https://docs.astral.sh/uv/) (recommended) or pip

## 🔧 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/smasterparth/aws_strands_summary_agent.git
   cd aws_strands_summary_agent
   ```

2. **Install dependencies using UV (recommended):**
   ```bash
   uv sync
   ```

   **Or using pip:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   Create a `.env` file in the project root:
   ```
   ANTHROPIC_API_KEY=your_anthropic_api_key_here
   ```

## 🚀 Usage

### Basic Usage

The agent is configured to read a file from the `docs/` directory, create a summary, and save it to the `results/` directory:

```bash
python app.py
```

By default, this will:
- Read `docs/chapter10.txt`
- Generate a concise summary
- Save the summary as `results/chapter10.md`
- Create the `results` directory if it doesn't exist
- Overwrite existing files if necessary

### Customizing the Agent

You can modify the agent's behavior by editing `app.py`:

```python
# Example: Process a different file
agent(
    "Open 'docs/your_file.txt', create a detailed summary, and save it as 'results/your_summary.md'"
)

# Example: Enable text-to-speech
agent = Agent(
    model=model,
    system_prompt=system_prompt,
    tools=[file_read, file_write, speak],  # Include speak tool
)
```

### Available Tools

The agent comes with three main tools:

- **`file_read`**: Read content from any file
- **`file_write`**: Write content to files (creates directories as needed)
- **`speak`**: Convert text to speech (optional)

## 🏗️ Project Structure

```
aws_strands_summary_agent/
├── app.py                 # Main application file
├── test_speech.py         # Text-to-speech testing
├── docs/                  # Input documents directory
│   └── chapter10.txt      # Sample input file
├── results/               # Output directory (created automatically)
├── pyproject.toml         # Project configuration
├── uv.lock               # UV dependency lock file
├── .python-version       # Python version specification
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## ⚙️ Configuration

### Model Configuration

The agent uses Anthropic's Claude 3.7 Sonnet by default. You can modify the model configuration in `app.py`:

```python
# Current configuration
model = AnthropicModel(
    client_args={"api_key": os.getenv("ANTHROPIC_API_KEY")},
    model_id="claude-3-7-sonnet-latest",
    max_tokens=1000,
    temperature=0.7
)

# Alternative configurations (commented in code)
# model = BedrockModel(model_id="anthropic.claude-instant-v1")
# model = OpenAIModel(model="gpt-4")
```

### System Prompt

The agent's behavior is controlled by a system prompt that defines its capabilities:

- File reading and understanding
- Content summarization
- File creation and writing
- Directory listing and management
- Text-to-speech output

## 🧪 Testing

Test the text-to-speech functionality:

```bash
python test_speech.py
```

This will play a test audio message to verify your system's audio setup.

## 📦 Dependencies

Core dependencies include:

- **strands-agents**: Main framework for building AI agents
- **strands-agents-tools**: Pre-built tools for file operations and speech
- **anthropic**: Official Anthropic API client
- **pyttsx3**: Text-to-speech synthesis
- **python-dotenv**: Environment variable management

## 🔒 Security Notes

- Keep your API keys secure and never commit them to version control
- The `.env` file is gitignored by default
- Review file permissions when processing sensitive documents

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is open source. Please check the repository for license details.

## 🔗 Related Resources

- [Strands Framework Documentation](https://strands-ai.github.io/strands/)
- [Anthropic API Documentation](https://docs.anthropic.com/)
- [UV Package Manager](https://docs.astral.sh/uv/)

## 💡 Example Use Cases

- **Document Processing**: Automatically summarize research papers, reports, or chapters
- **Content Creation**: Generate concise overviews from lengthy documents
- **Accessibility**: Convert written content to audio summaries
- **Batch Processing**: Process multiple documents in sequence
- **Educational**: Create study notes from textbook chapters

---

**Note**: This project demonstrates the power of combining AI agents with practical file operations for automated document processing workflows.
