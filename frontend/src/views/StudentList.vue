<template>
  <div class="student-management">
    <el-container style="height: calc(100vh - 120px);">
      <!-- 左侧操作部分 -->
      <el-aside width="400px" style="background-color: #f5f7fa; padding: 20px;">
        <h3 style="margin-bottom: 20px;">操作面板</h3>
        
        <!-- 快捷操作 -->
        <div class="quick-actions">
          <el-button type="primary" @click="loadStudents" style="width: 100%; margin-bottom: 10px;">
            查询所有学生
          </el-button>
          <el-button type="warning" @click="addStudent" style="width: 100%; margin-bottom: 10px;">
            添加学生
          </el-button>
          <el-button type="info" @click="resetFilter" style="width: 100%; margin-bottom: 20px;">
            重置
          </el-button>
        </div>

        <!-- 筛选条件 -->
        <div class="filter-section" style="margin-top: 20px;">
          <h4>筛选查询</h4>
          <el-form :model="filterForm" label-width="80px">
            <el-form-item label="学号">
              <el-input v-model="filterForm.studentId" placeholder="学号"></el-input>
            </el-form-item>
            <el-form-item label="姓名">
              <el-input v-model="filterForm.name" placeholder="姓名"></el-input>
            </el-form-item>
            <el-form-item label="年龄范围">
              <div style="display: flex; gap: 10px;">
                <el-input-number 
                  v-model="filterForm.minAge" 
                  :min="1" 
                  :max="100" 
                  placeholder="最小年龄"
                  style="flex: 1;"
                ></el-input-number>
                <el-input-number 
                  v-model="filterForm.maxAge" 
                  :min="1" 
                  :max="100" 
                  placeholder="最大年龄"
                  style="flex: 1;"
                ></el-input-number>
              </div>
            </el-form-item>
            <el-form-item label="性别">
              <el-select v-model="filterForm.gender" placeholder="性别" style="width: 100%;">
                <el-option label="男" value="男"></el-option>
                <el-option label="女" value="女"></el-option>
              </el-select>
            </el-form-item>
            <el-form-item label="手机号">
              <el-input v-model="filterForm.phone" placeholder="手机号"></el-input>
            </el-form-item>
            <el-form-item label="班级">
              <el-input v-model="filterForm.className" placeholder="班级"></el-input>
            </el-form-item>
            <el-form-item label="专业">
              <el-input v-model="filterForm.major" placeholder="专业"></el-input>
            </el-form-item>
            <el-button type="primary" @click="applyFilter" style="width: 100%;">
              应用筛选
            </el-button>
          </el-form>
        </div>
      </el-aside>

      <!-- 右侧显示部分 -->
      <el-main style="padding: 20px;">
        <el-container direction="vertical" style="height: 100%;">
          <!-- 上半部分：显示结果 -->
          <el-header style="height: auto; padding: 0; margin-bottom: 20px;">
            <h3>学生信息列表</h3>
          </el-header>
          <el-main style="padding: 0;">
            <el-table :data="students" style="width: 100%;" border>
              <el-table-column prop="student_id" label="学号" width="120" />
              <el-table-column prop="name" label="姓名" width="100" />
              <el-table-column prop="age" label="年龄" width="80" />
              <el-table-column prop="gender" label="性别" width="80" />
              <el-table-column prop="phone" label="手机号" width="120" />
              <el-table-column prop="class_name" label="班级" width="120" />
              <el-table-column prop="major" label="专业" width="150" />
              <el-table-column label="操作" width="150">
                <template #default="scope">
                  <el-button size="small" @click="editStudent(scope.row)">编辑</el-button>
                  <el-button size="small" type="danger" @click="deleteStudent(scope.row.id)">
                    删除
                  </el-button>
                </template>
              </el-table-column>
            </el-table>
          </el-main>

          <!-- 下半部分：SQL操作 -->
          <el-footer style="height: 200px; padding: 20px 0;">
            <h4 style="margin-bottom: 10px;">SQL语句操作</h4>
            <el-input
              v-model="sqlQuery"
              type="textarea"
              :rows="3"
              placeholder="输入SQL语句，例如：SELECT * FROM students WHERE age > 20"
              style="margin-bottom: 10px;"
            ></el-input>
            <el-button type="primary" @click="executeSql" :loading="sqlLoading">
              执行SQL
            </el-button>
            <div v-if="sqlResult" style="margin-top: 10px;">
              <h5>执行结果：</h5>
              <pre style="background: #f5f7fa; padding: 10px; border-radius: 4px; max-height: 200px; overflow-y: auto;">{{ JSON.stringify(sqlResult, null, 2) }}</pre>
            </div>
          </el-footer>
        </el-container>
      </el-main>
    </el-container>

    <!-- 添加/编辑学生对话框 -->
    <el-dialog 
      v-model="showStudentDialog" 
      :title="isEditing ? '编辑学生' : '添加学生'" 
      width="40%"
    >
      <el-form :model="currentStudent" label-width="100px">
        <el-form-item label="学号">
          <el-input v-model="currentStudent.student_id"></el-input>
        </el-form-item>
        <el-form-item label="姓名">
          <el-input v-model="currentStudent.name"></el-input>
        </el-form-item>
        <el-form-item label="年龄">
          <el-input-number v-model="currentStudent.age" :min="1" :max="100"></el-input-number>
        </el-form-item>
        <el-form-item label="性别">
          <el-select v-model="currentStudent.gender" placeholder="请选择性别">
            <el-option label="男" value="男"></el-option>
            <el-option label="女" value="女"></el-option>
          </el-select>
        </el-form-item>
        <el-form-item label="手机号">
          <el-input v-model="currentStudent.phone"></el-input>
        </el-form-item>
        <el-form-item label="班级">
          <el-input v-model="currentStudent.class_name"></el-input>
        </el-form-item>
        <el-form-item label="专业">
          <el-input v-model="currentStudent.major"></el-input>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showStudentDialog = false">取消</el-button>
        <el-button type="primary" @click="saveStudent">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import axios from 'axios'
import { ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

const students = ref([])
const showStudentDialog = ref(false)
const isEditing = ref(false)
const sqlLoading = ref(false)
const sqlQuery = ref('')
const sqlResult = ref(null)

const currentStudent = ref({
  student_id: '',
  name: '',
  age: 18,
  gender: '',
  phone: '',
  class_name: '',
  major: ''
})

const filterForm = ref({
  studentId: '',
  name: '',
  minAge: null,
  maxAge: null,
  gender: '',
  phone: '',
  className: '',
  major: ''
})

// 加载所有学生
const loadStudents = async () => {
  try {
    const res = await axios.get('http://127.0.0.1:8000/students/')
    students.value = res.data
    ElMessage.success('学生数据加载成功')
  } catch (error) {
    ElMessage.error('加载学生数据失败')
    console.error(error)
  }
}

// 应用筛选条件
const applyFilter = async () => {
  try {
    const params = new URLSearchParams()
    if (filterForm.value.studentId) params.append('student_id', filterForm.value.studentId)
    if (filterForm.value.name) params.append('name', filterForm.value.name)
    if (filterForm.value.minAge) params.append('min_age', filterForm.value.minAge)
    if (filterForm.value.maxAge) params.append('max_age', filterForm.value.maxAge)
    if (filterForm.value.gender) params.append('gender', filterForm.value.gender)
    if (filterForm.value.phone) params.append('phone', filterForm.value.phone)
    if (filterForm.value.className) params.append('class_name', filterForm.value.className)
    if (filterForm.value.major) params.append('major', filterForm.value.major)
    
    const res = await axios.get(`http://127.0.0.1:8000/students/filter?${params.toString()}`)
    students.value = res.data
    ElMessage.success('筛选查询成功')
  } catch (error) {
    ElMessage.error('筛选查询失败')
    console.error(error)
  }
}

// 重置筛选条件
const resetFilter = () => {
  filterForm.value = {
    studentId: '',
    name: '',
    minAge: null,
    maxAge: null,
    gender: '',
    phone: '',
    className: '',
    major: ''
  }
  loadStudents()
  ElMessage.success('筛选条件已重置')
}

// 添加学生
const addStudent = () => {
  isEditing.value = false
  currentStudent.value = {
    student_id: '',
    name: '',
    age: 18,
    gender: '',
    phone: '',
    class_name: '',
    major: ''
  }
  showStudentDialog.value = true
}

// 编辑学生
const editStudent = (student) => {
  isEditing.value = true
  currentStudent.value = { ...student }
  showStudentDialog.value = true
}

// 保存学生（添加或编辑）
const saveStudent = async () => {
  try {
    if (isEditing.value) {
      // 编辑学生
      const res = await axios.put(`http://127.0.0.1:8000/students/${currentStudent.value.id}`, currentStudent.value)
      const index = students.value.findIndex(s => s.id === currentStudent.value.id)
      if (index !== -1) {
        students.value[index] = res.data
      }
      ElMessage.success('学生信息更新成功')
    } else {
      // 添加学生
      const res = await axios.post('http://127.0.0.1:8000/students/', currentStudent.value)
      students.value.push(res.data)
      ElMessage.success('学生添加成功')
    }
    showStudentDialog.value = false
  } catch (error) {
    ElMessage.error(isEditing.value ? '更新学生失败' : '添加学生失败')
    console.error(error)
  }
}

// 删除学生
const deleteStudent = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除这个学生吗？', '警告', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await axios.delete(`http://127.0.0.1:8000/students/${id}`)
    students.value = students.value.filter(s => s.id !== id)
    ElMessage.success('学生删除成功')
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除学生失败')
      console.error(error)
    }
  }
}

// 执行SQL语句
const executeSql = async () => {
  if (!sqlQuery.value.trim()) {
    ElMessage.warning('请输入SQL语句')
    return
  }
  
  try {
    sqlLoading.value = true
    const res = await axios.post('http://127.0.0.1:8000/students/sql', {
      sql: sqlQuery.value
    })
    sqlResult.value = res.data
    ElMessage.success('SQL执行成功')
  } catch (error) {
    ElMessage.error('SQL执行失败')
    console.error(error)
  } finally {
    sqlLoading.value = false
  }
}

// 页面加载时自动加载学生数据
loadStudents()
</script>

<style scoped>
.p-4 {
  padding: 1rem;
}
</style>
