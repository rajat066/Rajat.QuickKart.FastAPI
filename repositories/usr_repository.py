from Models.user_model import User

class UserRepository:
    def __init__(self,db):
        self.db = db

    #Retrives all user profiles
    def getAllUserProfiles(self, limit=5):
        users = self.db.query(
            User.EmailId,
            User.RoleId,
            User.Gender,
            User.DateOfBirth,
            User.Address
        ).limit(limit).all()

        return users
    def getUserProfileByEmailId(self, emailId):

        user = self.db.query(
            User.EmailId,
            User.RoleId,
            User.Gender,
            User.DateOfBirth,
            User.Address
        ).filter(User.EmailId == emailId).first()

        return user