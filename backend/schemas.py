from pydantic import BaseModel, ConfigDict
from typing import Optional
import datetime


class TaskBase(BaseModel):
	title : str
	description : Optional[str] = None
	completed : bool = False

class TaskCreate(TaskBase):
	pass

class TaskUpdate(BaseModel):
	completed : bool

class Task(TaskBase):
	id : int
	created_at : datetime.datetime
	updated_at : datetime.datetime
	model_config = ConfigDict(from_attributes=True)