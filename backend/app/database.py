from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "mysql+pymysql://student_user:123456@localhost/student_db"
"""
数据库配置模块
"""



engine = create_engine(SQLALCHEMY_DATABASE_URL)# 创建数据库引擎
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)# 创建数据库会话工厂
Base = declarative_base()# 创建数据库模型基类
