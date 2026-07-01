import httpx
import json
import asyncio


class ChatService:
    def __init__(self):
        self.api_key = "YOUR_GEMINI_API_KEY"  # Will be configured via environment variable

    async def generate_chat_response(self, message: str, model: str = "gemini-pro", stream: bool = False) -> str:
        if stream:
            return await self._stream_generate_response(message, model)
        else:
            return await self._generate_response(message, model)

    async def _generate_response(self, message: str, model: str) -> str:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={self.api_key}"

        payload = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": message
                        }
                    ]
                }
            ]
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(url, json=payload)
                response.raise_for_status()
                data = response.json()

                if "candidates" in data and data["candidates"]:
                    candidate = data["candidates"][0]
                    if "content" in candidate and "parts" in candidate["content"]:
                        parts = candidate["content"]["parts"]
                        text_parts = [part.get("text", "") for part in parts if "text" in part]
                        return " ".join(text_parts)
                return "Error: No valid response from AI model"

            except Exception as e:
                return f"Error: {str(e)}"

    async def _stream_generate_response(self, message: str, model: str) -> str:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:streamGenerateContent?key={self.api_key}"

        payload = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": message
                        }
                    ]
                }
            ]
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(url, json=payload)
                response.raise_for_status()

                full_response = ""
                async for line in response.aiter_lines():
                    if line:
                        try:
                            data = json.loads(line)
                            if "candidates" in data and data["candidates"]:
                                candidate = data["candidates"][0]
                                if "content" in candidate and "parts" in candidate["content"]:
                                    parts = candidate["content"]["parts"]
                                    text_parts = [part.get("text", "") for part in parts if "text" in part]
                                    if text_parts:
                                        full_response += text_parts[0]
                        except json.JSONDecodeError:
                            continue

                return full_response if full_response else "Error: No valid response from AI model"

            except Exception as e:
                return f"Error: {str(e)}"