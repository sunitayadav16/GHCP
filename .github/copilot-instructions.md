# Copilot Instructions

## Terminal Commands
Always generate terminal commands using **PowerShell syntax** for this project.

## Python
When writing Python code, always use **Pydantic 2.x syntax** for data validation and serialization.

### Key Pydantic 2.x Guidelines
- Use `BaseModel` from `pydantic` for defining models
- Use `Field` for field definitions and validation
- Use `model_validate()` for parsing input data
- Use `model_dump()` for serialization
- Leverage type hints for automatic validation
- Use validators with the `@field_validator` decorator

### Example
```python
from pydantic import BaseModel, Field, field_validator

class User(BaseModel):
    name: str = Field(..., min_length=1)
    age: int = Field(..., gt=0)
    email: str
    
    @field_validator('email')
    @classmethod
    def validate_email(cls, v):
        if '@' not in v:
            raise ValueError('Invalid email')
        return v

# Usage
user = User.model_validate({'name': 'John', 'age': 30, 'email': 'john@example.com'})
data = user.model_dump()
```
