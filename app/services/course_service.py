from sqlalchemy import select, text
from sqlalchemy.orm import Session

from app.common.exception import BizException
from app.models.course import Course
from app.schemas.course import CourseCreate, CourseUpdate


def list_courses(db: Session):
    """查詢所有課程"""
    return list(db.scalars(select(Course)).all())


def get_course(db: Session, course_id: int):
    """查詢單一課程"""

    course = db.get(Course, course_id)

    if course is None:
        raise BizException(404, "課程不存在")

    return course


def create_course(db: Session, data: CourseCreate):
    """新增課程"""

    course = Course(
        name=data.name,
        credit=data.credit,
        teacher_id=data.teacher_id,
    )

    db.add(course)
    db.commit()
    db.refresh(course)

    return course


def update_course(
    db: Session,
    course_id: int,
    data: CourseUpdate
):
    """修改課程"""

    course = get_course(db, course_id)

    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(course, key, value)

    db.commit()
    db.refresh(course)

    return course


def delete_course(db: Session, course_id: int):
    """刪除課程"""

    # 1. 先檢查課程是否存在
    course = db.get(Course, course_id)

    if course is None:
        raise BizException(404, "課程不存在")

    # 2. 檢查是否已經有學生選修
    result = db.execute(
        text("""
            SELECT COUNT(*)
            FROM student_course
            WHERE course_id = :course_id
        """),
        {"course_id": course_id}
    )

    count = result.scalar()

    if count and count > 0:
        raise BizException(
            400,
            "該課程已有學生選修，不能刪除"
        )

    # 3. 沒有人選修才刪除
    db.delete(course)
    db.commit()


def get_course_detail(db: Session, course_id: int):
    """
    查詢課程詳情

    返回：

    {
        "id": 1,
        "name": "Java程序设计",
        "credit": 4.0,
        "teacherId": 1,
        "teacherName": "王老师",
        "studentList": [
            {
                "studentId": 1,
                "studentName": "张三",
                "clazzName": "软件工程1班",
                "score": 85.50
            }
        ]
    }
    """

    # 1. 查詢課程 + 老師
    sql = text("""
        SELECT
            c.id,
            c.name,
            c.credit,
            c.teacher_id,
            t.name AS teacher_name
        FROM course c
        LEFT JOIN teacher t
            ON c.teacher_id = t.id
        WHERE c.id = :course_id
    """)

    course = db.execute(
        sql,
        {"course_id": course_id}
    ).mappings().first()

    if course is None:
        raise BizException(404, "課程不存在")

    # 2. 查詢選修這門課的學生
    student_sql = text("""
        SELECT
            s.id AS student_id,
            s.name AS student_name,
            cl.name AS clazz_name,
            sc.score AS score
        FROM student_course sc
        JOIN student s
            ON sc.student_id = s.id
        LEFT JOIN clazz cl
            ON s.clazz_id = cl.id
        WHERE sc.course_id = :course_id
        ORDER BY s.id
    """)

    students = db.execute(
        student_sql,
        {"course_id": course_id}
    ).mappings().all()

    # 3. 組裝 studentList
    student_list = []

    for student in students:
        student_list.append({
            "studentId": student["student_id"],
            "studentName": student["student_name"],
            "clazzName": student["clazz_name"],
            "score": (
                float(student["score"])
                if student["score"] is not None
                else None
            )
        })

    # 4. 返回完整課程詳情
    return {
        "id": course["id"],
        "name": course["name"],
        "credit": float(course["credit"]),
        "teacherId": course["teacher_id"],
        "teacherName": course["teacher_name"],
        "studentList": student_list
    }


def get_course_statistics(db: Session, course_id: int):
    """
    查詢課程統計資料

    如果前端需要 /courses/{id}/statistics，
    這裡提供基本統計。
    """

    # 先確認課程存在
    course = get_course(db, course_id)

    sql = text("""
        SELECT
            COUNT(*) AS student_count,
            AVG(score) AS average_score,
            MAX(score) AS max_score,
            MIN(score) AS min_score
        FROM student_course
        WHERE course_id = :course_id
    """)

    result = db.execute(
        sql,
        {"course_id": course_id}
    ).mappings().first()

    return {
        "courseId": course.id,
        "studentCount": int(result["student_count"] or 0),
        "averageScore": (
            float(result["average_score"])
            if result["average_score"] is not None
            else None
        ),
        "maxScore": (
            float(result["max_score"])
            if result["max_score"] is not None
            else None
        ),
        "minScore": (
            float(result["min_score"])
            if result["min_score"] is not None
            else None
        )
    }