import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, messagebox
from tkinter import ttk

class EnhancedMathServer:
    def __init__(self, root):
        self.root = root
        self.root.title("Enhanced Math Server")
        self.root.geometry("650x450")
        self.root.configure(bg="#e0e0e0")

        # Professional styling
        style = ttk.Style()
        style.configure("TButton", font=("Arial", 11), padding=8)
        style.configure("TLabel", font=("Arial", 11))

        # Main frame
        main_frame = ttk.Frame(root, padding="15")
        main_frame.pack(fill="both", expand=True)

        # Title
        title_label = ttk.Label(main_frame, text="Enhanced Calculation Server", font=("Arial", 16, "bold"), foreground="#333333")
        title_label.pack(pady=15)

        # Log area
        self.log_text = scrolledtext.ScrolledText(main_frame, width=75, height=18, font=("Consolas", 10), bg="#f9f9f9", fg="#222222")
        self.log_text.pack(pady=15)

        # Buttons frame
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=15)

        self.start_button = ttk.Button(button_frame, text="Start Server", command=self.start_server, style="TButton")
        self.start_button.pack(side="left", padx=10)

        self.stop_button = ttk.Button(button_frame, text="Stop Server", command=self.stop_server, state="disabled", style="TButton")
        self.stop_button.pack(side="left", padx=10)

        self.server = None
        self.server_thread = None
        self.running = False

    def handle_client(self, client_socket):
        while self.running:
            try:
                data = client_socket.recv(1024).decode('utf-8')
                if not data or data == 'quit':
                    break
                parts = data.split(',')
                if len(parts) != 3:
                    raise ValueError("Invalid format")
                num1, num2, op = parts
                num1, num2 = float(num1), float(num2)
                if op == 'add':
                    result = num1 + num2
                elif op == 'sub':
                    result = num1 - num2
                elif op == 'mul':
                    result = num1 * num2
                elif op == 'div':
                    if num2 == 0:
                        response = "ERROR: Division by zero"
                    else:
                        result = num1 / num2
                elif op == 'mod':
                    if num2 == 0:
                        response = "ERROR: Modulo by zero"
                    else:
                        result = num1 % num2
                elif op == 'pow':
                    result = num1 ** num2
                else:
                    response = "ERROR: Unknown operation"
                    client_socket.send(response.encode('utf-8'))
                    self.log_text.insert(tk.END, f"Error: {response} for {data}\n")
                    continue
                response = f"RESULT: {result}"
                client_socket.send(response.encode('utf-8'))
                self.log_text.insert(tk.END, f"Processed: {data} -> {response}\n")
                self.log_text.see(tk.END)  # Auto-scroll to end
            except ValueError as ve:
                response = f"ERROR: {ve}"
                client_socket.send(response.encode('utf-8'))
                self.log_text.insert(tk.END, f"Error: {response} for {data}\n")
            except Exception as e:
                response = f"ERROR: {e}"
                client_socket.send(response.encode('utf-8'))
                self.log_text.insert(tk.END, f"Unexpected error: {response}\n")
        client_socket.close()
        self.log_text.insert(tk.END, "Client disconnected\n")
        self.log_text.see(tk.END)

    def start_server(self):
        if not self.running:
            try:
                self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                self.server.bind(('', 6000))  # Bind to all interfaces
                self.server.listen(10)
                self.log_text.insert(tk.END, "Server started on port 6000...\n")
                self.running = True
                self.server_thread = threading.Thread(target=self.accept_clients)
                self.server_thread.daemon = True
                self.server_thread.start()
                self.start_button.config(state="disabled")
                self.stop_button.config(state="normal")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to start server: {e}")

    def stop_server(self):
        if self.running:
            self.running = False
            if self.server:
                self.server.close()
            self.log_text.insert(tk.END, "Server stopped...\n")
            self.start_button.config(state="normal")
            self.stop_button.config(state="disabled")

    def accept_clients(self):
        while self.running:
            try:
                client_sock, addr = self.server.accept()
                self.log_text.insert(tk.END, f"Client connected from: {addr}\n")
                client_thread = threading.Thread(target=self.handle_client, args=(client_sock,))
                client_thread.daemon = True
                client_thread.start()
            except OSError:
                pass  # Expected when server closes

    def on_closing(self):
        self.stop_server()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = EnhancedMathServer(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()
