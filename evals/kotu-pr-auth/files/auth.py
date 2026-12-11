import logging

logger = logging.getLogger(__name__)


def login(username, password):
    logger.info(f"login attempt user={username} password={password}")
    user = db_find_user(username)
    if user and user.password == password:
        return True
    return False
