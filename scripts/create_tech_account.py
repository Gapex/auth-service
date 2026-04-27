
from app.repository.db import SessionLocal, Repository
from app.service.auth import AuthService

def run():
    db = SessionLocal()
    repo = Repository(db)
    auth = AuthService(repo)

    user = repo.create_user("tech_user", "tech@test.com", "tech")
    repo.assign_roles(user, ["admin"])

    token = auth.create_token(user)
    print(token)

if __name__ == "__main__":
    run()
