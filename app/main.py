from scenarios import SCENARIOS
from classifier import ScenarioClassifier
from config import load_config
from llm_client import LLMClient
from prompts import build_system_prompt

def main() -> None:
    """Точка входа"""
    print("Запуск проекта AI Агент")
    settings = load_config()

    llm = LLMClient(settings)
    
    # user_input = input("Введите ваш запрос: ").strip()

    system_prompt = build_system_prompt(settings.system_prompt)
    print(system_prompt)
    return

    messages = [
        {"role": "system", "content": system_prompt},
        # {"role": "user", "content": user_input}
    ]

    while True:
        user_input = input("Введите ваш запрос: ").strip()
        messages.append({"role": "user", "content": user_input})
        answer = llm.generate(messages)
        messages.append({"role": "assistant", "content": answer})
        print(f"Ответ модели: \n{answer}")


    # print(SCENARIOS)

    # classifier = ScenarioClassifier()
    
    # for scenario in SCENARIOS:
    #     print("-" * 50)
    #     print(f"Сценарий: {scenario}")
    #     res = classifier.classify(scenario)
    #     print(f"Категория: {res.category}")
    #     print(f"LLM: {res.needs_llm}")
    #     print(f"RAG: {res.needs_rag}")
    #     print(f"Tool: {res.needs_tool}")
    #     print(f"Memory: {res.needs_memory}")
    #     print("-" * 50)

if __name__ == "__main__":
    main()