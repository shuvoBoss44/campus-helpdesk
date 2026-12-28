from datetime import datetime
import os
import sys
import time

# Bangladesh Red & Green ANSI Palette
GREEN = "\033[92m"
DARK_GREEN = "\033[32m"
RED = "\033[91m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
BOLD = "\033[1m"
DIM = "\033[2m"
RESET = "\033[0m"

# 5-line ASCII Art Digits
DIGITS = {
    "0": [" ███ ", "█   █", "█   █", "█   █", " ███ "],
    "1": ["  █  ", " ██  ", "  █  ", "  █  ", "█████"],
    "2": [" ███ ", "█   █", "  ██ ", " █   ", "█████"],
    "3": ["████ ", "    █", " ███ ", "    █", "████ "],
    "4": ["█  █ ", "█  █ ", "█████", "   █ ", "   █ "],
    "5": ["█████", "█    ", "████ ", "    █", "████ "],
    "6": [" ███ ", "█    ", "████ ", "█   █", " ███ "],
    "7": ["█████", "   █ ", "  █  ", " █   ", " █   "],
    "8": [" ███ ", "█   █", " ███ ", "█   █", " ███ "],
    "9": [" ███ ", "█   █", " ████", "    █", " ███ "],
    ":": ["     ", "  █  ", "     ", "  █  ", "     "],
}

# Rotating live status messages
TICKER_MESSAGES = [
    "Monitoring Benapole border crossing & highway updates...",
    "Countdown active for 12:00 PM BST arrival window...",
    "Awaiting live developments on Sheikh Hasina's return...",
    "Tracking regional news & border checkpoint reports...",
]


def render_big_time(time_str):
  lines = ["", "", "", "", ""]
  for char in time_str:
    for i in range(5):
      lines[i] += DIGITS[char][i] + "  "
  return "\n".join(f"   {line}" for line in lines)


def get_progress_bar(remaining_secs, total_secs, width=42):
  if total_secs <= 0:
    return f"{RED}{'█' * width}{RESET}", 100.0
  elapsed = max(0, total_secs - remaining_secs)
  ratio = min(1.0, elapsed / total_secs)
  filled = int(width * ratio)
  bar = f"{RED}{'█' * filled}{DARK_GREEN}{'░' * (width - filled)}{RESET}"
  return bar, ratio * 100


def main():
  if os.name == "nt":
    os.system("")

  start_time = datetime.now()
  target = start_time.replace(hour=12, minute=0, second=0, microsecond=0)
  total_span = (target - start_time).total_seconds()
  width = 58

  # Hide cursor & clear screen
  sys.stdout.write("\033[?25l\033[2J")

  try:
    tick = 0
    while True:
      now = datetime.now()
      remaining = (target - now).total_seconds()
      sys.stdout.write("\033[H")

      # Header Banner
      print(f"{BOLD}{GREEN}╔{'═' * width}╗{RESET}")
      print(
          f"{BOLD}{GREEN}║{RESET}  {RED}●{RESET} {BOLD}{WHITE}SHEIKH HASINA"
          f" HOMECOMING COUNTDOWN{RESET} {RED}●{RESET}              "
          f" {BOLD}{GREEN}║{RESET}"
      )
      print(
          f"{BOLD}{GREEN}║{RESET}  {DIM}Target: Today at 12:00 PM (BST) |"
          f" Route: Benapole Border{RESET} {BOLD}{GREEN}║{RESET}"
      )
      print(f"{BOLD}{GREEN}╠{'═' * width}╣{RESET}")

      if remaining <= 0:
        print(f"{BOLD}{GREEN}║{' ' * width}║{RESET}")
        print(f"{RED}{BOLD}{render_big_time('00:00:00')}{RESET}")
        print(f"{BOLD}{GREEN}║{' ' * width}║{RESET}")
        print(
            f"{BOLD}{GREEN}║{RESET}   {RED}{BOLD}★ 12:00 PM REACHED — ARRIVAL"
            f" WINDOW IS NOW OPEN ★{RESET}     {BOLD}{GREEN}║{RESET}"
        )
        print(f"{BOLD}{GREEN}╚{'═' * width}╝{RESET}")
        break

      hours, rem = divmod(int(remaining), 3600)
      minutes, seconds = divmod(rem, 60)
      time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
      bar, pct = get_progress_bar(remaining, total_span)

      # Animated spinner & rotating status message
      spinner = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"][tick % 10]
      status_msg = TICKER_MESSAGES[(tick // 15) % len(TICKER_MESSAGES)]

      # Main Clock Display
      print(f"{BOLD}{GREEN}║{' ' * width}║{RESET}")
      print(f"{WHITE}{BOLD}{render_big_time(time_str)}{RESET}")
      print(f"{BOLD}{GREEN}║{' ' * width}║{RESET}")

      # Progress Section
      print(
          f"{BOLD}{GREEN}║{RESET}  {bar} {YELLOW}{BOLD}{pct:5.1f}%{RESET}    "
          f"   {BOLD}{GREEN}║{RESET}"
      )
      print(f"{BOLD}{GREEN}╠{'─' * width}╣{RESET}")

      # Event Info & Live Ticker
      print(
          f"{BOLD}{GREEN}║{RESET}  {BOLD}EVENT :{RESET} Planned Return of"
          f" Former PM Sheikh Hasina       {BOLD}{GREEN}║{RESET}"
      )
      print(
          f"{BOLD}{GREEN}║{RESET}  {BOLD}TIME  :{RESET}"
          f" {now.strftime('%I:%M:%S %p')}  ->  12:00:00 PM (Noon)       "
          f"      {BOLD}{GREEN}║{RESET}"
      )
      print(
          f"{BOLD}{GREEN}║{RESET}  {RED}{spinner}{RESET}"
          f" {YELLOW}{status_msg:<53}{RESET}{BOLD}{GREEN}║{RESET}"
      )
      print(f"{BOLD}{GREEN}╚{'═' * width}╝{RESET}")

      sys.stdout.flush()
      tick += 1
      time.sleep(0.2)

  except KeyboardInterrupt:
    print(f"\n{YELLOW}Countdown stopped.{RESET}")
  finally:
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()


if __name__ == "__main__":
  main()
