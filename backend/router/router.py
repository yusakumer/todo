from typing import List

from fastapi import APIRouter,Depends,HTTPException
from schemas import Task,TaskCreate,TaskUpdate
from database import get_db
from sqlalchemy.orm import Session
import crud

router = APIRouter(
		prefix="/task",
		tags=["task"]
)

@router.get("/",response_model=List[Task])
def get_tasks(db:Session = Depends(get_db)):
	return crud.get_tasks(db)

@router.get("/{task_id}",response_model=Task)
def get_task(task_id :int,db:Session = Depends(get_db)):
	task = crud.get_task(db,task_id)
	if task is None:
		raise HTTPException(status_code=404,detail="Task not found")
	return task

@router.post("/",response_model=Task,status_code=201)
def create_task(task:TaskCreate,db:Session = Depends(get_db)):
	return crud.create_task(db,task)

@router.put("/{task_id}",response_model=Task)
def task_update(task_id:int , task : TaskUpdate,db:Session = Depends(get_db)):
	task_up = crud.update_task(db,task_id,task)
	if task_up is None:
		raise HTTPException(status_code=404,detail="更新するidのデータがありません")
	return task_up


@router.delete("/{task_id}",status_code=204)
def delete_task(task_id: int , db:Session = Depends(get_db)):
	task_del = crud.delete_task(db,task_id)
	if task_del is False:
		raise HTTPException(status_code=404,detail= "削除予定のデータがありません")
		