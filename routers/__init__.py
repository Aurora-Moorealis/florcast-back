from fastapi import APIRouter
from .plants import PLANTS_ROUTER

ROUTERS: list[APIRouter] = [
    PLANTS_ROUTER
]