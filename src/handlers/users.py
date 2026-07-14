import json
from marshmallow import Schema, fields
from swagger_gen.decorators import register_api

class UserRequestSchema(Schema):
    user_id = fields.Int(required=True, metadata={"description": "The unique ID of the user"})
    attributes = fields.List(fields.Str(), metadata={"description": "Profile elements to grab"})

class UserResponseSchema(Schema):
    status = fields.Str(metadata={"description": "Execution status"})
    data = fields.Dict(metadata={"description": "The payload containing profile attributes"})

@register_api(
    path="/user/profile", 
    method="post", 
    schemas={"UserRequest": UserRequestSchema, "UserResponse": UserResponseSchema}
)
def lambda_handler(event, context):
    """
    Get User Profile Details
    ---
    post:
      description: Fetches specific user profile attributes.
      parameters:
        - in: body
          name: body
          required: true
          schema:
            $ref: '#/components/schemas/UserRequest'
      responses:
        200:
          description: Successfully retrieved profile data
          schema:
            $ref: '#/components/schemas/UserResponse'
        400:
          description: Bad parameters
    """
    body = json.loads(event.get("body", "{}"))
    return {
        "statusCode": 200,
        "body": json.dumps({
            "status": "success",
            "data": {"user_id": body.get("user_id"), "role": "developer"}
        })
    }