from fastapi import HTTPException, status
def not_found(entity="Resource"):
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"{entity} not found")
