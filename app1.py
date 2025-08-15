import docker
import os
from typing import Optional

class DockerSandbox:
    def __init__(self):
        self.client = docker.from_env()
        self.container = None

    def create_container(self):
        try:
            image, build_logs = self.client.images.build(
                path=".",
                tag="agent-sandbox",
                rm=True,
                forcerm=True,
                buildargs={},
                # decode=True
            )
        except docker.errors.BuildError as e:
            print("Build error logs:")
            for log in e.build_log:
                if 'stream' in log:
                    print(log['stream'].strip())
            raise

        # Create container with security constraints and proper logging
        self.container = self.client.containers.run(
            "agent-sandbox",
            command="tail -f /dev/null",  # Keep container running
            detach=True,
            tty=True,
            mem_limit="512m",
            cpu_quota=50000,
            pids_limit=100,
            security_opt=["no-new-privileges"],
            cap_drop=["ALL"],
            environment={
                "GROQ_API_KEY": os.getenv("GROQ_API_KEY")
            },
        )

    def run_code(self, code: str) -> Optional[str]:
        if not self.container:
            self.create_container()

        # Execute code in container
        exec_result = self.container.exec_run(
            cmd=["python", "-c", code],
            user="nobody"
        )

        # Collect all output
        return exec_result.output.decode() if exec_result.output else None


    def cleanup(self):
        if self.container:
            try:
                self.container.stop()
            except docker.errors.NotFound:
                # Container already removed, this is expected
                pass
            except Exception as e:
                print(f"Error during cleanup: {e}")
            finally:
                self.container = None  # Clear the reference

# Example usage:
sandbox = DockerSandbox()

try:
    # Define your agent code
    agent_code = """
import os
from smolagents import CodeAgent, InferenceClientModel
from smolagents import LiteLLMModel , DuckDuckGoSearchTool
import os
from smolagents import WikipediaSearchTool , GradioUI

system_prompt = ''

model = LiteLLMModel(
    model_id="llama-3.1-8b-instant",  # el modelo de Groq
    api_base="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),  # usa la API Key de Groq
    temperature=0.0,
    max_tokens=500
)

# Initialize the agent
agent = CodeAgent(
    name = "Mi_Agente",
    tools = [],
    model = model,
    instructions=system_prompt,
    additional_authorized_imports=["requests" , "smolagents.WikipediaSearchTool"],
    final_answer_checks=[],
    max_steps=2, # Cantidad de veces que itera, si no cumple el final answer check sigue iterando
    verbosity_level= 0, # Segun el nivel muestra mas o menos logs internos,
    managed_agents= []
) 

# Run the agent
response = agent.run("Cual es la Capital de Francia?")
print(response)
"""

    # Run the code in the sandbox
    output = sandbox.run_code(agent_code)
    print(output)

finally:
    sandbox.cleanup()