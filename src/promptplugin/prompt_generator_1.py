#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# prompt_generator_1.py - Sunday, September 21, 2025
""" This is a prompt generator for the Gemini API """
__version__ = "0.1.0-dev1"

import os
import sys
import time
from datetime import datetime, timedelta
from glob import glob
from os.path import exists, getmtime, join, lexists, realpath
from pathlib import Path

from loguru import logger

__module__ = Path(__file__).resolve().stem
_basedir = Path(__file__).resolve().parent


def main():
	generate_prompt()
	return


def init():
	started = time.strftime(_iso_datefmt, _run_localtime)
	# print(f"Run Start: {__module__} v{__version__} {started}")
	return


def eoj():
	stop_ts = time.time()
	stop_localtime = time.localtime(stop_ts)
	stop_gmtime = time.gmtime(stop_ts)
	duration = timedelta(seconds=(stop_ts - _run_ts))
	# print(f"Run Stop : {time.strftime(_iso_datefmt, stop_localtime)}  Duration: {duration}")
	return


def do_nothing():
	pass


def generate_prompt() -> str:
	prompt = ""
	import random

	# Lists of descriptive phrases
	body_types = [
		"healthy, fit woman with an athletic build and a very generous bust",
		"buxom woman with a toned physique and hourglass figure",
		"fit and curvy woman with an ample bosom and strong legs",
		"slender but busty woman with a well-developed décolletage",
	]

	eye_colors = [
		"piercing icy blue eyes",
		"deep sapphire blue eyes",
		"intense aqua-marine eyes",
		"captivating cat-like green eyes",
		"deep-set hazel eyes with flecks of gold",
		"smoky grey eyes",
		"large, luminous amber eyes",
	]

	faces = [
		"a chiselled jawline and an expression of cool confidence",
		"a soft, heart-shaped face with a wide, mischievous smile",
		"an aristocratic long face with smoldering, heavy-lidded eyes",
		"a sharp, square face with an aloof expression",
		"a friendly, round face with an easygoing charm",
		"a refined, oval face with a sultry, sidelong gaze",
		"a striking, angular face with an air of thoughtful contemplation",
	]

	hairstyles = [
		"long, wavy brown hair",
		"a sleek, chin-length blonde bob",
		"a messy red bun",
		"short, curly black hair",
		"silvery-ash blonde hair pulled back into a severe low bun",
		"cascading, dark chestnut hair in a high, slick ponytail",
		"tousled, copper-red hair swept back from her face",
		"straight, jet-black hair parted sharply down the middle",
		"medium-length honey-blonde hair with light curls at the ends",
		"long, thick auburn hair falling in gentle waves",
	]

	male_physiques = [
		"a tall, muscular man with a powerful, athletic build",
		"a rugged man with a lean, defined physique",
		"a broad-shouldered gentleman with a trim waist and strong arms",
		"a well-groomed man with a sharp, chiseled face and a heroic jawline",
	]

	male_styling = [
		"with neatly cropped dark hair and a clean-shaven face, wearing a sharp tuxedo",
		"with tousled brown hair and a light 5 o'clock shadow, wearing a clean white t-shirt and jeans",
		"with slicked-back blonde hair and a closely-trimmed beard, wearing an open-collared shirt",
		"with dark, messy hair and a full but well-maintained beard, wearing a tailored sport coat",
	]

	# Randomly select one from each list
	selected_body = random.choice(body_types)
	selected_hair = random.choice(hairstyles)

	# Combine them into a single prompt
	prompt = f"A high-resolution photo of a {selected_body} with {selected_hair}."

	print(prompt)
	return prompt


if __name__ == "__main__":
	_run_ts = time.time()
	_run_localtime = time.localtime(_run_ts)
	_run_gmtime = time.gmtime(_run_ts)
	_run_ymd = time.strftime("%Y%m%d", _run_localtime)
	_run_hms = time.strftime("%H%M%S", _run_localtime)
	_run_ymdhms = f"{_run_ymd}_{_run_hms}"
	_iso_datefmt = "%Y-%m-%d %H:%M:%S%z"

	# Configure Directories
	_logdir = Path("~/.local/var/log").expanduser()
	_tmpdir = Path(os.getenv("TMP"))

	# Configure Logging (using Loguru)
	_logfile = _logdir / f"{__module__}.log"
	_errfile = _logdir / f"{__module__}.err"
	logger.remove(0)
	logger.add(
		sys.stderr,
		backtrace=True,
		colorize=True,
		diagnose=True,
		format="<level>{level:8s} {function}:{line:03d}  {message}</level>",
		level="INFO",
	)
	logger.add(
		_logfile,
		colorize=False,
		compression="gz",
		format="<green>{time}</green> <level>{level:8s} {name}:{function}:{line:03d}  {message}</level>",
		rotation="10 MB",
		level="INFO",
	)
	logger.add(
		_errfile,
		colorize=False,
		compression="gz",
		format="<green>{time}></green> <level>{level:8s} {name}:{function}:{line:03d}  {message}</level>",
		rotation="10 MB",
		level="ERROR",
	)
	# logger.add("debug.log", rotation="10 MB", level="DEBUG")
	# logger.add("info.log", rotation="10 MB", level="INFO")
	# logger.add("warning.log", rotation="10 MB", level="WARNING")
	# logger.add("critical.log", rotation="10 MB", level="CRITICAL")

	init()
	main()
	eoj()
