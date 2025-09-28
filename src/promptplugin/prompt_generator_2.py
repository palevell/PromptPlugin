# prompt_generator_2.py
""" This prompt-generator came from a Gemini chat session, and contains elements (lists)
	that may be useful in this iteration of the prompt generator
"""

import random
import os
import json
from datetime import datetime
from environs import Env
import textwrap

# --- Environment Setup ---
# No longer needed for API calls, but good practice to keep
env = Env()
env.read_env()

# --- Configuration ---
OUTPUT_DIR = "generated_prompts"


def generate_image_prompt():
	"""
	Generates a creative and detailed text prompt for an image generation model.

	This function combines various components like subject, style, lighting,
	and composition to create a rich prompt.
	"""
	subjects = [
		"a majestic lion with a flowing mane",
		"a futuristic cityscape at twilight",
		"a serene underwater coral reef",
		"an enchanted forest with glowing mushrooms",
		"a steampunk airship soaring through clouds",
		"a lone astronaut on a desolate alien planet",
		"a bustling medieval marketplace",
		"a tranquil Japanese garden with a koi pond",
		"a vintage robot reading a book",
		"a whimsical treehouse village",
	]

	styles = [
		"in the style of an oil painting",
		"as a vibrant watercolor illustration",
		"in a photorealistic style",
		"as a detailed pencil sketch",
		"in a low-poly geometric art style",
		"with the aesthetics of cyberpunk",
		"in a minimalist line art style",
		"as a classic comic book panel",
		"in the style of Impressionism",
		"as a high-resolution 3D render",
	]

	details = [
		"with intricate details",
		"highly detailed",
		"with a focus on texture",
		"featuring complex patterns",
		"with a sense of wonder",
		"in a cinematic composition",
		"with a dynamic perspective",
		"with a dreamlike quality",
	]

	lighting = [
		"with dramatic, cinematic lighting",
		"bathed in the soft glow of dawn",
		"illuminated by neon lights",
		"with warm, golden hour lighting",
		"with volumetric lighting and god rays",
		"with moody, chiaroscuro lighting",
	]

	# Combine the different parts to create a prompt
	subject = random.choice(subjects)
	style = random.choice(styles)
	detail = random.choice(details)
	light = random.choice(lighting)

	# Construct the final prompt string
	prompt = f"{subject}, {style}, {detail}, {light}."

	return prompt


def save_prompt_info(prompt, directory):
	"""
	Saves the prompt text to a corresponding info JSON file.

	Args:
		prompt (str): The prompt used to generate the image.
		directory (str): The directory to save the file in.
	"""
	# Create the output directory if it doesn't exist
	os.makedirs(directory, exist_ok=True)

	# Generate a unique filename using a timestamp
	timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
	base_filename = os.path.join(directory, f"prompt_{timestamp}")

	info_filepath = f"{base_filename}.info.json"

	# Save the prompt info
	info_data = {"prompt": prompt}
	try:
		with open(info_filepath, "w") as f:
			json.dump(info_data, f, indent=4)
		print(f"\nPrompt saved to: {info_filepath}")
	except Exception as e:
		print(f"Error saving info file: {e}")


def main():
	"""
	Main function to generate a prompt, print it, and save it to a file.
	"""
	print("--- Creative Prompt Generator ---")

	# 1. Generate a prompt
	prompt = generate_image_prompt()

	# 2. Print the prompt for manual use
	print("\nCOPY THIS PROMPT:")
	print("---------------------------------")
	# Wrap the text to a standard width for better readability
	wrapped_prompt = textwrap.fill(prompt, width=70)
	print(wrapped_prompt)
	print("---------------------------------")

	# 3. Save the prompt to its info file
	save_prompt_info(prompt, OUTPUT_DIR)

	print("\nProcess complete. You can now use the prompt above.")


if __name__ == "__main__":
	main()
