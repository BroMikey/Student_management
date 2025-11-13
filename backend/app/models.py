from sqlalchemy import Column, Integer, String
from app.database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(String(20), unique=True, index=True)  # 学号
    name = Column(String(50))
    age = Column(Integer)
    gender = Column(String(10))  # 性别
    phone = Column(String(20))   # 手机号
    class_name = Column(String(50))  # 班级
    major = Column(String(50))   # 专业
