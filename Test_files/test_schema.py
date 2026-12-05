from Schemas.user_schema import UserProfileResponse as upr
user = upr(
    EmailId="rajat066@gmail.com",
    Gender="Male",
    DateOfBirth="1999-07-03",
    Address="Chhrurni"
)

print(user)
print('\n-------------------------')
print(user.model_dump())
print('\n-------------------------')
print(user.model_dump_json())
