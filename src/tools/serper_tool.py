"""
Serper API Tool for web search functionality
"""

import os
import requests
from typing import Any, Dict, List
from crewai.tools import BaseTool
from pydantic import BaseModel, Field

class SerperSearchInput(BaseModel):
    """Input schema for Serper search"""
    query: str = Field(..., description="Search query for agricultural information")

class SerperSearchTool(BaseTool):
    """Tool for searching agricultural information using Serper API"""
    
    name: str = "serper_search_tool"
    description: str = """
    Search for agricultural information, research papers, best practices,
    and expert advice using Serper API. Useful for finding current information
    about crops, farming techniques, pest management, and regional agricultural practices.
    """
    args_schema: type[BaseModel] = SerperSearchInput
    
    def _run(self, query) -> str:
        """Execute search using Serper API"""
        
        # Handle dictionary input (which happens when called from CrewAI)
        if isinstance(query, dict) and "description" in query:
            query = query["description"]
        
        # Ensure query is a string
        if not isinstance(query, str):
            return f"Error: Query must be a string, got {type(query).__name__}"
        
        api_key = os.getenv("SERPER_API_KEY")
        if not api_key:
            return "Error: SERPER_API_KEY not found in environment variables"
        
        url = "https://google.serper.dev/search"
        
        payload = {
            "q": query,
            "num": 8,  # Number of results to return
            "type": "search"
        }
        
        headers = {
            "X-API-KEY": api_key,
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.post(url, json=payload, headers=headers, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            # Format the results
            results = []
            
            # Add organic results
            if 'organic' in data:
                for item in data['organic'][:6]:  # Limit to top 6 results
                    result = f"Title: {item.get('title', '')}\n"
                    result += f"URL: {item.get('link', '')}\n"
                    result += f"Description: {item.get('snippet', '')}\n"
                    results.append(result)
            
            # Add knowledge panel if available
            if 'knowledgeGraph' in data:
                kg = data['knowledgeGraph']
                result = f"Knowledge Panel:\n"
                result += f"Title: {kg.get('title', '')}\n"
                result += f"Description: {kg.get('description', '')}\n"
                if 'attributes' in kg:
                    for key, value in kg['attributes'].items():
                        result += f"{key}: {value}\n"
                results.append(result)
            
            if not results:
                return f"No results found for query: {query}"
            
            return "\n" + "="*50 + "\n".join(results)
            
        except requests.exceptions.RequestException as e:
            return f"Error making request to Serper API: {str(e)}"
        except Exception as e:
            return f"Error processing Serper API response: {str(e)}"
    
    async def _arun(self, query) -> str:
        """Async version of the search"""
        # For better async performance, we can use aiohttp in the future
        # For now, we'll use asyncio.to_thread to make the sync call async
        import asyncio
        return await asyncio.to_thread(self._run, query)