# Ebook Creator Agent Crew

A powerful AI-driven application that uses multi-agent collaboration to research topics and analyze data. Built with [CrewAI](https://crewai.com), this project demonstrates how specialized AI agents can work together to accomplish complex tasks.

## Features

- **Multi-Agent Collaboration**: Leverages specialized AI agents working together
- **Research Specialist Agent**: Conducts thorough internet research using Serper API
- **Data Analyst Agent**: Performs mathematical calculations and data analysis
- **Safe Code Execution**: Uses AST-based safe evaluation instead of dangerous `eval()`
- **Comprehensive Error Handling**: Robust error handling throughout the codebase
- **Type Hints & Documentation**: Fully typed and documented codebase
- **Flexible LLM Support**: Works with OpenAI GPT models and local Ollama models

## Prerequisites

- Python 3.8 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))
- Serper API key ([Get one here](https://serper.dev/))

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd Ebook_Creator_Agent_Crew
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:

   Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

   Edit `.env` and add your API keys:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   SERPER_API_KEY=your_serper_api_key_here
   ```

## Usage

Run the main application:

```bash
python main.py
```

The application will prompt you to:
1. Enter a research topic
2. Optionally specify focus areas for analysis

Example:
```
Enter the research topic: Artificial Intelligence in Healthcare
Enter specific focus areas (optional, press Enter to skip): diagnosis and treatment
```

The agents will then:
1. **Research Agent**: Search for relevant information on the topic
2. **Analysis Agent**: Analyze the findings and provide insights

## Project Structure

```
Ebook_Creator_Agent_Crew/
├── main.py                    # Main entry point and crew orchestration
├── agents.py                  # Agent definitions (Research & Analysis agents)
├── tasks.py                   # Task definitions for agents
├── tools/
│   ├── search_tools.py       # Internet search tool (Serper API)
│   └── calculator_tools.py   # Safe mathematical calculator
├── requirements.txt           # Python dependencies
├── .env.example              # Example environment variables
└── README.md                 # This file
```

## Architecture

### Agents (`agents.py`)

The project includes two specialized agents:

1. **Research Specialist Agent**
   - **Role**: Conduct thorough research on given topics
   - **Tools**: Internet search via Serper API
   - **Goal**: Find accurate information and synthesize insights

2. **Data Analyst Agent**
   - **Role**: Analyze numerical data and identify patterns
   - **Tools**: Safe mathematical calculator
   - **Goal**: Provide data-driven insights and recommendations

To create a custom agent, define:
- **Role**: The agent's job title
- **Backstory**: The agent's background and expertise
- **Goal**: What the agent aims to accomplish
- **Tools**: Available tools (search, calculator, etc.)

[More Details about Agents](https://docs.crewai.com/concepts/agents)

### Tasks (`tasks.py`)

Tasks define what agents need to accomplish:

1. **Research Task**: Gathers information on a topic
2. **Analysis Task**: Processes and interprets data

To create a custom task, define:
- **Description**: Detailed instructions for the agent
- **Expected Output**: What the task should produce
- **Agent**: Which agent will handle the task

[More Details about Tasks](https://docs.crewai.com/concepts/tasks)

### Crew (`main.py`)

The crew orchestrates agent collaboration:

- **Sequential Process**: Tasks execute in order
- **Environment Validation**: Checks for required API keys
- **Error Handling**: Graceful error management
- **Result Display**: Formatted output of crew execution

[More Details about Crew](https://docs.crewai.com/concepts/crew)

## Tools

### Search Tool (`tools/search_tools.py`)
- Uses Serper API for Google searches
- Returns top 5 results with titles, links, and snippets
- Comprehensive error handling for API failures

### Calculator Tool (`tools/calculator_tools.py`)
- Safe mathematical expression evaluation
- Supports: +, -, *, /, **, %, //
- No arbitrary code execution (secure AST-based parsing)

## Security

This project implements several security best practices:

- ✅ **No `eval()` usage**: Safe AST-based expression parsing
- ✅ **Environment variable validation**: Checks for required API keys
- ✅ **Error handling**: Comprehensive exception handling
- ✅ **Input sanitization**: Type checking and validation
- ✅ **API timeout protection**: Request timeouts prevent hanging

## Configuration

### Using Different LLM Models

The project supports multiple LLM providers:

**OpenAI Models** (default):
- GPT-3.5-turbo (fast, cost-effective)
- GPT-4 (more powerful, higher quality)

**Local Models** (via Ollama):
1. Install [Ollama](https://ollama.ai/)
2. Pull a model: `ollama pull openhermes`
3. Update agents to use `self.Ollama` instead of `self.OpenAIGPT35`

### Customizing Agents

Edit `agents.py` to modify agent behavior:
```python
def custom_agent(self) -> Agent:
    return Agent(
        role="Your Role",
        backstory="Your agent's background",
        goal="Your agent's goal",
        tools=[self.search_tool.search],  # Add tools here
        llm=self.OpenAIGPT35,  # Choose LLM
        verbose=True
    )
```

## Development

### Code Quality

The codebase follows best practices:
- Type hints throughout
- Comprehensive docstrings
- Error handling at all levels
- Clean code structure
- No unused imports or code

### Adding New Tools

1. Create a new file in `tools/` directory
2. Define a class with `@tool` decorated methods
3. Import and instantiate in `agents.py`
4. Add to agent's tools list

Example:
```python
from langchain.tools import tool

class MyCustomTool:
    @tool("Tool description")
    def my_tool(input: str) -> str:
        """Tool documentation."""
        # Implementation
        return result
```

## Troubleshooting

### Common Issues

**"Missing required environment variables"**
- Ensure `.env` file exists with valid API keys
- Check that variable names match exactly: `OPENAI_API_KEY`, `SERPER_API_KEY`

**"Error: Unauthorized" (Serper API)**
- Verify your Serper API key is correct
- Check your Serper account has active credits

**"Rate limit exceeded" (OpenAI)**
- You've hit OpenAI's rate limits
- Wait a few moments or upgrade your OpenAI plan

## Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Add type hints and docstrings to new code
4. Test your changes thoroughly
5. Commit with clear messages: `git commit -m "Add amazing feature"`
6. Push to your branch: `git push origin feature/amazing-feature`
7. Open a Pull Request

## Resources

- [CrewAI Documentation](https://docs.crewai.com)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Serper API Documentation](https://serper.dev/docs)
- [LangChain Documentation](https://python.langchain.com)

## License

This project is provided as-is for educational and development purposes.

## Support

For issues, questions, or contributions, please open an issue on the GitHub repository.