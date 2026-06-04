print("hello world")
from pathlib import Path
import difflib

# Embedded list of 50 U.S. states as a fallback when states.txt is unavailable
STATES_EMBEDDED = [
	"Alabama","Alaska","Arizona","Arkansas","California","Colorado",
	"Connecticut","Delaware","Florida","Georgia","Hawaii","Idaho",
	"Illinois","Indiana","Iowa","Kansas","Kentucky","Louisiana",
	"Maine","Maryland","Massachusetts","Michigan","Minnesota",
	"Mississippi","Missouri","Montana","Nebraska","Nevada",
	"New Hampshire","New Jersey","New Mexico","New York",
	"North Carolina","North Dakota","Ohio","Oklahoma","Oregon",
	"Pennsylvania","Rhode Island","South Carolina","South Dakota",
	"Tennessee","Texas","Utah","Vermont","Virginia","Washington",
	"West Virginia","Wisconsin","Wyoming",
]

def load_states():
	states_path = Path(__file__).with_name("states.txt")
	if states_path.exists():
		try:
			with open(states_path, encoding="utf-8") as f:
				states = [line.strip() for line in f if line.strip()]
				if states:
					return states
		except Exception:
			pass
	return STATES_EMBEDDED


states = load_states()
states_map = {s.lower(): s for s in states}


def prompt_state():
	while True:
		try:
			answer = input("Which state do you live in? ").strip()
		except EOFError:
			print("No input received. Exiting.")
			return None
		if not answer:
			continue
		key = answer.lower()
		if key in states_map:
			print(f"Welcome, {states_map[key]}!")
			return states_map[key]
		suggestion = difflib.get_close_matches(key, states_map.keys(), n=1, cutoff=0.7)
		if suggestion:
			print(f"Did you mean '{states_map[suggestion[0]]}'? Please try again.")
		else:
			print("State not recognized. Please try again.")


if __name__ == "__main__":
	prompt_state()

