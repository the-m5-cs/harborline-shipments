from datetime import datetime, timezone

def utc_now() -> datetime:
  """Current time in UTC formatting. """"
  return datetime.now(timezone.utc)
