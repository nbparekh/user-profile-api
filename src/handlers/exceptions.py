from marshmallow import Schema, fields

"""
Address schema for validating address information.
Error detail schema for standardizing error responses.

{ "a", "b" } is a Set (a collection of unique items).
{ "a": "b" } is a Dictionary (a map of keys to values).
"""

class AddressSchema(Schema):
    street = fields.Str(required=True, 
                        metadata={"description": "Street information."})
    city = fields.Str(required=True, 
                      metadata={"description":"City designation."})
    postal_code = fields.Str(required=True, 
                             metadata={"description":"Postal code identifier."})


class ErrorDetailSchema(Schema):
    error = fields.Str(required=True, 
                       metadata={"description": "Domain error code string."})
    message = fields.Str(required=True, 
                         metadata={"description": "Human readable description."})
    requestId = fields.Str(required=False, 
                           metadata={"description": "Tracking request trace ID."})


# --- Application Business Exceptions ---
class UserProfileException(Exception):
    """Base business error."""
    error_type = "UserProfileError"
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message

class ProfileNotFoundException(UserProfileException):
    error_type = "ProfileNotFound"

class InvalidInputDataException(UserProfileException):
    error_type = "InvalidInputData"