import os

# used for sentry logging. If True, no sentry logging.
os.environ["IS_DEV"] = "True"

# used for sentry logging
os.environ["SENTRY_DSN"] = "YOUR_SENTRY_DSN"
