from fastapi import APIRouter, HTTPException, Query
from fastapi.exceptions import HTTPException
from typing import List, Any
from src.models._Plant import Plant
from src.perenual.services.__PlantService import PlantService
from src.models import PerenualSpeciesRequest, Datum

router = APIRouter()
plant_service = PlantService()

@router.get("/plants", response_model=List[Plant])
async def get_plants() -> List[Plant]:
    """Get all plants"""
    return plant_service.get_plants()

@router.get("/plant")
async def get_plant(plant_id: int = Query(..., ge=1)) -> Plant:
    """Get a plant by its ID"""
    plants = plant_service.get_plants()
    
    for plant in plants:
        if plant == plant_id:
            return plant
    
    raise HTTPException(
        status_code=404,
        detail=f"Plant with ID {plant_id} not found"
    )

@router.get("/predictions")
async def get_predictions() -> List[Datum]:
    "Get all predictions"
    
    
    answer = PlantService.get_plants_prediction()
    
    if len(answer.data) == 0:
        raise HTTPException(
            status_code=404,
            detail="No predictions found"
        )
    
    return answer.data

@router.get('/predict')
async def predict_growth(scientific_name: str = Query(...)) -> Any:
    
    pass