"""Search tools for performing internet searches using the Serper API."""

import json
import os
from typing import Union, Dict, Any
from dotenv import load_dotenv
import requests
from langchain.tools import tool

# Load environment variables at module import
load_dotenv()


class SearchTools:
    """Tools for performing internet searches."""

    @staticmethod
    @tool("Search the internet")
    def search(query: Union[str, Dict[str, Any]], max_results: int = 5) -> str:
        """
        Search the internet about a given topic and return relevant results.

        This tool uses the Serper API to perform Google searches and returns
        formatted results including titles, links, and snippets.

        Args:
            query: Search query as a string or dictionary with 'description' key
            max_results: Maximum number of results to return (default: 5)

        Returns:
            str: Formatted search results or error message

        Requires:
            SERPER_API_KEY environment variable must be set
        """
        # Extract the query string from the input object
        query_str = query.get("description") if isinstance(query, dict) else str(query)

        # Fetch API key from environment variable
        api_key = os.getenv("SERPER_API_KEY")
        if not api_key:
            return (
                "Error: API key is missing. Please set the SERPER_API_KEY "
                "environment variable. Get your key at https://serper.dev/"
            )

        # Prepare API request
        url = "https://google.serper.dev/search"
        headers = {
            'X-API-KEY': api_key,
            'Content-Type': 'application/json'
        }
        payload = json.dumps({"q": query_str})

        try:
            # Make API request
            response = requests.post(url, headers=headers, data=payload, timeout=10)

            # Handle specific error cases
            if response.status_code == 403:
                return (
                    "Error: Unauthorized. Check if the API key is correct and "
                    "has access to Serper.dev search."
                )

            if response.status_code != 200:
                return (
                    f"Error: API request failed with status {response.status_code}. "
                    f"Response: {response.text}"
                )

            # Parse response
            try:
                response_data = response.json()
            except json.JSONDecodeError:
                return "Error: Invalid JSON response from API."

            # Check for organic results
            if "organic" not in response_data:
                return "No search results found. Ensure your query is relevant."

            # Format results
            results = response_data["organic"]
            formatted_results = []

            for result in results[:max_results]:
                try:
                    formatted_results.append(
                        f"Title: {result['title']}\n"
                        f"Link: {result['link']}\n"
                        f"Snippet: {result.get('snippet', 'No snippet available')}\n"
                        f"-----------------"
                    )
                except KeyError as e:
                    # Skip any incomplete result
                    continue

            return (
                "\n".join(formatted_results)
                if formatted_results
                else "No relevant results found."
            )

        except requests.Timeout:
            return "Error: Request timed out. Please try again."
        except requests.RequestException as e:
            return f"Error: Network request failed - {type(e).__name__}: {str(e)}"
        except Exception as e:
            return f"Error: Unexpected error occurred - {type(e).__name__}: {str(e)}"
