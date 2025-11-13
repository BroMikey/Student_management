from app.database import SessionLocal, engine
from app.models import Base

# 删除现有表并重新创建
Base.metadata.drop_all(bind=engine)
print("已删除旧表")

# 重新创建所有表
Base.metadata.create_all(bind=engine)
print("已重新创建数据库表")

# 添加一些测试数据
from sqlalchemy.orm import Session
from app.models import Student

db = SessionLocal()

# 添加测试学生数据
test_students = [
    Student(
        student_id="2023001",
        name="张三",
        age=20,
        gender="男",
        phone="13800138001",
        class_name="计算机科学与技术1班",
        major="计算机科学与技术"
    ),
    Student(
        student_id="2023002",
        name="李四",
        age=21,
        gender="男",
        phone="13800138002",
        class_name="软件工程1班",
        major="软件工程"
    ),
    Student(
        student_id="2023003",
        name="王五",
        age=19,
        gender="女",
        phone="13800138003",
        class_name="网络工程1班",
        major="网络工程"
    ),
    Student(
        student_id="2023004",
        name="赵六",
        age=22,
        gender="男",
        phone="13800138004",
        class_name="计算机科学与技术2班",
        major="计算机科学与技术"
    ),
    Student(
        student_id="2023005",
        name="钱七",
        age=20,
        gender="女",
        phone="13800138005",
        class_name="软件工程2班",
        major="软件工程"
    )
]

for student in test_students:
    db.add(student)

db.commit()
print("已添加测试数据")

db.close()
print("数据库初始化完成")
