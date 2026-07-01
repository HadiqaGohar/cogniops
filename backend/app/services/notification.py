from sqlalchemy.orm import Session
from ..models import Notification
from fastapi import HTTPException


def list_notifications_service(user_id: int, db: Session) -> list:
    notifications = db.query(Notification).filter(
        Notification.user_id == user_id
    ).order_by(Notification.created_at.desc()).all()
    return notifications


def list_unread_notifications_service(user_id: int, db: Session) -> list:
    notifications = db.query(Notification).filter(
        Notification.user_id == user_id,
        Notification.is_read == False
    ).order_by(Notification.created_at.desc()).all()
    return notifications


def mark_notification_read_service(notification_id: int, user_id: int, db: Session) -> dict:
    notification = db.query(Notification).filter(
        Notification.id == notification_id,
        Notification.user_id == user_id
    ).first()
    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")

    notification.is_read = True
    db.commit()
    return {"message": "Notification marked as read"}


def create_notification(user_id: int, title: str, message: str, type: str, db: Session, related_type: str = None, related_id: int = None) -> Notification:
    notification = Notification(
        user_id=user_id,
        title=title,
        message=message,
        type=type,
        related_type=related_type,
        related_id=related_id
    )
    db.add(notification)
    db.commit()
    db.refresh(notification)
    return notification


def get_unread_count(user_id: int, db: Session) -> int:
    count = db.query(Notification).filter(
        Notification.user_id == user_id,
        Notification.is_read == False
    ).count()
    return count