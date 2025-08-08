from typing import Any, Dict, Generic, List, Optional, Type, TypeVar

from bson import ObjectId
from pydantic import BaseModel, Field
from pymongo.collection import Collection
from pymongo.results import DeleteResult, InsertOneResult, UpdateResult


class PyObjectId(ObjectId):
    """A Pydantic-compatible ObjectId field."""

    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v, _):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

    @classmethod
    def __get_pydantic_core_schema__(cls, _source_type: Any, _handler) -> Any:
        # This method is for Pydantic V2 compatibility
        from pydantic_core import core_schema
        return core_schema.json_or_python_schema(
            json_schema=core_schema.str_schema(),
            python_schema=core_schema.is_instance_schema(ObjectId),
            serialization=core_schema.plain_serializer_function_ser_schema(
                lambda x: str(x)
            ),
        )


# A base model for documents, handling the mapping of `_id` to `id`.
class MongoBaseModel(BaseModel):
    id: Optional[PyObjectId] = Field(default=None, alias="_id")

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True


# Create a TypeVar that is bound to our MongoBaseModel.
# This ensures any model used with the repository inherits from MongoBaseModel.
T = TypeVar("T", bound=MongoBaseModel)


class MongoRepository(Generic[T]):
    """
    A generic repository for performing CRUD operations on a MongoDB collection.
    """

    def __init__(self, collection: Collection, model: Type[T]):
        """
        :param collection: A pymongo.collection.Collection instance.
        :param model: The Pydantic model type for the documents.
        """
        self._collection = collection
        self._model = model

    def _to_model(self, data: Optional[Dict[str, Any]]) -> Optional[T]:
        """Converts a dictionary to a Pydantic model instance."""
        return self._model.model_validate(data) if data else None

    def create(self, item: T) -> T:
        """
        Creates a new document in the collection.
        :param item: The Pydantic model instance to create.
        :return: The created instance, updated with the new ID.
        """
        payload = item.model_dump(by_alias=True, exclude_none=True)
        if "id" in payload and payload["id"] is None:
            del payload["id"]

        result: InsertOneResult = self._collection.insert_one(payload)
        item.id = result.inserted_id
        return item

    def read(self, item_id: str) -> Optional[T]:
        """
        Reads a single document from the collection by its ID.
        :param item_id: The ID of the document to read.
        :return: The Pydantic model instance if found, otherwise None.
        """
        try:
            doc = self._collection.find_one({"_id": ObjectId(item_id)})
            return self._to_model(doc)
        except Exception:  # Handles invalid ObjectId format
            return None

    def list(self, filters: Optional[Dict[str, Any]] = None) -> List[T]:
        """
        Lists documents from the collection, with an optional filter.
        :param filters: A dictionary of MongoDB query filters.
        :return: A list of Pydantic model instances.
        """
        cursor = self._collection.find(filters or {})
        return [self._to_model(doc) for doc in cursor if doc]

    def update(self, item_id: str, updates: Dict[str, Any]) -> Optional[T]:
        """
        Updates a document in the collection.
        :param item_id: The ID of the document to update.
        :param updates: A dictionary of fields to update.
        :return: The updated model instance if found, otherwise None.
        """
        result: UpdateResult = self._collection.update_one(
            {"_id": ObjectId(item_id)}, {"$set": updates}
        )
        return self.read(item_id) if result.matched_count > 0 else None

    def delete(self, item_id: str) -> bool:
        """
        Deletes a document from the collection by its ID.
        :param item_id: The ID of the document to delete.
        :return: True if a document was deleted, otherwise False.
        """
        result: DeleteResult = self._collection.delete_one(
            {"_id": ObjectId(item_id)})
        return result.deleted_count > 0
