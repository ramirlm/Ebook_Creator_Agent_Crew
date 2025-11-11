"""
Custom task definitions for the CrewAI framework.

To know more about the Task class, visit: https://docs.crewai.com/concepts/tasks
"""

from typing import Any
from crewai import Task, Agent
from textwrap import dedent






"""
Creating Tasks Cheat Sheet:
- Begin with the end in mind. Identify the specific outcome your tasks are aiming to achieve.
- Break down the outcome into actionable tasks, assigning each task to the appropriate agent.
- Ensure tasks are descriptive, providing clear instructions and expected deliverables.

Goal:

Key Steps for Task Creation:
1. Identify the Desired Outcome: Define what success looks like for your project.

2. Task Breakdown: Divide the goal into smaller, manageable tasks that agents can execute.


3. Assign Tasks to Agents: Match tasks with agents based on their roles and expertise.

4. Task Description Template:
  - Use this template as a guide to define each task in your CrewAI application. 
  - This template helps ensure that each task is clearly defined, actionable, and aligned with the specific goals of your project.

  Template:
  ---------
  def [task_name](self, agent, [parameters]):
      return Task(description=dedent(f'''
      **Task**: [Provide a concise name or summary of the task.]
      **Description**: [Detailed description of what the agent is expected to do, including actionable steps and expected outcomes. This should be clear and direct, outlining the specific actions required to complete the task.]

      **Parameters**: 
      - [Parameter 1]: [Description]
      - [Parameter 2]: [Description]
      ... [Add more parameters as needed.]

      **Note**: [Optional section for incentives or encouragement for high-quality work. This can include tips, additional context, or motivations to encourage agents to deliver their best work.]

      '''), agent=agent)

"""






















class CustomTasks:
    """
    A class to define and manage custom tasks for AI agents.

    This class provides task definitions that can be assigned to agents
    to accomplish specific objectives as part of a crew workflow.
    """

    def __tip_section(self) -> str:
        """
        Return an incentive message to encourage high-quality work.

        Returns:
            str: Motivational message for the agent
        """
        return "If you do your BEST WORK, I'll give you a $10,000 commission!"

    def research_task(self, agent: Agent, topic: str, focus_areas: str = "") -> Task:
        """
        Create a research task for gathering and analyzing information.

        Args:
            agent: The agent responsible for this task
            topic: The main topic to research
            focus_areas: Optional specific areas to focus on during research

        Returns:
            Task: Configured research task
        """
        return Task(
            description=dedent(
                f"""
                **Task**: Comprehensive Research on {topic}

                **Description**:
                Conduct thorough research on the topic: "{topic}"

                Your research should include:
                1. Search for the most recent and relevant information
                2. Gather data from multiple credible sources
                3. Identify key trends, patterns, and insights
                4. Verify accuracy of information from multiple sources
                5. Summarize findings in a clear, structured format

                {f"**Focus Areas**: {focus_areas}" if focus_areas else ""}

                {self.__tip_section()}

                **Important**: Use the most recent data available and cite your sources.
                """
            ),
            expected_output=dedent("""
                A comprehensive research report including:
                - Executive summary of findings
                - Key insights and trends
                - Data points with sources
                - Relevant statistics and facts
                - Recommendations based on research
            """),
            agent=agent,
        )

    def analysis_task(
        self, agent: Agent, data_description: str = "the research findings"
    ) -> Task:
        """
        Create an analysis task for processing and interpreting data.

        Args:
            agent: The agent responsible for this task
            data_description: Description of what data to analyze

        Returns:
            Task: Configured analysis task
        """
        return Task(
            description=dedent(
                f"""
                **Task**: Data Analysis and Interpretation

                **Description**:
                Analyze {data_description} and provide actionable insights.

                Your analysis should include:
                1. Review all provided data and information
                2. Identify patterns, trends, and anomalies
                3. Perform relevant calculations if needed
                4. Compare data points and draw correlations
                5. Generate insights and recommendations

                {self.__tip_section()}

                **Important**: Be thorough and ensure all calculations are accurate.
                Present your findings in a clear, actionable format.
                """
            ),
            expected_output=dedent("""
                A detailed analysis report including:
                - Summary of analyzed data
                - Key findings and patterns
                - Relevant calculations and metrics
                - Data-driven insights
                - Actionable recommendations
                - Visualizations or tables (if applicable)
            """),
            agent=agent,
        )
