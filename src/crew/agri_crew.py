"""
AgriAdvisor Crew Definition
This module defines the CrewAI crew for agricultural advisory system with async support
"""

import os
import yaml
import asyncio
from pathlib import Path
from typing import Dict, List, Callable, Optional
from crewai import LLM, Agent, Task, Crew, Process
from langchain_google_genai import ChatGoogleGenerativeAI
import google.generativeai as genai

from src.tools.serper_tool import SerperSearchTool
from src.tools.weather_tool import WeatherTool

class AgriAdvisorCrew:
    """AgriAdvisor CrewAI implementation with async processing"""
    
    def __init__(self):
        self.config_path = Path(__file__).parent.parent.parent / "config"
        
        # Initialize the LLM using Google Generative AI
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY environment variable is not set")
            
        # Configure Google Generative AI with the API key
        genai.configure(api_key=api_key)
        # self.client = genai.client()
        # self.llm = ChatGoogleGenerativeAI(
        #     model="gemini/gemini-pro",
        #      google_api_key = os.getenv("GOOGLE_API_KEY")
        # )
        gemini_api_key =os.getenv("GOOGLE_API_KEY")
        self.llm = LLM(
            model="gemini/gemini-2.0-flash-lite",
            api_key=gemini_api_key,
        )

        self.tools = {
            'serper_search_tool': SerperSearchTool(),
            'weather_api_tool': WeatherTool()
        }
        
    def _load_config(self, config_file):
        """Load configuration from YAML file"""
        config_path = self.config_path / config_file
        with open(config_path, 'r', encoding='utf-8') as file:
            return yaml.safe_load(file)
    
    def _create_agents(self):
        """Create all agents from configuration"""
        agents_config = self._load_config('agents.yaml')
        agents = {}
        
        for agent_key, agent_config in agents_config.items():
            # Get tools for this agent
            agent_tools = []
            if 'tools' in agent_config:
                for tool_name in agent_config['tools']:
                    if tool_name in self.tools:
                        agent_tools.append(self.tools[tool_name])
            
            # Create agent
            agents[agent_key] = Agent(
                role=agent_config['role'],
                goal=agent_config['goal'],
                backstory=agent_config['backstory'],
                verbose=agent_config.get('verbose', True),
                allow_delegation=agent_config.get('allow_delegation', False),
                max_iter=agent_config.get('max_iter', 3),
                tools=agent_tools,
                llm=self.llm
            )
        
        return agents
    
    def _create_tasks(self, agents, inputs):
        """Create all tasks from configuration"""
        tasks_config = self._load_config('tasks.yaml')
        tasks = []
        task_objects = {}
        
        # Create tasks in order
        task_order = [
            'agronomic_research_task',
            'weather_analysis_task', 
            'soil_analysis_task',
            'pest_disease_diagnosis_task',
            'remediation_strategy_task',
            'nutrient_management_task',
            'resource_optimization_task',
            'final_report_generation_task'
        ]
        
        for task_key in task_order:
            if task_key in tasks_config:
                task_config = tasks_config[task_key]
                
                # Format strings with user inputs
                description = task_config['description'].format(**inputs)
                expected_output = task_config['expected_output'].format(**inputs)
                
                # Get context tasks if specified
                context = []
                if 'context' in task_config:
                    for context_task in task_config['context']:
                        if context_task in task_objects:
                            context.append(task_objects[context_task])
                
                # Create task
                task = Task(
                    description=description,
                    expected_output=expected_output,
                    agent=agents[task_config['agent']],
                    context=context,
                    output_file=task_config['output_file']
                )
                
                tasks.append(task)
                task_objects[task_key] = task
        
        return tasks, task_objects
    
    def _get_parallel_groups(self) -> List[List[str]]:
        """Define which tasks can run in parallel"""
        return [
            # Group 1: Independent initial research tasks
            ['agronomic_research_task'],
            
            # Group 2: Tasks that depend on agronomic research
            ['weather_analysis_task', 'soil_analysis_task'],
            
            # Group 3: Tasks that depend on basic data
            ['pest_disease_diagnosis_task'],
            
            # Group 4: Tasks that depend on diagnosis and basic data  
            ['remediation_strategy_task', 'nutrient_management_task', 'resource_optimization_task'],
            
            # Group 5: Final report (depends on all previous)
            ['final_report_generation_task']
        ]
    
    async def _execute_task_group_async(self, task_group: List[Task], progress_callback: Optional[Callable] = None):
        """Execute a group of tasks in parallel"""
        
        async def execute_single_task(task, task_index):
            """Execute a single task asynchronously"""
            if progress_callback:
                # Map task to stage number
                task_stage_map = {
                    'agronomic_research_task': 1,
                    'weather_analysis_task': 2,
                    'soil_analysis_task': 3,
                    'pest_disease_diagnosis_task': 4,
                    'remediation_strategy_task': 5,
                    'nutrient_management_task': 6,
                    'resource_optimization_task': 7,
                    'final_report_generation_task': 8
                }
                
                # Find task name from task object
                task_name = None
                for name, obj in self.task_objects.items():
                    if obj == task:
                        task_name = name
                        break
                
                stage = task_stage_map.get(task_name, task_index + 1)
                stage_names = {
                    1: "Agronomic Research",
                    2: "Weather Analysis", 
                    3: "Soil Analysis",
                    4: "Pest & Disease Diagnosis",
                    5: "Remediation Planning",
                    6: "Nutrient Management",
                    7: "Resource Optimization",
                    8: "Final Report Generation"
                }
                progress_callback(stage, f"{stage_names.get(stage, 'Processing')}...")
            
            # Create a mini crew for this task
            mini_crew = Crew(
                agents=[task.agent],
                tasks=[task],
                process=Process.sequential,
                verbose=False,  # Reduce verbosity for parallel execution
                memory=False
            )
            
            # Execute the task
            result = await asyncio.to_thread(mini_crew.kickoff)
            return result
        
        # Execute all tasks in the group concurrently
        if len(task_group) > 1:
            results = await asyncio.gather(*[
                execute_single_task(task, i) for i, task in enumerate(task_group)
            ])
        else:
            # Single task, execute directly
            results = [await execute_single_task(task_group[0], 0)]
        
        return results
    
    async def run_async(self, inputs: Dict, progress_callback: Optional[Callable] = None):
        """Run the AgriAdvisor crew analysis asynchronously"""
        
        # Create agents and tasks
        agents = self._create_agents()
        tasks, task_objects = self._create_tasks(agents, inputs)
        self.task_objects = task_objects  # Store for progress tracking
        
        # Get parallel execution groups
        parallel_groups = self._get_parallel_groups()
        
        # Execute tasks in groups
        all_results = []
        
        for group_names in parallel_groups:
            # Get task objects for this group
            current_group = [task_objects[name] for name in group_names if name in task_objects]
            
            if current_group:
                group_results = await self._execute_task_group_async(
                    current_group, 
                    progress_callback
                )
                all_results.extend(group_results)
        
        return all_results
    
    def run(self, inputs):
        """Synchronous run method for backward compatibility"""
        
        # Create agents and tasks
        agents = self._create_agents()
        tasks, _ = self._create_tasks(agents, inputs)
        
        # Create and configure the crew
        crew = Crew(
            agents=list(agents.values()),
            tasks=tasks,
            process=Process.sequential,
            verbose=True,
            memory=False,  # Disable memory to avoid path errors
            llm=self.llm  # Explicitly set the LLM to use Google Gemini AI
        )
        
        # Execute the crew
        result = crew.kickoff()
        
        return result