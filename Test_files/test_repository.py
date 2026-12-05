from Database import SessionLocal
from repositories.usr_repository import UserRepository

db = SessionLocal()

try:
    #Create repository object
    user_repo = UserRepository(db)

    print("=================All User Profiles===============")

    users = user_repo.getAllUserProfiles()

    for ind_user in users:
        print("\nEmailId: ", ind_user.EmailId)
        print("Role Id: ", ind_user.RoleId)

finally:
    db.close()