from Database import SessionLocal
from Models.user_model import User

#Creaste dastabase session
db = SessionLocal()

try:
    print("=================Fetching Users=================")

    #Fetch first user from SQL Server
    users = db.query(
        User.EmailId,
        User.RoleId,
        User.Gender,
        User.DateOfBirth,
        User.Address
    ).limit(5).all()

    for ind_user in users:
        print("\nEmail Id: ",ind_user.EmailId)
        print("Role Id: ", ind_user.RoleId)
        print("Gender: ", ind_user.Gender)

finally:
    db.close()