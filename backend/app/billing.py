from sqlalchemy.orm import Session
from .models import APIKey, UsageLog
from datetime import datetime, timedelta
import os

FREE_TIER_LIMIT = int(os.getenv("FREE_TIER_LIMIT", "100"))


def log_usage(
    db: Session,
    api_key_id: int,
    original_tokens: int,
    compressed_tokens: int,
    cache_hit: bool,
    response_time_ms: float,
    model_used: str
):
    usage_log = UsageLog(
        api_key_id=api_key_id,
        original_tokens=original_tokens,
        compressed_tokens=compressed_tokens,
        cache_hit=cache_hit,
        response_time_ms=response_time_ms,
        model_used=model_used
    )
    db.add(usage_log)
    db.commit()


def check_rate_limit(db: Session, api_key_id: int) -> tuple:
    # Calculate monthly usage
    now = datetime.now()
    first_day_of_month = datetime(now.year, now.month, 1)

    monthly_usage = db.query(UsageLog).join(APIKey).filter(
        APIKey.id == api_key_id,
        UsageLog.created_at >= first_day_of_month
    ).count()

    return monthly_usage < FREE_TIER_LIMIT, FREE_TIER_LIMIT - monthly_usage


def get_usage_stats(db: Session, api_key_id: int, days: int = 30):
    since_date = datetime.now() - timedelta(days=days)

    usage_logs = db.query(UsageLog).filter(
        APIKey.id == api_key_id,
        UsageLog.created_at >= since_date
    ).all()

    total_requests = len(usage_logs)
    cache_hits = sum(1 for log in usage_logs if log.cache_hit)
    total_tokens_saved = sum(log.original_tokens - log.compressed_tokens for log in usage_logs)

    return {
        "total_requests": total_requests,
        "cache_hits": cache_hits,
        "tokens_saved": total_tokens_saved,
        "avg_response_time_ms": sum(log.response_time_ms for log in usage_logs) / total_requests if total_requests > 0 else 0
    }


def get_monthly_stats(db: Session, api_key_id: int, months: int = 12):
    from sqlalchemy import func

    monthly_data = db.query(
        func.extract('year', UsageLog.created_at).label('year'),
        func.extract('month', UsageLog.created_at).label('month'),
        func.count(UsageLog.id).label('request_count'),
        func.sum(UsageLog.original_tokens - UsageLog.compressed_tokens).label('tokens_saved'),
        func.sum(UsageLog.cache_hit).label('cache_hits')
    ).join(APIKey).filter(
        APIKey.id == api_key_id,
        UsageLog.created_at >= datetime.now() - timedelta(days=months*30)
    ).group_by('year', 'month').all()

    return monthly_data