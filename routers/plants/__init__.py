from fastapi import APIRouter

PLANTS_ROUTER = APIRouter(
    prefix="/plants",
    tags=["Plants"]
)