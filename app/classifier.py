from dataclasses import dataclass

@dataclass
class ClassificationResult:
    task: str
    needs_llm: bool
    needs_rag: bool
    needs_tool: bool
    needs_memory: bool
    category: str

class ScenarioClassifier:
    def __init__(self):
        self.rag_keywords = ["база знаний", "dwh", "регламенгт", "инструкция", "справочник"]
        self.tool_keywords = ["отправь письмо", "запланируй встречу", "календарь"]
        self.memory_keywords = ["предпочитаю", "люблю", "нравится", "в следующий раз", "запомни"]

    def _contains_keywords(self, text: str, keywords: list[str]) -> bool:
        return any(keyword in text for keyword in keywords)
    
    def _determine_category(self, needs_rag: bool, needs_tool: bool, needs_memory: bool) -> str:
        if not needs_rag and not needs_tool and not needs_memory:
            return "llm"
        
        if needs_rag and not needs_tool and not needs_memory:
            return "rag"
        
        if needs_tool and not needs_rag and not needs_memory:
            return "tool"
        
        if needs_memory and not needs_rag and not needs_tool:
            return "memory"
        
        return "orchestration"
    
    def classify(self, task: str) -> ClassificationResult:
        normalize_task = task.lower()

        needs_rag = self._contains_keywords(normalize_task, self.rag_keywords)
        needs_tool = self._contains_keywords(normalize_task, self.tool_keywords)
        needs_memory = self._contains_keywords(normalize_task, self.memory_keywords)

        category = self._determine_category(needs_rag, needs_tool, needs_memory)

        return ClassificationResult(
            task=task,
            needs_llm=True,
            needs_rag=needs_rag,
            needs_tool=needs_tool,
            needs_memory=needs_memory,
            category=category
        )