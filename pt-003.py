from ollama import chat

def ask(model, prompt):
    return chat(model=model, messages=[{"role": "user", "content": f'{prompt} return only plain text with no introductions or explanations.'}]).message.content.strip()

info = "The sky appears blue during the daytime due to a phenomenon called Rayleigh scattering. When sunlight enters Earth's atmosphere, it collides with molecules and tiny particles in the air. Sunlight is made up of different colors, each of which has a different wavelength. Blue light waves are shorter and scatter more than other colors when they interact with the gases and particles in the atmosphere.This scattered blue light then disperses in all directions and reaches our eyes from every direction, making the sky appear predominantly blue to us during clear days. At sunrise and sunset, the sky often takes on other colors because the sunlight has to travel through a greater thickness of the Earth's atmosphere, which further scatters the shorter wavelengths (blue and green) more than the longer ones (red, orange). This is why sunsets and sunrises are often painted in warm hues."

title = ask("llama3.1:8b", f"Write a short 5-10 word title for this text:\n\n{info}")
label = ask("llama3.1:8b", f"Give a 2–4 word category label (English only):\n\n{info}")
description = ask("llama3.1:8b", f"Summarize this in 1–2 full English sentences:\n\n{info}")

print({"title": title, "label": label, "description": description})
