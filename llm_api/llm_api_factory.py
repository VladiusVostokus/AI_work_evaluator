from llm_api.gemini import Gemini
from llm_api.mistral import MistralAi
from llm_api.ollama import OllamaAi
from interfaces.llm_model import LLMModel

models = {
    "gemini-3-flash-preview": Gemini,
    "mistral-medium-latest": MistralAi,
    "mistral-large-latest": MistralAi,
    'gpt-oss:20b': OllamaAi,
}

def llm_api(model_name) -> LLMModel:
    if model_name in models:
        model = models[model_name]
        return model(model_name)
    else:
        return None
