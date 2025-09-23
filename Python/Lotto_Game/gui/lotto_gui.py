# Tkinter GUI for Lotto Simulator


import tkinter as tk
import threading
from controllers.lotto_controller import LottoController
from services.csv_exporter import CsvExporter

# --- Controller + Exporter ---
controller = LottoController()
exporter = CsvExporter()


# --- Helper to read user numbers ---
def six_user_numbers():
    # Split input by commas and convert to list of integers
    text = entry_numbers.get()  # Text inside the input box
    parts = text.split(",")

    nums = []
    for p in parts:
        cleaned = p.strip()
        if cleaned != "":  # if isn't empty
            number = int(cleaned)
            nums.append(number)
    return nums


# ======================= Button actions ===================

#  Play one round and show the result
def play_once_gui():

    try:
        user_numbers = six_user_numbers()  # get numbers from input field
        count, matches, drawn = controller.play_once_controller(user_numbers) # play once with these numbers

        lbl_your.config(text="Your numbers: " + str(user_numbers))  #  show user numbers
        lbl_drawn.config(text="Drawn numbers: " + str(drawn)) # show drawn numbers
        lbl_matches.config(text="Matches: " + str(sorted(matches)) + " (count=" + str(count) + ")") # show matches and count
        lbl_stats.config(text="Stats: " + str(controller.get_stats_controller())) #show current statistics
        lbl_status.config(text="OK", fg="green") # show status message

    # if error happens (e.g. wrong input), show error
    except Exception as e:
        lbl_status.config(text="Error: " + str(e), fg="red")


# Run many rounds in background to keep UI free
def auto_play_gui():
    try:
        rounds = int(entry_rounds.get().strip())  # Number of rounds
    except:
        lbl_status.config(text="Error: Rounds must be an integer", fg="red")
        return

    lbl_status.config(text="Auto-play running...", fg="purple")   #  show status message


    # Function that runs in a separate (jodaganeh) thread
    def auto_play_running():
        try:
            user_numbers = six_user_numbers()
            controller.play_many_sync_controller(user_numbers, rounds)
        except Exception as e:
            def show_error():
                lbl_status.config(text="Error: " + str(e), fg="red")

            root.after(0, show_error)
        root.after(0, update_after_auto) # After completion: Update interface


    # Function to update interface after completion
    def update_after_auto():
        lbl_stats.config(text="Stats: " + str(controller.get_stats_controller()))
        lbl_status.config(text="Auto-play finished.", fg="green")

    threading.Thread(target=auto_play_running, daemon=True).start()     # Start background thread
    # daemon threads stop automatically when main program exits

 #Reset statistics
def on_reset_stats():
    controller.reset_stats_controller()
    lbl_stats.config(text=f"Stats: {controller.get_stats_controller()}")
    lbl_your.config(text="Your numbers: -")
    lbl_drawn.config(text="Drawn numbers: -")
    lbl_matches.config(text="Matches: -")
    lbl_status.config(text="Statistics reset.", fg="blue")

#Save statistics to CSV
def on_save_csv():
    stats = controller.get_stats_controller()
    exporter.save_statistics(stats, filename="lotto_stats.csv")
    lbl_status.config(text="Saved to lotto_stats.csv", fg="blue")


# ======================= Build UI =====================
root = tk.Tk()
root.title("Lotto Simulator")


# ====================== Section Input ==================
frm_input = tk.Frame(root, padx=8, pady=6)
frm_input.pack(fill="x")

tk.Label(frm_input, text="Enter 6 numbers comma-separated:").grid(row=0, column=0, sticky="w")
entry_numbers = tk.Entry(frm_input, width=32)
entry_numbers.insert(0, "1,2,3,4,5,6")
entry_numbers.grid(row=0, column=1, padx=8)

# Rounds inline with label
tk.Label(frm_input, text="Rounds for Auto-Play:").grid(row=1, column=0, sticky="w", pady=(6,0))
entry_rounds = tk.Entry(frm_input, width=10)
entry_rounds.insert(0, "0")
entry_rounds.grid(row=1, column=1, sticky="w", padx=8, pady=(6,0))

# ======================== Section Controls =======================
frm_controls = tk.Frame(root, padx=8, pady=6)
frm_controls.pack(fill="x")

btn_once = tk.Button(frm_controls, text="Play Once", width=16, command=play_once_gui)
btn_once.grid(row=0, column=0, padx=5)

btn_auto = tk.Button(frm_controls, text="Auto-Play Async", width=16, command=auto_play_gui)
btn_auto.grid(row=0, column=1, padx=5)

btn_reset = tk.Button(frm_controls, text="Reset Stats", width=16, command=on_reset_stats)
btn_reset.grid(row=0, column=2, padx=5)

btn_save  = tk.Button(frm_controls, text="Save To CSV File",   width=16, command=on_save_csv)
btn_save.grid(row=0, column=3, padx=5)

# =============================== Section Results =========================
frm_results = tk.Frame(root, padx=8, pady=6, relief="groove", borderwidth=1)
frm_results.pack(fill="x", pady=(4,0))

tk.Label(frm_results, text="Your numbers:").grid(row=0, column=0, sticky="w")
lbl_your = tk.Label(frm_results, text="-")
lbl_your.grid(row=0, column=1, sticky="w", padx=8)

tk.Label(frm_results, text="Drawn numbers:").grid(row=1, column=0, sticky="w")
lbl_drawn = tk.Label(frm_results, text="-")
lbl_drawn.grid(row=1, column=1, sticky="w", padx=8)

tk.Label(frm_results, text="Matches:").grid(row=2, column=0, sticky="w")
lbl_matches = tk.Label(frm_results, text="-")
lbl_matches.grid(row=2, column=1, sticky="w", padx=8)

# ======================= Section Stats ======================
frm_stats = tk.Frame(root, padx=8, pady=6)
frm_stats.pack(fill="x")

tk.Label(frm_stats, text="Stats 0 up to 6 correct:").grid(row=0, column=0, sticky="w")
lbl_stats = tk.Label(frm_stats, text=str(controller.get_stats_controller()))
lbl_stats.grid(row=0, column=1, sticky="w", padx=8)

# =================================== Status Bar ==========================
frm_status = tk.Frame(root, padx=8, pady=6)
frm_status.pack(fill="x")

lbl_status = tk.Label(frm_status, text="Ready.", fg="blue", anchor="w")
lbl_status.pack(fill="x")


# Run app
if __name__ == "__main__":
    root.mainloop()
