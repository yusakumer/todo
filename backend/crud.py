from sqlalchemy.orm import Session
from models import Task
from schemas import TaskCreate,TaskUpdate

def get_tasks(db:Session):
	return db.query(Task).all()

def get_task(db:Session , task_id:int):
	return  db.query(Task).filter(Task.id == task_id).first()

def create_task(db:Session , task : TaskCreate):
	db_create = Task(title= task.title,
									 description = task.description,
									 completed = task.completed
	)
	db.add(db_create)
	db.commit()
	db.refresh(db_create)
	return db_create

def update_task(db:Session , task_id:int, task:TaskUpdate):
	db_task  = db.query(Task).filter(Task.id == task_id).first()
	if db_task is None:
		return None

	db_task.completed = task.completed
	db.commit()
	db.refresh(db_task)
	return db_task

def delete_task(db:Session,task_id:int) -> bool:
	db_task = db.query(Task).filter(Task.id == task_id).first()
	if db_task is None:
		return False
	else:
		db.delete(db_task)
		db.commit()
		return True