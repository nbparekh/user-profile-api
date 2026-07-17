import json
import uuid
from marshmallow import Schema, fields
from swagger_gen.decorators import register_api

"""
User request and response schemas for handling user profile operations.

When building lambda microservices, Repo 2 (user-profile-api) is your local codebase, 
while Repo 1 (api-swagger-generator) is a separate shared library.
    - from swagger_gen.decorators import register_api
    The code at the top of the file loads instantly without needing swagger_gen.
    - from swagger_gen.errors import handle_exception -- 
      in exception block, this import is deferred until an actual exception occurs.
    The code only looks for swagger_gen if a live execution actually crashes.
"""

from handlers.exceptions import (
    AddressSchema,
    ErrorDetailSchema,
    ProfileNotFoundException, 
    InvalidInputDataException
)

# --- Operational Schemas ---
class UserRequestSchema(Schema):
    user_id = fields.Int(required=True)
    addresses = fields.List(fields.Nested(AddressSchema), required=False)


class UserResponseSchema(Schema):
    status = fields.Str(required=True)
    transaction_id = fields.Str(required=True)
    data = fields.Dict(required=False)
    error_details = fields.Nested(ErrorDetailSchema, allow_none=True, required=False)


# Mapping classes directly to statuses cleanly
ERROR_ROUTING_MAP = {
    InvalidInputDataException: 400,
    ProfileNotFoundException: 404
}


@register_api(
    path="/user/profile",
    method="post", 
    schemas={
        "UserRequest": UserRequestSchema, 
        "UserResponse": UserResponseSchema,
        "ErrorResponse": ErrorDetailSchema
    },
    errors=ERROR_ROUTING_MAP
)
def lambda_handler(event, context):
    try:
        # Straightforward, readable control flow
        return process_request(event)
        
    except Exception as e:
        # Explicit call passing parameters without decorator black boxes
        from swagger_gen.errors import handle_exception
        return handle_exception(e, event, ERROR_ROUTING_MAP)


def process_request(event) -> dict:
    body = json.loads(event.get("body", "{}"))
    user_id = body.get("user_id")
    addresses = body.get("addresses", [])

    transaction_id = str(uuid.uuid4())

    if not user_id:
        raise InvalidInputDataException("The request payload is missing the user_id field.")

    if user_id == 999:
        raise ProfileNotFoundException(f"Profile records for user ID {user_id} could not be located.")

    # Successful return: structure matches failure format but error_details is explicitly null
    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps({
            "status": "success",
            "transaction_id": transaction_id,
            "data": {
                "user_id": user_id,
                "role": "developer",
                "total_addresses_saved": len(addresses)
            },
            "error_details": None
        })
    }