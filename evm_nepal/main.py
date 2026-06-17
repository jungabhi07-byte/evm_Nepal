import tkinter as tk
from tkinter import messagebox, simpledialog
import os
from config import CANDIDATES, ADMIN_PASSWORD
import database

class EVMApplication(tk.Tk):
    def __init__(self):
        super().__init__()
        
        database.initialize_results()
        
        self.title("Nepal Electronic Voting Machine (EVM) 2028")
        self.geometry("680x650")
        self.configure(bg="#f4f6f9")
        
        # Track our current logged-in voter context globally
        self.verified_voter_id = None
        self.photo_references = {}  # Keeps image references alive in memory
        
        # Permanent Top App Branding Banner Frame
        self.create_header()
        
        # Screen Wrapper State Controller
        self.container = tk.Frame(self, bg="#f4f6f9")
        self.container.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        
        # Bootstrap: Display verification gateway instantly on startup
        self.show_verification_screen()
        
        # Permanent Fixed Bottom Footer Frame
        self.create_footer()

    def create_header(self):
        header_frame = tk.Frame(self, bg="#1e3a8a")
        header_frame.pack(fill=tk.X)
        
        title_label = tk.Label(
            header_frame, 
            text="🇳🇵 DIRECT PRIME MINISTER ELECTION, NEPAL 2028 🇳🇵", 
            font=("Arial", 15, "bold"), 
            bg="#1e3a8a", 
            fg="white"
        )
        title_label.pack(pady=(15, 5))
        
        subtitle_label = tk.Label(
            header_frame, 
            text="Election Commission Prototype - Multi-Screen Secure Gateway", 
            font=("Arial", 10, "italic"), 
            bg="#1e3a8a", 
            fg="#93c5fd"
        )
        subtitle_label.pack(pady=(0, 15))

    def clear_container(self):
        """Clears all elements currently rendering inside our main layout frame."""
        for widget in self.container.winfo_children():
            widget.destroy()

    def show_verification_screen(self):
        """Screen 1: Forces authentication checks prior to granting system access rights."""
        self.clear_container()
        self.verified_voter_id = None
        
        verify_card = tk.Frame(self.container, bg="white", bd=1, relief=tk.GROOVE)
        verify_card.pack(pady=60, padx=20, ipady=30, ipadx=20, fill=tk.X)
        
        icon_label = tk.Label(verify_card, text="🔒", font=("Arial", 36), bg="white")
        icon_label.pack(pady=10)
        
        prompt_lbl = tk.Label(
            verify_card, 
            text="Voter Identity Access Check", 
            font=("Arial", 14, "bold"), 
            bg="white", 
            fg="#1e3a8a"
        )
        prompt_lbl.pack()
        
        info_lbl = tk.Label(
            verify_card, 
            text="Please type your official 10-digit National ID (NIN) below to unlock your ballot paper:", 
            font=("Arial", 10), 
            bg="white", 
            fg="#4b5563",
            wraplength=450
        )
        info_lbl.pack(pady=(5, 20))
        
        # Input Text Entry Field node hook
        self.id_entry = tk.Entry(verify_card, font=("Arial", 16), justify="center", width=22, bd=2, relief=tk.SOLID)
        self.id_entry.pack(pady=5)
        self.id_entry.focus_set()
        
        submit_btn = tk.Button(
            verify_card, 
            text="Verify Identification", 
            font=("Arial", 11, "bold"), 
            bg="#10b981", 
            fg="white",
            activebackground="#059669",
            activeforeground="white",
            cursor="hand2",
            padx=20,
            command=self.process_verification
        )
        submit_btn.pack(pady=20)

    def process_verification(self):
        voter_input = self.id_entry.get().strip()
        
        if not voter_input.isdigit() or len(voter_input) != 10:
            messagebox.showerror("Invalid ID", "❌ Access Denied!\nNepal National ID must be exactly a 10-digit numeric value.")
            return
            
        # Securely pass criteria attributes forward into state engine
        self.verified_voter_id = voter_input
        messagebox.showinfo("Identity Clear", "✅ Authorization Approved!\nYour secure terminal session ballot is now unlocked.")
        
        # Route to Screen 2
        self.show_ballot_screen()

    def show_ballot_screen(self):
        """Screen 2: Simpler ballot menu embedded with photographic references directly."""
        self.clear_container()
        
        top_bar = tk.Frame(self.container, bg="#f4f6f9")
        top_bar.pack(fill=tk.X, pady=(10, 15))
        
        voter_lbl = tk.Label(
            top_bar, 
            text=f"Active Voter Session: NIN-X-X-X-{self.verified_voter_id[-4:]}", 
            font=("Arial", 10, "bold"), 
            bg="#f4f6f9", 
            fg="#16a34a"
        )
        voter_lbl.pack(side=tk.LEFT)
        
        logout_btn = tk.Button(top_bar, text="Cancel / Exit", bg="#ef4444", fg="white", font=("Arial", 9), command=self.show_verification_screen)
        logout_btn.pack(side=tk.RIGHT)
        
        # Ballot box wrapper area layout structures
        ballot_scroll_frame = tk.Frame(self.container, bg="#f4f6f9")
        ballot_scroll_frame.pack(fill=tk.BOTH, expand=True)

        # Loop through dictionary data definitions
        for num, candidate_name in CANDIDATES.items():
            row_frame = tk.Frame(ballot_scroll_frame, bg="white", bd=1, relief=tk.GROOVE)
            row_frame.pack(fill=tk.X, pady=5)
            
            # Left serial numbers indicators
            num_label = tk.Label(row_frame, text=f"[{num}]", font=("Arial", 12, "bold"), bg="white", fg="#1e3a8a", width=4)
            num_label.pack(side=tk.LEFT, padx=5)
            
            # PHOTOGRAPH INJECTION NODE
            photo_label = tk.Label(row_frame, text="[📷]", font=("Arial", 10), width=8, height=3, bg="#e5e7eb", fg="#6b7280")
            photo_label.pack(side=tk.LEFT, padx=10, pady=5)
            
            # Dynamic image file lookup mapping logic 
            image_path = os.path.join(os.path.dirname(__file__), "images", f"{num}.png")
            if os.path.exists(image_path):
                try:
                    img = tk.PhotoImage(file=image_path)
                    photo_label.config(image=img, width=64, height=64, bg="white")
                    self.photo_references[num] = img # Keep reference alive to avoid garbage collection
                except Exception:
                    pass # Fall back to generic placeholder icon safely
            
            # Center Profile Candidate Text Label layout values
            name_label = tk.Label(row_frame, text=candidate_name, font=("Arial", 12, "bold"), bg="white", fg="#1f2937")
            name_label.pack(side=tk.LEFT, padx=10)
            
            # Right edge activation transaction execution buttons 
            vote_btn = tk.Button(
                row_frame, 
                text="VOTE 🗳️", 
                font=("Arial", 10, "bold"),
                bg="#2563eb", 
                fg="white", 
                activebackground="#1d4ed8",
                activeforeground="white",
                padx=15,
                pady=10,
                cursor="hand2",
                command=lambda name=candidate_name: self.confirm_and_cast(name)
            )
            vote_btn.pack(side=tk.RIGHT, padx=15)

    def confirm_and_cast(self, candidate_name):
        confirm = messagebox.askyesno(
            "Final Step", 
            f"Are you sure you want to cast your ballot for:\n\n👉 {candidate_name}?"
        )
        if confirm:
            success = database.cast_vote(self.verified_voter_id, candidate_name)
            if success:
                messagebox.showinfo("Success", "🎉 Vote logged securely to election_results.txt file!")
            else:
                messagebox.showerror("Error", "Could not complete operation write tasks.")
            
            # Session ends, loop cleanly back to login page screen configuration matrix
            self.show_verification_screen()

    def create_footer(self):
        footer_frame = tk.Frame(self, bg="#e5e7eb")
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        admin_btn = tk.Button(
            footer_frame, 
            text="Admin Panel", 
            font=("Arial", 9), 
            bg="#e5e7eb", 
            fg="#6b7280", 
            bd=0,
            activebackground="#d1d5db",
            command=self.open_admin_panel
        )
        admin_btn.pack(side=tk.RIGHT, padx=15, pady=8)
        
        info_label = tk.Label(footer_frame, text="Secure Device Terminal ID: #EVM-2028-NPL", font=("Arial", 8), bg="#e5e7eb", fg="#9ca3af")
        info_label.pack(side=tk.LEFT, padx=15, pady=8)

    def open_admin_panel(self):
        password_input = simpledialog.askstring("Security Check", "Enter Government Official Admin Password:", show='*')
        if password_input == ADMIN_PASSWORD:
            results = database.get_results()
            results_window = tk.Toplevel(self)
            results_window.title("Official Audit Log Tally Counts")
            results_window.geometry("450x400")
            results_window.configure(bg="#ffffff")
            
            title = tk.Label(results_window, text="Live Certified Tallies", font=("Arial", 14, "bold"), bg="#ffffff", fg="#dc2626")
            title.pack(pady=15)
            
            for candidate, counts in results.items():
                lbl = tk.Label(results_window, text=f"📊 {candidate.ljust(30)} : {counts} Votes", font=("Courier", 11, "bold"), bg="#ffffff", fg="#1f2937")
                lbl.pack(anchor=tk.W, padx=40, pady=5)
                
            close_btn = tk.Button(results_window, text="Close Dashboard", command=results_window.destroy, bg="#374151", fg="white")
            close_btn.pack(pady=25)
        elif password_input is not None:
            messagebox.showerror("Access Denied", "Invalid system clearance parameters.")

if __name__ == "__main__":
    app = EVMApplication()
    app.mainloop()