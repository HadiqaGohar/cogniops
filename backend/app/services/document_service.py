import os
import json
import httpx
from typing import List


class DocumentService:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY", "")

    def split_document(self, content: str, chunk_size: int = 1000) -> List[str]:
        words = content.split()
        chunks = []
        current_chunk = []
        current_length = 0

        for word in words:
            if current_length + len(word) + 1 > chunk_size:
                chunks.append(" ".join(current_chunk))
                current_chunk = [word]
                current_length = len(word)
            else:
                current_chunk.append(word)
                current_length += len(word) + 1

        if current_chunk:
            chunks.append(" ".join(current_chunk))

        return chunks

    def answer_question(self, context: str, question: str) -> str:
        prompt = f"""Based on the following document context, answer the question.

Document Context:
{context[:3000]}

Question: {question}

Answer:"""

        import asyncio
        try:
            loop = asyncio.get_event_loop()
            if loop.is_running():
                import concurrent.futures
                with concurrent.futures.ThreadPoolExecutor() as pool:
                    future = pool.submit(asyncio.run, self._call_gemini(prompt))
                    return future.result(timeout=30)
            else:
                return asyncio.run(self._call_gemini(prompt))
        except Exception as e:
            return f"Error generating answer: {str(e)}"

    async def _call_gemini(self, prompt: str) -> str:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={self.api_key}"
        payload = {"contents": [{"parts": [{"text": prompt}]}]}

        async with httpx.AsyncClient() as client:
            response = await client.post(url, json=payload, timeout=30)
            response.raise_for_status()
            data = response.json()

            if "candidates" in data and data["candidates"]:
                candidate = data["candidates"][0]
                if "content" in candidate and "parts" in candidate["content"]:
                    parts = candidate["content"]["parts"]
                    text_parts = [p.get("text", "") for p in parts if "text" in p]
                    return " ".join(text_parts)
            return "No answer found."