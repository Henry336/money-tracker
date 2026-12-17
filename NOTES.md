# 1. Do boundary/type checking in the arguments themselves
the following branch was a bad idea for several reasons:
```
if month < 1 or month > 12:
    raise HTTPException(404, "Invalid month ID")
```
we're forgetting to validate the year itself, and timestamptz will fail
we're validating after establishing a db connection. We should validate before the connection itself.
The Query class fixes it. If FastAPI catches an error in the call via Query, it'll return an error with status 422 by default