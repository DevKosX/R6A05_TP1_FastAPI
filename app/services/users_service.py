from __future__ import annotations

from app.models.user_model import UserModel
from app.models.user_model_create import UserModelCreate
from app.repositories.protocols.i_users_repository import IUsersRepository

class UsersService:
    """
    Service applicatif : orchestre la logique Users.
    """

    def __init__(self, repository: IUsersRepository = None, factory=None, users_json_path: str = None) -> None:
        self._repository = repository
        self._users = []

        if factory and users_json_path is not None:
            self._users = factory.create_users(users_json_path)

    def list_users(self) -> list[UserModel]:
        if self._repository:
            return self._repository.list_users()
        return list(self._users) 

    def get_user_by_id(self, user_id: int) -> UserModel | None:
        if self._repository:
            return self._repository.get_user_by_id(user_id)
            
        for u in self._users:
            if u.id == user_id:
                return u
        return None

    def create_user(self, payload: UserModelCreate) -> UserModel:
        if self._repository:
            return self._repository.create_user(payload)
            
        next_id = max((u.id for u in self._users), default=0) + 1
        created = UserModel(id=next_id, login=payload.login, age=payload.age)
        self._users.append(created)
        return created