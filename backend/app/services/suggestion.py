from sqlalchemy.orm import Session
from ..models import AISuggestion
from fastapi import HTTPException
import json
import os
import httpx


def list_suggestions_service(user_id: int, db: Session, type: str = None) -> list:
    query = db.query(AISuggestion).filter(AISuggestion.user_id == user_id, AISuggestion.is_dismissed == False)
    if type:
        query = query.filter(AISuggestion.type == type)
    suggestions = query.order_by(AISuggestion.created_at.desc()).all()
    return suggestions


def dismiss_suggestion_service(suggestion_id: int, user_id: int, db: Session) -> dict:
    suggestion = db.query(AISuggestion).filter(
        AISuggestion.id == suggestion_id,
        AISuggestion.user_id == user_id
    ).first()
    if not suggestion:
        raise HTTPException(status_code=404, detail="Suggestion not found")

    suggestion.is_dismissed = True
    db.commit()
    return {"message": "Suggestion dismissed"}


def create_suggestion(user_id: int, type: str, title: str, description: str, db: Session, suggestion_data: dict = None) -> AISuggestion:
    suggestion = AISuggestion(
        user_id=user_id,
        type=type,
        title=title,
        description=description,
        suggestion_data=json.dumps(suggestion_data) if suggestion_data else None
    )
    db.add(suggestion)
    db.commit()
    db.refresh(suggestion)
    return suggestion


async def generate_ai_suggestions(user_id: int, db: Session, context: str = "general"):
    api_key = os.getenv("GEMINI_API_KEY", "")
    prompt = f"""Generate 3 helpful AI suggestions for a user of an AI assistant portal.
Context: {context}
Return as JSON array: [{{"type": "task|workflow|document|content", "title": "...", "description": "..."}}]"""

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={api_key}"
    payload = {"contents": [{"parts": [{"text": prompt}]}]}

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(url, json=payload, timeout=30)
            response.raise_for_status()
            data = response.json()

            if "candidates" in data and data["candidates"]:
                candidate = data["candidates"][0]
                if "content" in candidate and "parts" in candidate["content"]:
                    parts = candidate["content"]["parts"]
                    text = "".join([p.get("text", "") for p in parts if "text" in p])

                    text = text.replace("```json", "").replace("```", "").strip()
                    suggestions = json.loads(text)

                    created = []
                    for s in suggestions:
                        created.append(create_suggestion(user_id, s["type"], s["title"], s["description"], db))
                    return created
        except Exception as e:
            pass

    defaults = [
        create_suggestion(user_id, "task", "Organize your tasks", "Break down large tasks into smaller ones", db),
        create_suggestion(user_id, "workflow", "Automate workflows", "Create a workflow to automate repetitive tasks", db),
        create_suggestion(user_id, "document", "Review documents", "Upload documents for AI-powered Q&A", db),
    ]
    return defaults