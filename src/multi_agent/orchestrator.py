"""
Multi-Agent System Orchestrator

Manages multiple agents for complex RFQ workflows.
Handles orchestration, logging, and cost control.
"""

import logging
from typing import Dict, List, Any
import time

class AgentOrchestrator:
    def __init__(self):
        self.agents = {}
        self.logger = logging.getLogger("AgentOrchestrator")
        self.cost_tracker = {"total_cost": 0, "calls": 0}
        self.traces = []

    def register_agent(self, name: str, agent):
        """Register an agent in the system."""
        self.agents[name] = agent

    def execute_workflow(self, workflow: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Execute a workflow of agent tasks."""
        results = {}
        start_time = time.time()

        for step in workflow:
            agent_name = step["agent"]
            task = step["task"]
            params = step.get("params", {})

            if agent_name not in self.agents:
                raise ValueError(f"Agent {agent_name} not registered")

            self.logger.info(f"Executing {agent_name} for task: {task}")
            trace_start = time.time()

            try:
                result = self.agents[agent_name].execute(task, **params)
                results[task] = result

                # Track cost and latency
                trace = {
                    "agent": agent_name,
                    "task": task,
                    "latency": time.time() - trace_start,
                    "cost": getattr(self.agents[agent_name], 'cost', 0),
                    "success": True
                }
                self.traces.append(trace)
                self.cost_tracker["total_cost"] += trace["cost"]
                self.cost_tracker["calls"] += 1

            except Exception as e:
                self.logger.error(f"Error in {agent_name}: {e}")
                trace = {
                    "agent": agent_name,
                    "task": task,
                    "latency": time.time() - trace_start,
                    "error": str(e),
                    "success": False
                }
                self.traces.append(trace)
                results[task] = {"error": str(e)}

        total_latency = time.time() - start_time
        return {
            "results": results,
            "total_latency": total_latency,
            "cost_summary": self.cost_tracker,
            "traces": self.traces
        }

    def get_agent_status(self) -> Dict[str, Any]:
        """Get status of all agents."""
        return {name: agent.get_status() for name, agent in self.agents.items()}

    def debug_workflow(self, workflow_results: Dict) -> str:
        """Debug workflow execution."""
        debug_info = "Workflow Debug:\n"
        for trace in workflow_results.get("traces", []):
            debug_info += f"- {trace['agent']}: {trace['task']} - {'Success' if trace['success'] else 'Failed'}\n"
        return debug_info