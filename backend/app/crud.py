"""
CRUD操作函数
"""
from sqlalchemy.orm import Session
from sqlalchemy import text
from app import models, schemas

def get_students(db: Session):
    return db.query(models.Student).all()

def get_student_by_id(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()

def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def update_student(db: Session, student_id: int, student_update: schemas.StudentCreate):
    db_student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if db_student:
        for key, value in student_update.model_dump().items():
            setattr(db_student, key, value)
        db.commit()
        db.refresh(db_student)
    return db_student

def delete_student(db: Session, student_id: int):
    db_student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if db_student:
        db.delete(db_student)
        db.commit()
    return db_student

def filter_students(
    db: Session, 
    name: str = None,
    min_age: int = None, 
    max_age: int = None, 
    gender: str = None,
    phone: str = None,
    class_name: str = None,
    major: str = None
):
    query = db.query(models.Student)
    
    if name:
        query = query.filter(models.Student.name.like(f"%{name}%"))
    if min_age is not None:
        query = query.filter(models.Student.age >= min_age)
    if max_age is not None:
        query = query.filter(models.Student.age <= max_age)
    if gender:
        query = query.filter(models.Student.gender == gender)
    if phone:
        query = query.filter(models.Student.phone.like(f"%{phone}%"))
    if class_name:
        query = query.filter(models.Student.class_name.like(f"%{class_name}%"))
    if major:
        query = query.filter(models.Student.major.like(f"%{major}%"))
    
    return query.all()

def execute_sql(db: Session, sql: str):
    try:
        result = db.execute(text(sql))
        
        # 如果是SELECT查询，返回结果
        if sql.strip().upper().startswith('SELECT'):
            columns = result.keys()
            rows = result.fetchall()
            return {
                "columns": list(columns),
                "rows": [dict(zip(columns, row)) for row in rows]
            }
        else:
            # 对于非SELECT查询，返回受影响的行数
            db.commit()
            return {"message": "SQL执行成功", "affected_rows": result.rowcount}
    except Exception as e:
        return {"error": str(e)}
