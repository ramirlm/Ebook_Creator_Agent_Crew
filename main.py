"""
Main entry point for the Ebook Creator Agent Crew application.

This module orchestrates AI agents to work together on research and analysis tasks
using the CrewAI framework.
"""

import os
import sys
from typing import Any, Optional
from textwrap import dedent
from dotenv import load_dotenv

from crewai import Crew, Process

from agents import CustomAgents
from tasks import CustomTasks

# Load environment variables
load_dotenv()


class CustomCrew:
    """
    Main crew orchestrator for coordinating AI agents.

    This class manages the initialization and execution of a crew of AI agents
    that work together to accomplish complex tasks.
    """

    def __init__(self, research_topic: str, analysis_focus: str = ""):
        """
        Initialize the CustomCrew with task parameters.

        Args:
            research_topic: The main topic to research
            analysis_focus: Optional specific focus areas for analysis
        """
        self.research_topic = research_topic
        self.analysis_focus = analysis_focus

    def _validate_environment(self) -> None:
        """
        Validate that required environment variables are set.

        Raises:
            EnvironmentError: If required API keys are missing
        """
        missing_keys = []

        if not os.getenv("OPENAI_API_KEY"):
            missing_keys.append("OPENAI_API_KEY")
        if not os.getenv("SERPER_API_KEY"):
            missing_keys.append("SERPER_API_KEY")

        if missing_keys:
            error_msg = (
                f"Missing required environment variables: {', '.join(missing_keys)}\n\n"
                "Please set these variables in a .env file or your environment.\n"
                "See .env.example for reference."
            )
            raise EnvironmentError(error_msg)

    def run(self) -> str:
        """
        Execute the crew workflow.

        Returns:
            str: The final output from the crew execution

        Raises:
            EnvironmentError: If required environment variables are missing
            Exception: If crew execution fails
        """
        try:
            # Validate environment
            self._validate_environment()

            # Initialize agents and tasks
            agents = CustomAgents()
            tasks = CustomTasks()

            # Create agent instances
            research_agent = agents.agent_1_name()
            analysis_agent = agents.agent_2_name()

            # Create task instances
            research_task = tasks.research_task(
                research_agent, self.research_topic, self.analysis_focus
            )

            analysis_task = tasks.analysis_task(
                analysis_agent, f"data from the research on {self.research_topic}"
            )

            # Create and configure the crew
            crew = Crew(
                agents=[research_agent, analysis_agent],
                tasks=[research_task, analysis_task],
                verbose=True,
                process=Process.sequential,  # Execute tasks in order
            )

            # Execute the crew workflow
            print("\n🚀 Starting crew execution...\n")
            result = crew.kickoff()

            return result

        except EnvironmentError as e:
            print(f"\n❌ Environment Error: {e}\n")
            sys.exit(1)
        except KeyboardInterrupt:
            print("\n\n⚠️  Execution interrupted by user.\n")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌ Error during crew execution: {type(e).__name__}: {e}\n")
            raise


def main() -> None:
    """Main function to run the crew."""
    print("=" * 60)
    print("## Welcome to the Ebook Creator Agent Crew")
    print("=" * 60)
    print()
    print("This application uses AI agents to research topics and")
    print("analyze data collaboratively.")
    print()
    print("-" * 60)
    print()

    try:
        # Get user input
        research_topic = input("Enter the research topic: ").strip()

        if not research_topic:
            print("❌ Error: Research topic cannot be empty.")
            sys.exit(1)

        analysis_focus = input(
            "Enter specific focus areas (optional, press Enter to skip): "
        ).strip()

        print()
        print("=" * 60)

        # Create and run the crew
        custom_crew = CustomCrew(research_topic, analysis_focus)
        result = custom_crew.run()

        # Display results
        print()
        print("=" * 60)
        print("## Crew Execution Results")
        print("=" * 60)
        print()
        print(result)
        print()
        print("=" * 60)

    except KeyboardInterrupt:
        print("\n\n⚠️  Program interrupted by user.\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Fatal error: {type(e).__name__}: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
