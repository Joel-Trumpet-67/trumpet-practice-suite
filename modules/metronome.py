import time
import sys 
from utils.display import print_header, print_success, print_info, print_divider, print_error, prompt
from colorama import Fore

def _beep_tick(is_downbeat):
    if is_downbeat:
        print(Fore.RED + "TICK" + Fore.WHITE, end="", flush=True)
    else:
        print(Fore.CYAN + "tick " + Fore.WHITE, end="", flush=True)

    try: 
        import winsound 
        if is_downbeat:
            winsound.Beep(880, 150)  # Higher pitch for downbeat
        else:
            winsound.Beep(440, 150)  # Lower pitch for offbeat
    except ImportError:
        sys.stdout.write("\a")  # Fallback beep
        sys.stdout.flush()

def start_metronome():
    print_header("Metronome")
    print_info("Press Ctrl+C to stop the metronome.")

    try:
        bpm = int(prompt("Enter BPM (40-240)"))
        if not (40 <= bpm <= 240):
            print_error("BPM must be between 40 and 240.")
            return
    except ValueError:
        print_error("Invalid input. Please enter a number.")
        return
    # TODO: Add compound time signatures support (e.g. 6/8, 9/8) with different tick patterns.
    # Currently all time signatures are treated as simple (e.g. 4/4, 3/4) with a single tick per beat.
    
    try:
        beats_per_measure = int(prompt("Beats per measure (e.g. 4 for 4/4, 3 for 3/4)"))
        if beats_per_measure< 1:
            print_error("Beats per measure must be a positive integer.")
            return
    except ValueError:
        print_error("Invalid input. Please enter a number.")
        return
    
    interval = 60.0 / bpm
    print_divider()
    print_success(f"Starting at {bpm} BPM, {beats_per_measure}/4 time signature.")
    print_info("Metronome is running... Press Ctrl+C to stop.")\
    
    beat = 0 
    try:
        while True:
            is_downbeat = (beat % beats_per_measure == 0)
            _beep_tick(is_downbeat)
            beat += 1

            if beat % beats_per_measure == 0:
                print()  # New line at the end of each measure

            next_tick = time.perf_counter() + interval
            while time.perf_counter() < next_tick:
                time.sleep(0.001)  # Sleep briefly to reduce CPU usage

    except KeyboardInterrupt:
        print()
        print_divider()
        print_success("Metronome stopped.")
