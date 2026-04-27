
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.models import Base
from app.models.models import User
from app.models.models import Role
from app.models.models import Token

DATABASE_URL = "sqlite:///./app.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)

Base.metadata.create_all(bind=engine)

class Repository:
    def __init__(self, db):
        self.db = db

    def get_user(self, username):
        return self.db.query(User).filter_by(username=username).first()

    def create_user(self, username, email, type_):
        u = User(username=username, email=email, type=type_)
        self.db.add(u); self.db.commit()
        return u

    def get_or_create_role(self, name):
        r = self.db.query(Role).filter_by(name=name).first()
        if not r:
            r = Role(name=name)
            self.db.add(r); self.db.commit()
        return r

    def assign_roles(self, user, roles):
        for r in roles:
            user.roles.append(self.get_or_create_role(r))
        self.db.commit()

    def save_token(self, token):
        self.db.add(token); self.db.commit()

    def get_token(self, token_str):
        return self.db.query(Token).filter_by(token=token_str).first()

def get_repo():
    db = SessionLocal()
    try:
        yield Repository(db)
    finally:
        db.close()
