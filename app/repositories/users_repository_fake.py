from app.models.user_model import UserModel
from app.models.user_model_create import UserModelCreate
from app.factories.users_factory import UsersFactory 

class FakeUsersRepository:

    def __init__(self, factory: UsersFactory, json_path: str):
        self._storage: dict[int, UserModel] = {}
        users = factory.create_users(json_path) 
        
        for user in users:
            self._storage[user.id] = user

    def list_users(self) -> list[UserModel]:
        return list(self._storage.values())

    def get_user_by_id(self, user_id: int) -> UserModel | None:
        return self._storage.get(user_id)

    def create_user(self, payload: UserModelCreate) -> UserModel:

        if self._storage:
            new_id = max(self._storage.keys()) + 1
        else:
            new_id = 1

        new_user = UserModel(
            id=new_id,
            login=payload.login,
            age=payload.age
        )
        self._storage[new_id] = new_user
        
        return new_user