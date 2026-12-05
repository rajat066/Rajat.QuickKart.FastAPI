from Models.user_model import User
print("===============User Model==============")

print("Table Name: ", User.__tablename__)
print("Schema: ", User.__table__.schema)

print("===============Table Columns==============")
for clm in User.__table__.columns:
    print(
        f"Column: {clm.name},"
        f"Type: {clm.type},"
        f"Primary Key:{clm.primary_key},"
        f"Nullable:{clm.nullable},"
    )