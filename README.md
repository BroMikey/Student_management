# 学生管理系统

## 🧩 一、首先：选架构 —— **选 BS 架构**

| 架构类型                   | 特点                      | 适用场景                 |
| ---------------------- | ----------------------- | -------------------- |
| **BS（Browser-Server）** | 浏览器访问网页，后端是服务器（FastAPI） | ✅ Web 应用、学生管理系统、课程作业 |


```
浏览器 (Vue前端)
        ↓ HTTP (RESTful API)
FastAPI 后端服务
        ↓
MySQL 数据库
```

---

## 🧱 二、整体项目结构建议

下面是一个标准且清晰的目录结构：

```
student_management/
├── backend/                  # FastAPI 后端
│   ├── app/
│   │   ├── main.py           # 入口
│   │   ├── database.py       # 数据库连接
│   │   ├── models.py         # ORM 模型定义
│   │   ├── schemas.py        # Pydantic 数据验证
│   │   ├── crud.py           # 数据库操作
│   │   └── routers/          # 路由模块
│   │       ├── students.py
│   │       └── auth.py
│   └── requirements.txt
│
├── frontend/                 # Vue 前端
│   ├── src/
│   │   ├── main.js
│   │   ├── App.vue
│   │   └── views/
│   │       ├── LoginView.vue
│   │       └── StudentList.vue
│   └── package.json
│
└── docker-compose.yml        # 可选，用于部署
```

---

## ⚙️ 三、从零搭建步骤

### 🪜 第一步：创建并配置数据库 (MySQL)

1. 安装 MySQL

2. 创建数据库：

   ```sql
   CREATE DATABASE student_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

3. 创建一个用户（可选）：

   ```sql
   CREATE USER 'student_user'@'localhost' IDENTIFIED BY '123456';
   GRANT ALL PRIVILEGES ON student_db.* TO 'student_user'@'localhost';
   ```

---

### 🪜 第二步：搭建 FastAPI 后端

#### 1️⃣ 创建虚拟环境与项目

```bash
mkdir backend && cd backend
python -m venv venv
venv\Scripts\activate   # Windows
pip install fastapi uvicorn sqlalchemy pymysql pydantic
pip freeze > requirements.txt
```

#### 2️⃣ 创建 `app/main.py`

```python
from fastapi import FastAPI
from app.routers import students
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 允许前端访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(students.router)

@app.get("/")
def root():
    return {"message": "Student Management API"}
```

#### 3️⃣ 创建 `app/database.py`

```python
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "mysql+pymysql://student_user:123456@localhost/student_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
```

#### 4️⃣ 创建 `app/models.py`

```python
from sqlalchemy import Column, Integer, String
from app.database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    age = Column(Integer)
    grade = Column(String(10))
```

#### 5️⃣ 创建 `app/schemas.py`

```python
from pydantic import BaseModel

class StudentBase(BaseModel):
    name: str
    age: int
    grade: str

class StudentCreate(StudentBase):
    pass

class Student(StudentBase):
    id: int
    class Config:
        orm_mode = True
```

#### 6️⃣ 创建 `app/crud.py`

```python
from sqlalchemy.orm import Session
from app import models, schemas

def get_students(db: Session):
    return db.query(models.Student).all()

def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student
```

#### 7️⃣ 创建 `app/routers/students.py`

```python
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import crud, schemas, models
from app.database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter(prefix="/students", tags=["students"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[schemas.Student])
def read_students(db: Session = Depends(get_db)):
    return crud.get_students(db)

@router.post("/", response_model=schemas.Student)
def add_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db, student)
```

#### 8️⃣ 运行服务器

```bash
uvicorn app.main:app --reload
```

访问：[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
✅ 你能看到自动生成的 Swagger API 文档。

---

### 🪜 第三步：创建 Vue 前端

```bash
cd ..
npm create vite@latest frontend -- --template vue
cd frontend
npm install axios element-plus
```

#### 修改 `src/main.js`

```js
import { createApp } from 'vue'
import App from './App.vue'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'

const app = createApp(App)
app.use(ElementPlus)
app.mount('#app')
```

#### 创建一个简单页面 `src/views/StudentList.vue`

```vue
<template>
  <div class="p-4">
    <el-button type="primary" @click="loadStudents">加载学生数据</el-button>
    <el-table :data="students" style="width: 100%; margin-top: 20px;">
      <el-table-column prop="id" label="ID" width="50" />
      <el-table-column prop="name" label="姓名" />
      <el-table-column prop="age" label="年龄" />
      <el-table-column prop="grade" label="年级" />
    </el-table>
  </div>
</template>

<script setup>
import axios from 'axios'
import { ref } from 'vue'

const students = ref([])

const loadStudents = async () => {
  const res = await axios.get('http://127.0.0.1:8000/students/')
  students.value = res.data
}
</script>
```

运行：

```bash
npm run dev
```

访问：[http://localhost:5173/](http://localhost:5173/)
✅ 你就能看到前端展示 MySQL 中的学生数据了。
