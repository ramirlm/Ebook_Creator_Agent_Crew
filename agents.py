"""Custom agent definitions for the CrewAI framework."""

from typing import Optional
from crewai import Agent
from textwrap import dedent
from crewai import LLM

from tools.search_tools import SearchTools
from tools.calculator_tools import CalculatorTools




"""
Creating Agents Cheat Sheet:
- Think like a boss. Work backwards from the goal and think which employee 
    you need to hire to get the job done.
- Define the Captain of the crew who orient the other agents towards the goal. 
- Define which experts the captain needs to communicate with and delegate tasks to.
    Build a top down structure of the crew.

Goal:

Captain/Manager/Boss:

Employees/Experts to hire:



Notes:
- Agents should be results driven and have a clear goal in mind
- Role is their job title
- Goals should actionable
- Backstory should be their resume
"""


class CustomAgents:
    """
    A class to define and manage custom AI agents for various tasks.

    This class provides pre-configured LLM models and tools that can be
    assigned to different agents based on their requirements.
    """

    def __init__(self):
        """Initialize the CustomAgents with various LLM models and tools."""
        # Initialize LLM models
        self.OpenAIGPT35 = LLM(model_name="gpt-3.5-turbo", temperature=0.7)
        self.OpenAIGPT4 = LLM(model_name="gpt-4", temperature=0.7)
        self.Ollama = LLM(model="openhermes")

        # Instantiate tools
        self.search_tool = SearchTools()
        self.calculator_tool = CalculatorTools()


    def agent_1_name(self) -> Agent:
        """
        Create and return the first custom agent.

        Returns:
            Agent: Configured agent with specific role, goal, and tools
        """
        return Agent(
            role="Research Specialist",
            backstory=dedent("""
                You are an experienced research specialist with a keen eye for detail.
                You excel at finding accurate information and synthesizing complex data
                into clear, actionable insights. Your analytical skills help teams make
                informed decisions based on thorough research and fact-checking.
            """),
            goal=dedent("""
                Conduct thorough research on given topics, verify information accuracy,
                and provide comprehensive summaries with relevant data and sources.
            """),
            tools=[self.search_tool.search],
            verbose=True,
            llm=self.OpenAIGPT35,
        )

    def agent_2_name(self) -> Agent:
        """
        Create and return the second custom agent.

        Returns:
            Agent: Configured agent with specific role, goal, and tools
        """
        return Agent(
            role="Data Analyst",
            backstory=dedent("""
                You are a skilled data analyst with expertise in mathematical calculations
                and data interpretation. You have a strong background in statistics and
                quantitative analysis, helping teams understand numerical trends and
                patterns to drive business decisions.
            """),
            goal=dedent("""
                Analyze numerical data, perform calculations, identify patterns and trends,
                and present findings in a clear and actionable manner.
            """),
            tools=[self.calculator_tool.calculate],
            verbose=True,
            llm=self.OpenAIGPT35,
        )
