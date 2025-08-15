from smolagents import CodeAgent
from smolagents import LiteLLMModel , DuckDuckGoSearchTool
import os
from smolagents import WikipediaSearchTool , GradioUI



### Trace agent
### Se debe subir primer el servidor
### python -m phoenix.server.main serve
from phoenix.otel import register
from openinference.instrumentation.smolagents import SmolagentsInstrumentor
register()
SmolagentsInstrumentor().instrument()
# http://0.0.0.0:6006/projects/
###

# Model Creation
model = LiteLLMModel(
    model_id="llama-3.1-8b-instant",  # el modelo de Groq
    api_base="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),  # usa la API Key de Groq
    temperature=0.0,
    max_tokens=500
)

# Se crear estos dos atibutos de la clase por compatibiidad
model.last_input_token_count = 0
model.last_output_token_count = 0

system_prompt = """
    """
# Agent
with  CodeAgent(
    name = "Mi_Agente",
    tools = [WikipediaSearchTool()],
    model = model,
    instructions=system_prompt,
    additional_authorized_imports=["requests" , "bs4" , "smolagents.WikipediaSearchTool"],
    final_answer_checks=[],
    max_steps=2, # Cantidad de veces que itera, si no cumple el final answer check sigue iterando
    verbosity_level= 0, # Segun el nivel muestra mas o menos logs internos,
    managed_agents= []
) as codeAgent:
    GradioUI(codeAgent).launch()

