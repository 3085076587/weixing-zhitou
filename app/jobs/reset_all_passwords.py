"""把库里所有账号的密码统一重置成同一个。

用法：

    D:\\fastapi-project\\zhitou\\.venv\\Scripts\\python.exe -m app.jobs.reset_all_passwords 新密码

改完之后，之前发出去的登录令牌全部作废，在线的人掉线要重新登录。
"""
from __future__ import annotations

import sys

from sqlalchemy import select

from app.db.session import SessionLocal
from app.models.user import User
from app.services.auth import hash_password


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        print("用法：python -m app.jobs.reset_all_passwords 新密码")
        return
    password = sys.argv[1].strip()
    new_hash = hash_password(password)
    db = SessionLocal()
    try:
        users = db.scalars(select(User)).all()
        if not users:
            print("库里还没有账号，没东西可改")
            return
        for user in users:
            user.password_hash = new_hash
        db.commit()
        print(f"已把 {len(users)} 个账号的密码统一改好：{', '.join(u.username for u in users)}")
    finally:
        db.close()


if __name__ == "__main__":
    main()
