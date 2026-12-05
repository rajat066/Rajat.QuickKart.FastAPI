from repositories.usr_repository import UserRepository

class UserService:
    def __init__(self, db):

        #Initialize Repository
        self.user_repo = UserRepository(db)

    #Get all User profiles
    def getAllUserProfile(self):
        users = self.user_repo.getAllUserProfiles()
        return users

    #Get profile by email
    def getUserProfilebyEmail(self, emailId):

        if not emailId or not emailId.strip():
            raise ValueError("Email Id can not be empty")

        emailId = emailId.strip()
        user = self.user_repo.getUserProfileByEmailId(emailId)
        return user