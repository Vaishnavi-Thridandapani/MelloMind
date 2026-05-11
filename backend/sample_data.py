from database import engine, Base, SessionLocal
import models
import datetime

def populate_sample_data():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    # Create dummy user
    user = db.query(models.User).filter_by(username="parent_demo").first()
    if not user:
        user = models.User(username="parent_demo")
        db.add(user)
        db.commit()
        db.refresh(user)

    # Create settings
    settings = db.query(models.Settings).filter_by(user_id=user.id).first()
    if not settings:
        settings = models.Settings(user_id=user.id, sound_on=True, theme="underwater", motion_level="high")
        db.add(settings)
        db.commit()

    # Create dummy session
    session = models.Session(
        user_id=user.id, 
        start_time=datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(minutes=30),
        end_time=datetime.datetime.now(datetime.timezone.utc),
        duration=1800.0
    )
    db.add(session)
    db.commit()
    db.refresh(session)

    # Create interactions
    for i in range(100):
        interaction = models.Interaction(
            session_id=session.id,
            type="key",
            value="a",
            x=100.0 + i,
            y=200.0 + i
        )
        db.add(interaction)
    
    db.commit()
    print("Sample data populated successfully.")

if __name__ == "__main__":
    populate_sample_data()
