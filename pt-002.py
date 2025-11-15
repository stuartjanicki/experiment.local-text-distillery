from ollama import chat
from pydantic import BaseModel, StringConstraints
from typing import Annotated
import json

info = "The sky appears blue during the daytime due to a phenomenon called Rayleigh scattering. When sunlight enters Earth's atmosphere, it collides with molecules and tiny particles in the air. Sunlight is made up of different colors, each of which has a different wavelength. Blue light waves are shorter and scatter more than other colors when they interact with the gases and particles in the atmosphere.This scattered blue light then disperses in all directions and reaches our eyes from every direction, making the sky appear predominantly blue to us during clear days. At sunrise and sunset, the sky often takes on other colors because the sunlight has to travel through a greater thickness of the Earth's atmosphere, which further scatters the shorter wavelengths (blue and green) more than the longer ones (red, orange). This is why sunsets and sunrises are often painted in warm hues."

class Schema(BaseModel):
    title: Annotated[str, StringConstraints(max_length=20)]
    label: Annotated[str, StringConstraints(min_length=3, max_length=10)]
    description: Annotated[str, StringConstraints(max_length=200)]


response = chat(
  model='llama3.1:8b',
  messages=[{'role': 'user', 'content': f'Distill {info}'}],
  format=Schema.model_json_schema(),
)


parsed = json.loads(response.message.content)
print(parsed)
