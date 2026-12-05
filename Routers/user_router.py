from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from Database import get_db
from services.user_service import UserService
from Schemas.user_schema import UserProfileResponse

#Create Router
router = APIRouter(
    prefix = "/api/user",
    tags=["Users"]
)

#Get User Profile By Email
@router.get(
    "/profile",
    response_model = UserProfileResponse
)

def get_user_profile(
    email_id: str, db: Session = Depends(get_db)
):
    #Initialize Service
    user_service = UserService(db)

    #Fetch user profile
    user = user_service.getUserProfilebyEmail(email_id)

    #Check if user exists
    if user is None:
        raise HTTPException(status_code =404, detail="User profile not found")

    #Return response
    return UserProfileResponse(
        EmailId = user.EmailId,
        Gender = user.Gender,
        DateOfBirth = user.DateOfBirth,
        Address = user.Address
    )