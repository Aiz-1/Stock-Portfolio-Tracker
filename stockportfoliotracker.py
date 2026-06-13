import tkinter as tk
from tkinter import ttk, messagebox
import csv
from datetime import datetime

# Hardcoded stock prices
STOCK_PRICES = {
    "Apple": 180.50,
    "Tesla": 250.75,
    "Microsoft": 330.25,
    "Google": 140.30,
    "Amazon": 135.90
}

class StockPortfolioTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Stock Portfolio Tracker")
        self.root.geometry("750x500")
        self.root.configure(bg="white")
        
        self.portfolio = {}
        
        self.create_widgets()
        self.update_display()
    
    def create_widgets(self):
        # Title
        tk.Label(self.root, text="Stock Portfolio Tracker", font=("Arial", 16, "bold"), bg="white", fg="#333").pack(pady=10)
        
        # Input Frame
        input_frame = tk.Frame(self.root, bg="white")
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="Stock:", font=("Arial", 11), bg="white").grid(row=0, column=0, padx=5)
        self.stock_combo = ttk.Combobox(input_frame, values=list(STOCK_PRICES.keys()), width=15, font=("Arial", 11))
        self.stock_combo.grid(row=0, column=1, padx=5)
        self.stock_combo.current(0)
        
        tk.Label(input_frame, text="Quantity:", font=("Arial", 11), bg="white").grid(row=0, column=2, padx=5)
        self.qty_entry = tk.Entry(input_frame, width=10, font=("Arial", 11))
        self.qty_entry.grid(row=0, column=3, padx=5)
        
        tk.Button(input_frame, text="Add", command=self.add_stock, bg="#4CAF50", fg="white", font=("Arial", 10), width=8).grid(row=0, column=4, padx=10)
        
        # Table Frame
        table_frame = tk.Frame(self.root, bg="white")
        table_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        columns = ("Stock", "Quantity", "Price", "Total")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)
        self.tree.heading("Stock", text="Stock")
        self.tree.heading("Quantity", text="Quantity")
        self.tree.heading("Price", text="Price ($)")
        self.tree.heading("Total", text="Total ($)")
        
        self.tree.column("Stock", width=150)
        self.tree.column("Quantity", width=80)
        self.tree.column("Price", width=100)
        self.tree.column("Total", width=120)
        
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Total Label
        self.total_label = tk.Label(self.root, text="Total Investment: $0.00", font=("Arial", 14, "bold"), bg="white", fg="#333")
        self.total_label.pack(pady=10)
        
        # Buttons Frame
        btn_frame = tk.Frame(self.root, bg="white")
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Remove Selected", command=self.remove_stock, bg="#f44336", fg="white", font=("Arial", 10)).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Clear All", command=self.clear_portfolio, bg="#FF9800", fg="white", font=("Arial", 10)).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Save as TXT", command=lambda: self.save_file("txt"), bg="#2196F3", fg="white", font=("Arial", 10)).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Save as CSV", command=lambda: self.save_file("csv"), bg="#009688", fg="white", font=("Arial", 10)).pack(side="left", padx=5)
    
    def add_stock(self):
        stock = self.stock_combo.get()
        qty_str = self.qty_entry.get()
        
        if not stock:
            messagebox.showerror("Error", "Select stock")
            return
        
        try:
            qty = int(qty_str)
            if qty <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Enter valid quantity")
            return
        
        if stock in self.portfolio:
            self.portfolio[stock] += qty
        else:
            self.portfolio[stock] = qty
        
        self.qty_entry.delete(0, tk.END)
        self.update_display()
    
    def remove_stock(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select a stock to remove")
            return
        
        item = self.tree.item(selected[0])
        stock = item['values'][0]
        del self.portfolio[stock]
        self.update_display()
    
    def clear_portfolio(self):
        if self.portfolio:
            self.portfolio.clear()
            self.update_display()
    
    def calculate_total(self):
        total = 0
        for stock, qty in self.portfolio.items():
            total += STOCK_PRICES[stock] * qty
        return total
    
    def update_display(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        
        for stock, qty in self.portfolio.items():
            price = STOCK_PRICES[stock]
            total = qty * price
            self.tree.insert("", "end", values=(stock, qty, f"${price:.2f}", f"${total:.2f}"))
        
        self.total_label.config(text=f"Total Investment: ${self.calculate_total():,.2f}")
    
    def save_file(self, file_type):
        if not self.portfolio:
            messagebox.showwarning("Warning", "Portfolio is empty")
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"portfolio_{timestamp}.{file_type}"
        
        try:
            if file_type == "txt":
                with open(filename, 'w') as f:
                    f.write("="*50 + "\n")
                    f.write("STOCK PORTFOLIO REPORT\n")
                    f.write("="*50 + "\n\n")
                    for stock, qty in self.portfolio.items():
                        price = STOCK_PRICES[stock]
                        total = price * qty
                        f.write(f"{stock}: {qty} shares @ ${price:.2f} = ${total:.2f}\n")
                    f.write(f"\nTOTAL: ${self.calculate_total():,.2f}\n")
            else:
                with open(filename, 'w', newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow(["Stock", "Quantity", "Price", "Total"])
                    for stock, qty in self.portfolio.items():
                        price = STOCK_PRICES[stock]
                        total = price * qty
                        writer.writerow([stock, qty, f"${price:.2f}", f"${total:.2f}"])
                    writer.writerow(["TOTAL", "", "", f"${self.calculate_total():,.2f}"])
            
            messagebox.showinfo("Success", f"Saved as {filename}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

# Run
if __name__ == "__main__":
    root = tk.Tk()
    app = StockPortfolioTracker(root)
    root.mainloop()