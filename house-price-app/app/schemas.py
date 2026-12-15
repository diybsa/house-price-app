from pydantic import BaseModel, Field


class HouseFeatures(BaseModel):
    med_inc: float = Field(5.0, gt=0, le=20, description="Median income in tens of thousands of dollars")
    house_age: float = Field(30.0, ge=0, le=100, description="Median house age in years")
    ave_rooms: float = Field(5.5, gt=0, le=100, description="Average rooms per household")
    ave_bedrms: float = Field(1.1, gt=0, le=50, description="Average bedrooms per household")
    population: float = Field(1500.0, gt=0, le=50000, description="Block group population")
    ave_occup: float = Field(3.0, gt=0, le=100, description="Average occupants per household")
    latitude: float = Field(37.87, ge=32, le=42, description="Latitude")
    longitude: float = Field(-122.27, ge=-125, le=-114, description="Longitude")


class Prediction(BaseModel):
    predicted_price_usd: float
    model_name: str
