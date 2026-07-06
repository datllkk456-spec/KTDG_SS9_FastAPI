from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from datetime import datetime, UTC, timezone

app = FastAPI()

tickets_db = [
    {
        "id": 1,
        "movie_name": "Doctor Strange 3",
        "room_code": "IMAX-01",
        "quantity": 2,
        "status": "confirmed",
        "created_at": "2026-07-01T19:00:00Z"
    },
    {
        "id": 2,
        "movie_name": "Avatar 3",
        "room_code": "PREMIUM-02",
        "quantity": 1,
        "status": "confirmed",
        "created_at": "2026-07-01T20:15:00Z"
    }
]


class TicketRequest(BaseModel):
    movie_name: str = Field(..., min_length=1)
    room_code: str = Field(..., min_length=1)
    quantity: int = Field(..., ge=1, le=10)


@app.get("/tickets")
def get_tickets():
    return {
        "statusCode": 200,
        "message": "Lấy danh sách vé thành công!",
        "data": tickets_db,
        "error": None,
        "timestamp": datetime.now(timezone.utc).isoformat() + "Z",        
        "path": "/tickets"
    }


@app.post("/tickets", status_code=status.HTTP_201_CREATED)
def create_ticket(ticket: TicketRequest):

    for item in tickets_db:
        if item["movie_name"] == ticket.movie_name and item["room_code"] == ticket.room_code:
            raise HTTPException(
                status_code=400,
                detail="ERR-CINE-01: Ticket conflict for movie and room combination."
            )

    new_ticket = {
        "id": len(tickets_db) + 1,
        "movie_name": ticket.movie_name,
        "room_code": ticket.room_code,
        "quantity": ticket.quantity,
        "status": "confirmed",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    tickets_db.append(new_ticket)

    return {
        "statusCode": 201,
        "message": "Đặt vé thành công!",
        "data": new_ticket,
        "error": None,
        "timestamp": datetime.utcnow().isoformat(),
        "path": "/tickets"
    }