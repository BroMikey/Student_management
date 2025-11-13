"""
学生信息模型
"""
from pydantic import BaseModel

class StudentBase(BaseModel):
    """
    学生基础信息模型, 定义学生的基本信息:
    student_id: str, 学号
    name: str, 学生姓名
    age: int, 学生年龄
    gender: str, 性别
    phone: str, 手机号
    class_name: str, 班级
    major: str, 专业
    """
    student_id: str
    name: str
    age: int
    gender: str
    phone: str
    class_name: str
    major: str

class StudentCreate(StudentBase):
    """
    学生创建模型, 继承自学生基础信息模型, 用于创建新学生时的输入验证
    """
    pass

class Student(StudentBase):
    """
    学生信息模型, 继承自学生基础信息模型, 包含学生的数据库ID
    id: int, 学生数据库ID
    """
    id: int
    class Config:
        from_attributes = True
