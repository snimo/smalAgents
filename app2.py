import os
from smolagents import CodeAgent, LiteLLMModel

# Configuración del modelo (Groq)
model = LiteLLMModel(
    model_id="llama-3.1-8b-instant",  # Modelo de Groq
    api_base="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.0,
    max_tokens=500
)

# Inicializar el agente con WASM como executor
agent = CodeAgent(
    name="Mi_Agente_WASM",
    tools=[],
    model=model,
    instructions="",
    additional_authorized_imports=["requests", "smolagents.WikipediaSearchTool"],
    final_answer_checks=[],
    max_steps=2,
    verbosity_level=0,
    managed_agents=[],
    executor_type="wasm"  # 👈 Aquí está la diferencia clave
)

# Ejecutar el agente directamente
respuesta = agent.run("Cual es la capital de Francia?")
print(respuesta)

