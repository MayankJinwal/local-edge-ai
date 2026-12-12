from duckduckgo_search import DDGS

class WebSearchTool:
    def search(self, query: str, max_results: int = 3) -> str:

        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=max_results))
            if not results:
                return "No search results found."
            
            formatted = []
            for r in results:
                title = r.get("title", "")
                body = r.get("body", "")
                href = r.get("href", "")
                formatted.append(f"- {title}: {body} ({href})")

            return "\n".join(formatted)
       
        except Exception as e:
            return f"[Search Error]: {e}" 

                