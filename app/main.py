from scenarios import SCENARIOS
from classifier import ScenarioClassifier

def main() -> None:
    """Точка входа"""
    print("Запуск проекта AI Агент")
    print(SCENARIOS)

    classifier = ScenarioClassifier()
    
    for scenario in SCENARIOS:
        print("-" * 50)
        print(f"Сценарий: {scenario}")
        res = classifier.classify(scenario)
        print(f"Категория: {res.category}")
        print(f"LLM: {res.needs_llm}")
        print(f"RAG: {res.needs_rag}")
        print(f"Tool: {res.needs_tool}")
        print(f"Memory: {res.needs_memory}")
        print("-" * 50)

if __name__ == "__main__":
    main()