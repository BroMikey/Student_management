"""
学生路由模块
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, schemas, models # 库:引入CRUD操作、数据模型和数据验证模型
from app.database import SessionLocal, engine # 变量:引入数据库会话工厂和数据库引擎

models.Base.metadata.create_all(bind=engine)

router = APIRouter(prefix="/students", tags=["students"])

def get_db():
    """
    获取数据库会话
    :return: 数据库会话
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=list[schemas.Student]) 
def read_students(db: Session = Depends(get_db)):
    """
    获取所有学生信息
    :param db: 数据库会话
    :return: 所有学生信息列表
    """
    return crud.get_students(db)


@router.post("/", response_model=schemas.Student)
def add_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    """
    添加一个新学生
    :param student: 学生信息
    :param db: 数据库会话
    :return: 新添加的学生信息
    """
    return crud.create_student(db, student)


@router.put("/{student_id}", response_model=schemas.Student)
def update_student(student_id: int, student: schemas.StudentCreate, db: Session = Depends(get_db)):
    """
    更新学生信息
    :param student_id: 学生ID
    :param student: 更新的学生信息
    :param db: 数据库会话
    :return: 更新后的学生信息
    """
    db_student = crud.update_student(db, student_id, student)
    if db_student is None:
        raise HTTPException(status_code=404, detail="学生不存在")
    return db_student


@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    """
    删除学生
    :param student_id: 学生ID
    :param db: 数据库会话
    :return: 删除结果
    """
    db_student = crud.delete_student(db, student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="学生不存在")
    return {"message": "学生删除成功"}


@router.get("/filter", response_model=list[schemas.Student])
def filter_students(
    name: str = None,
    min_age: int = None,
    max_age: int = None,
    gender: str = None,
    phone: str = None,
    class_name: str = None,
    major: str = None,
    db: Session = Depends(get_db)
):
    """
    筛选学生信息
    :param name: 姓名
    :param min_age: 最小年龄
    :param max_age: 最大年龄
    :param gender: 性别
    :param phone: 手机号
    :param class_name: 班级
    :param major: 专业
    :param db: 数据库会话
    :return: 筛选后的学生信息列表
    """
    return crud.filter_students(
        db, name, min_age, max_age, gender, phone, class_name, major
    )


@router.post("/sql")
def execute_sql(sql_request: dict, db: Session = Depends(get_db)):
    """
    执行SQL语句
    :param sql_request: 包含SQL语句的请求体
    :param db: 数据库会话
    :return: SQL执行结果
    """
    sql = sql_request.get("sql", "").strip()
    if not sql:
        raise HTTPException(status_code=400, detail="SQL语句不能为空")
    
    # 安全检查：禁止DROP、DELETE等危险操作（在实际生产环境中需要更严格的安全控制）
    dangerous_keywords = ["DROP", "DELETE", "TRUNCATE", "ALTER", "CREATE", "INSERT", "UPDATE"]
    if any(keyword in sql.upper() for keyword in dangerous_keywords):
        raise HTTPException(status_code=403, detail="禁止执行危险SQL操作")
    
    result = crud.execute_sql(db, sql)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    
    return result
