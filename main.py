from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)

engine = create_engine('sqlite:///users.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()

def add_user(name, email):
    if not name or not email or "@" not in email:
        print("Invalid input!")
        return False
    user = User(name=name, email=email)
    session.add(user)
    session.commit()
    print(f"Added: {name}")
    return True

def get_all_users():
    users = session.query(User).all()
    for u in users:
        print(u.id, u.name, u.email)
    return users

if __name__ == "__main__":
    add_user("Tamanna", "tamanna@test.com")
    add_user("", "wrong")
    get_all_users()