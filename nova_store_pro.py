"""
🚀 NOVA STORE Pro – Application Complète
✅ Dashboard - KPIs, Alertes
✅ Ventes - Panier avec boutons +, -, Supprimer, Valider
✅ Stock - CRUD complet
✅ Clients - CRUD complet
✅ Fournisseurs - CRUD complet
✅ Rapports - Export CSV
✅ Interface Cyber/Dark Premium
"""

import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import csv
import json

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class NovaStorePro:
    def __init__(self, root):
        self.root = root
        self.root.title("🚀 NOVA STORE Pro")
        self.root.geometry("1450x920")
        self.root.minsize(1200, 750)

        # === PALETTE DE COULEURS ===
        self.colors = {
            "bg": "#0B0B14",
            "card": "#121224",
            "card_hover": "#191932",
            "card_light": "#16162D",
            "accent_blue": "#00F0FF",
            "accent_blue_hover": "#5CE1E6",
            "accent_purple": "#A855F7",
            "accent_purple_hover": "#C084FC",
            "accent_cyan": "#00F0FF",
            "accent_gold": "#FFBD59",
            "text": "#F3F4F6",
            "text_gray": "#9CA3AF",
            "text_dark": "#111122",
            "green": "#10B981",
            "green_hover": "#34D399",
            "red": "#F87171",
            "red_hover": "#FCA5A5",
            "orange": "#F97316",
            "orange_hover": "#FB923C",
            "yellow": "#FACC15",
            "border": "#1F1F3E",
            "border_light": "#2D2D5A",
        }
        self.root.configure(fg_color=self.colors["bg"])

        # === VARIABLES ===
        self.cart = []
        self.cart_total = 0
        self.current_user = "Admin"
        self.current_page = "Dashboard"
        self.sale_id = 1
        self.product_id_counter = 11
        self.client_id_counter = 4
        self.fournisseur_id_counter = 3
        self.total_label = None
        self.clients = []
        self.fournisseurs = []
        
        # Produits d'exemple
        self.products = [
            {"id": 1, "name": "MacBook Pro M3", "category": "Électronique", "price": 16500, "stock": 8},
            {"id": 2, "name": "iPhone 15 Pro", "category": "Électronique", "price": 11500, "stock": 12},
            {"id": 3, "name": "iPad Air", "category": "Électronique", "price": 5500, "stock": 15},
            {"id": 4, "name": "AirPods Pro", "category": "Électronique", "price": 2200, "stock": 25},
            {"id": 5, "name": "Montre Rolex", "category": "Accessoires", "price": 35000, "stock": 3},
            {"id": 6, "name": "Sac Louis Vuitton", "category": "Accessoires", "price": 12500, "stock": 5},
            {"id": 7, "name": "Parfum Dior", "category": "Cosmétique", "price": 1200, "stock": 30},
            {"id": 8, "name": "Crème La Mer", "category": "Cosmétique", "price": 2500, "stock": 20},
            {"id": 9, "name": "Café Blue Mountain", "category": "Alimentaire", "price": 450, "stock": 50},
            {"id": 10, "name": "Thé Mariage Frères", "category": "Alimentaire", "price": 350, "stock": 40},
        ]
        
        # Clients d'exemple
        self.clients = [
            {"id": 1, "name": "Mohammed VI", "phone": "0612345678", "email": "mohammed@royal.ma", "company": "Royauté"},
            {"id": 2, "name": "Karim Benzema", "phone": "0623456789", "email": "karim@football.com", "company": "Sport Pro"},
            {"id": 3, "name": "Nadia Chihaja", "phone": "0634567890", "email": "nadia@chihaja.com", "company": "Chihaja Group"},
        ]
        
        # Fournisseurs d'exemple
        self.fournisseurs = [
            {"id": 1, "name": "Apple Premium", "phone": "0611122334", "email": "apple@premium.com", "contact": "Ali Tech"},
            {"id": 2, "name": "LVMH Maroc", "phone": "0622233445", "email": "lv@maroc.com", "contact": "Sophie Luxury"},
        ]
        
        self.create_ui()
        self.start_clock()

    # ============================================================
    # INTERFACE PRINCIPALE
    # ============================================================
    def create_ui(self):
        # === SIDEBAR ===
        self.sidebar = ctk.CTkFrame(self.root, width=280, corner_radius=0, 
                                    fg_color=self.colors["card"], border_width=0)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # === LOGO ===
        logo_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        logo_frame.pack(pady=(25, 20), padx=20, fill="x")

        badge_row = ctk.CTkFrame(logo_frame, fg_color="transparent")
        badge_row.pack(anchor="w")

        logo_icon = ctk.CTkFrame(badge_row, width=42, height=42, corner_radius=10,
                                  fg_color="transparent", border_width=2,
                                  border_color=self.colors["accent_blue"])
        logo_icon.pack(side="left", padx=(0, 12))
        logo_icon.pack_propagate(False)
        
        ctk.CTkLabel(logo_icon, text="N", font=ctk.CTkFont(size=22, weight="bold"),
                     text_color=self.colors["accent_blue"]).pack(expand=True)

        title_col = ctk.CTkFrame(badge_row, fg_color="transparent")
        title_col.pack(side="left")
        ctk.CTkLabel(title_col, text="NOVA STORE", font=ctk.CTkFont(size=20, weight="bold"),
                     text_color=self.colors["text"]).pack(anchor="w")
        ctk.CTkLabel(title_col, text="Professional Edition", font=ctk.CTkFont(size=10, weight="bold"),
                     text_color=self.colors["accent_blue"]).pack(anchor="w")
        
        sep = ctk.CTkFrame(self.sidebar, height=1, fg_color=self.colors["border"])
        sep.pack(fill="x", padx=20, pady=(0, 15))

        # === STATS ===
        stats_box = ctk.CTkFrame(self.sidebar, fg_color=self.colors["card_light"], corner_radius=12,
                                 border_width=1, border_color=self.colors["border"])
        stats_box.pack(pady=(0, 15), padx=15, fill="x")

        stats_items = [
            ("💰", "CA Global", self.colors["green"]),
            ("📦", "Stock Total", self.colors["accent_blue"]),
            ("👤", "Clients", self.colors["accent_purple"]),
            ("📊", "Ventes", self.colors["orange"]),
        ]

        for i, (icon, label, color) in enumerate(stats_items):
            row = ctk.CTkFrame(stats_box, fg_color="transparent")
            row.pack(fill="x", padx=12, pady=(10 if i == 0 else 6, 10 if i == len(stats_items) - 1 else 0))

            icon_chip = ctk.CTkLabel(row, text=icon, font=ctk.CTkFont(size=14))
            icon_chip.pack(side="left", padx=(2, 8))

            text_col = ctk.CTkFrame(row, fg_color="transparent")
            text_col.pack(side="left", fill="x", expand=True)
            ctk.CTkLabel(text_col, text=label, font=ctk.CTkFont(size=11),
                         text_color=self.colors["text_gray"], anchor="w").pack(anchor="w")
            
            # Stocker les labels pour mise à jour
            setattr(self, f"stat_{label.replace(' ', '_')}", 
                    ctk.CTkLabel(text_col, text=str(len(self.products) if "Stock" in label else 
                                                    len(self.clients) if "Clients" in label else 0),
                                font=ctk.CTkFont(size=14, weight="bold"), text_color=color, anchor="w"))
            getattr(self, f"stat_{label.replace(' ', '_')}").pack(anchor="w")

            if i < len(stats_items) - 1:
                ctk.CTkFrame(stats_box, height=1, fg_color=self.colors["border"]).pack(fill="x", padx=10, pady=2)

        # === NAVIGATION ===
        ctk.CTkLabel(self.sidebar, text="NAVIGATION", font=ctk.CTkFont(size=9, weight="bold"),
                     text_color=self.colors["text_gray"]).pack(anchor="w", padx=20, pady=(6, 6))

        nav_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        nav_frame.pack(pady=(0, 10), padx=10, fill="x")

        nav_items = [
            ("◆", "Dashboard", self.show_dashboard, self.colors["accent_blue"]),
            ("◈", "Analytics", self.show_analytics, self.colors["accent_cyan"]),
            ("▣", "Stock", self.show_stock, self.colors["accent_blue"]),
            ("◉", "Ventes", self.show_sales, self.colors["accent_gold"]),
            ("◍", "Clients", self.show_clients, self.colors["accent_purple"]),
            ("◇", "Fournisseurs", self.show_fournisseurs, self.colors["accent_cyan"]),
            ("⌂", "Rapports", self.show_reports, self.colors["orange"]),
        ]

        self.nav_buttons = {}
        for icon, text, cmd, color in nav_items:
            btn = ctk.CTkButton(nav_frame, text=f"  {icon}   {text}", font=ctk.CTkFont(size=13),
                               fg_color="transparent", text_color=self.colors["text_gray"],
                               hover_color=self.colors["card_hover"], anchor="w",
                               command=lambda c=cmd, t=text: self.navigate(c, t), 
                               corner_radius=8, height=40, border_width=0)
            btn.pack(fill="x", pady=1)
            self.nav_buttons[text] = btn

        # === FOOTER ===
        footer = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        footer.pack(side="bottom", fill="x", pady=15, padx=15)
        ctk.CTkFrame(footer, height=1, fg_color=self.colors["border"]).pack(fill="x", pady=(0, 10))
        ctk.CTkLabel(footer, text="⚡ NovaStore Pro © 2024", font=ctk.CTkFont(size=10),
                    text_color=self.colors["text_gray"]).pack()

        # === MAIN CONTENT ===
        self.main_container = ctk.CTkFrame(self.root, fg_color=self.colors["bg"], corner_radius=0)
        self.main_container.pack(side="right", fill="both", expand=True, padx=15, pady=15)

        # === HEADER ===
        header = ctk.CTkFrame(self.main_container, fg_color=self.colors["card"], corner_radius=12, 
                               height=60, border_width=1, border_color=self.colors["border"])
        header.pack(fill="x", pady=(0, 15))
        header.pack_propagate(False)

        self.header_title = ctk.CTkLabel(header, text="◆  Dashboard", 
                                         font=ctk.CTkFont(size=18, weight="bold"),
                                         text_color=self.colors["text"])
        self.header_title.pack(side="left", padx=20)

        info_box = ctk.CTkFrame(header, fg_color="transparent")
        info_box.pack(side="right", padx=20)

        self.clock_label = ctk.CTkLabel(info_box, text="", font=ctk.CTkFont(size=11),
                                       text_color=self.colors["accent_blue"])
        self.clock_label.pack(side="right", padx=(15, 0))

        status_badge = ctk.CTkFrame(info_box, fg_color=self.colors["card_light"], height=28, corner_radius=6,
                                    border_width=1, border_color=self.colors["green"])
        status_badge.pack(side="right")
        ctk.CTkLabel(status_badge, text="● EN LIGNE", font=ctk.CTkFont(size=11, weight="bold"),
                     text_color=self.colors["green"]).pack(padx=10, pady=2)

        # === CONTENT ===
        self.content = ctk.CTkFrame(self.main_container, fg_color=self.colors["card"], corner_radius=12,
                                    border_width=1, border_color=self.colors["border"])
        self.content.pack(fill="both", expand=True)

        self.show_dashboard()

    # ============================================================
    # NAVIGATION
    # ============================================================
    def navigate(self, cmd, active_text):
        for text, btn in self.nav_buttons.items():
            if text == active_text:
                btn.configure(fg_color=self.colors["accent_blue"], text_color="#0B0B14",
                              hover_color=self.colors["accent_blue_hover"])
            else:
                btn.configure(fg_color="transparent", text_color=self.colors["text_gray"],
                              hover_color=self.colors["card_hover"])
        
        icon_map = {
            "Dashboard": "◆", "Analytics": "◈", "Stock": "▣", "Ventes": "◉",
            "Clients": "◍", "Fournisseurs": "◇", "Rapports": "⌂"
        }
        self.header_title.configure(text=f"{icon_map.get(active_text, '')}  {active_text}")
        self.current_page = active_text
        cmd()

    def clear_content(self):
        for widget in self.content.winfo_children():
            try:
                widget.destroy()
            except:
                pass

    # ============================================================
    # DASHBOARD
    # ============================================================
    def show_dashboard(self):
        self.clear_content()
        
        banner = ctk.CTkFrame(self.content, fg_color=self.colors["card_light"], corner_radius=12,
                               border_width=1, border_color=self.colors["accent_blue"])
        banner.pack(fill="x", padx=15, pady=(15, 0))
        banner_inner = ctk.CTkFrame(banner, fg_color="transparent")
        banner_inner.pack(fill="x", padx=20, pady=15)
        ctk.CTkLabel(banner_inner, text=f"👋 Bonjour, {self.current_user}",
                     font=ctk.CTkFont(size=16, weight="bold"), text_color=self.colors["text"]).pack(anchor="w")
        ctk.CTkLabel(banner_inner, text="Synthèse globale de l'activité du magasin",
                     font=ctk.CTkFont(size=12), text_color=self.colors["text_gray"]).pack(anchor="w", pady=(2, 0))

        stats_frame = ctk.CTkFrame(self.content, fg_color="transparent")
        stats_frame.pack(fill="x", pady=15, padx=15)

        total_stock = sum(p["stock"] for p in self.products)
        dash_stats = [
            ("📦", "Stock Total", str(total_stock), self.colors["accent_blue"]),
            ("⚠️", "Alertes", "0", self.colors["red"]),
            ("📊", "Ventes", "0", self.colors["orange"]),
            ("💰", "CA", "0.00 DH", self.colors["green"]),
        ]

        for i, (icon, label, value, color) in enumerate(dash_stats):
            card = ctk.CTkFrame(stats_frame, fg_color=self.colors["card_light"], corner_radius=12,
                                 border_width=1, border_color=self.colors["border"])
            card.grid(row=0, column=i, padx=6, sticky="nsew")
            stats_frame.grid_columnconfigure(i, weight=1)

            top_row = ctk.CTkFrame(card, fg_color="transparent")
            top_row.pack(fill="x", padx=14, pady=(14, 4))

            icon_chip = ctk.CTkFrame(top_row, width=38, height=38, corner_radius=8, 
                                     fg_color=self.colors["bg"])
            icon_chip.pack(side="left")
            icon_chip.pack_propagate(False)
            ctk.CTkLabel(icon_chip, text=icon, font=ctk.CTkFont(size=18)).pack(expand=True)

            ctk.CTkLabel(card, text=label, font=ctk.CTkFont(size=11),
                        text_color=self.colors["text_gray"]).pack(anchor="w", padx=14, pady=(5, 0))
            ctk.CTkLabel(card, text=value, font=ctk.CTkFont(size=24, weight="bold"),
                        text_color=color).pack(anchor="w", padx=14, pady=(0, 14))

    def show_analytics(self):
        self.clear_content()
        ctk.CTkLabel(self.content, text="◈ ANALYTICS", 
                   font=ctk.CTkFont(size=24, weight="bold"),
                   text_color=self.colors["accent_cyan"]).pack(pady=40)
        
        # Stats rapides
        frame = ctk.CTkFrame(self.content, fg_color=self.colors["card_light"], corner_radius=12)
        frame.pack(fill="x", padx=50, pady=20)
        
        stats = [
            ("📦", "Produits", str(len(self.products))),
            ("👤", "Clients", str(len(self.clients))),
            ("🚚", "Fournisseurs", str(len(self.fournisseurs))),
        ]
        
        for i, (icon, label, value) in enumerate(stats):
            card = ctk.CTkFrame(frame, fg_color=self.colors["card"], corner_radius=10)
            card.grid(row=0, column=i, padx=20, pady=20, sticky="nsew")
            frame.grid_columnconfigure(i, weight=1)
            
            ctk.CTkLabel(card, text=icon, font=ctk.CTkFont(size=30)).pack(pady=(10, 0))
            ctk.CTkLabel(card, text=label, font=ctk.CTkFont(size=12),
                       text_color=self.colors["text_gray"]).pack()
            ctk.CTkLabel(card, text=value, font=ctk.CTkFont(size=20, weight="bold"),
                       text_color=self.colors["accent_blue"]).pack(pady=(0, 10))

    # ============================================================
    # STOCK - CRUD COMPLET
    # ============================================================
    def show_stock(self):
        self.clear_content()

        header = ctk.CTkFrame(self.content, fg_color="transparent")
        header.pack(fill="x", padx=15, pady=15)

        ctk.CTkLabel(header, text="▣ GESTION DE STOCK", font=ctk.CTkFont(size=20, weight="bold"),
                   text_color=self.colors["accent_blue"]).pack(side="left")

        btn_frame = ctk.CTkFrame(header, fg_color="transparent")
        btn_frame.pack(side="right")

        for text, cmd, color in [
            ("➕ Ajouter", self.add_product, self.colors["accent_blue"]),
            ("✏️ Modifier", self.edit_product, self.colors["orange"]),
            ("🗑️ Supprimer", self.delete_product, self.colors["red"]),
            ("🔄 Actualiser", self.refresh_products, self.colors["card_light"])
        ]:
            btn = ctk.CTkButton(btn_frame, text=text, command=cmd,
                              font=ctk.CTkFont(size=12, weight="bold"),
                              fg_color=color, text_color="#0B0B14" if color != self.colors["card_light"] else self.colors["text_gray"],
                              hover_color=self.colors["accent_blue_hover"] if color != self.colors["card_light"] else self.colors["card_hover"],
                              height=35, width=100, corner_radius=8)
            btn.pack(side="left", padx=3)

        # Tableau
        tree_frame = ctk.CTkFrame(self.content, fg_color=self.colors["card_light"], corner_radius=12,
                                  border_width=1, border_color=self.colors["border"])
        tree_frame.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        tree_inner = ctk.CTkFrame(tree_frame, fg_color="transparent")
        tree_inner.pack(fill="both", expand=True, padx=10, pady=10)

        self.style_treeview(tree_inner, self.colors["accent_blue"])

        self.product_tree = ttk.Treeview(tree_inner, columns=("ID", "Nom", "Catégorie", "Prix", "Stock"),
                                       show="headings", height=15)
        self.product_tree.heading("ID", text="ID")
        self.product_tree.heading("Nom", text="Désignation")
        self.product_tree.heading("Catégorie", text="Catégorie")
        self.product_tree.heading("Prix", text="Prix (DH)")
        self.product_tree.heading("Stock", text="Stock")
        self.product_tree.column("ID", width=50, anchor="center")
        self.product_tree.column("Nom", width=250)
        self.product_tree.column("Catégorie", width=130)
        self.product_tree.column("Prix", width=100, anchor="center")
        self.product_tree.column("Stock", width=80, anchor="center")
        self.product_tree.pack(fill="both", expand=True)

        self.refresh_products()

    def refresh_products(self):
        for item in self.product_tree.get_children():
            self.product_tree.delete(item)
        for p in self.products:
            self.product_tree.insert("", "end", values=(p["id"], p["name"], p["category"], p["price"], p["stock"]))

    def add_product(self):
        win = self.create_form_window("➕ Ajouter un produit", self.colors["accent_blue"])
        entries = self.create_form_fields(win, ["Nom", "Catégorie", "Prix (DH)", "Stock"])
        
        def save():
            try:
                name = entries["Nom"].get().strip()
                cat = entries["Catégorie"].get().strip()
                price = float(entries["Prix (DH)"].get())
                stock = int(entries["Stock"].get())
                if not name or price <= 0:
                    raise ValueError
                self.products.append({"id": self.product_id_counter, "name": name, "category": cat, "price": price, "stock": stock})
                self.product_id_counter += 1
                self.refresh_products()
                win.destroy()
                messagebox.showinfo("✅", "Produit ajouté avec succès !")
            except:
                messagebox.showerror("Erreur", "Données invalides")
        
        self.add_save_button(win, save)

    def edit_product(self):
        selected = self.product_tree.selection()
        if not selected:
            messagebox.showwarning("⚠️", "Sélectionnez un produit.")
            return
        data = self.product_tree.item(selected[0])["values"]
        product = next(p for p in self.products if p["id"] == data[0])
        
        win = self.create_form_window("✏️ Modifier un produit", self.colors["orange"])
        entries = self.create_form_fields(win, ["Nom", "Catégorie", "Prix (DH)", "Stock"], 
                                         [product["name"], product["category"], str(product["price"]), str(product["stock"])])
        
        def save():
            try:
                name = entries["Nom"].get().strip()
                cat = entries["Catégorie"].get().strip()
                price = float(entries["Prix (DH)"].get())
                stock = int(entries["Stock"].get())
                if not name or price <= 0:
                    raise ValueError
                product.update({"name": name, "category": cat, "price": price, "stock": stock})
                self.refresh_products()
                win.destroy()
                messagebox.showinfo("✅", "Produit modifié !")
            except:
                messagebox.showerror("Erreur", "Données invalides")
        
        self.add_save_button(win, save)

    def delete_product(self):
        selected = self.product_tree.selection()
        if not selected:
            messagebox.showwarning("⚠️", "Sélectionnez un produit.")
            return
        data = self.product_tree.item(selected[0])["values"]
        if messagebox.askyesno("Confirmation", f"Supprimer '{data[1]}' ?"):
            self.products = [p for p in self.products if p["id"] != data[0]]
            self.refresh_products()
            messagebox.showinfo("✅", "Produit supprimé !")

    # ============================================================
    # CLIENTS - CRUD COMPLET
    # ============================================================
    def show_clients(self):
        self.clear_content()

        header = ctk.CTkFrame(self.content, fg_color="transparent")
        header.pack(fill="x", padx=15, pady=15)

        ctk.CTkLabel(header, text="◍ GESTION DES CLIENTS", font=ctk.CTkFont(size=20, weight="bold"),
                   text_color=self.colors["accent_purple"]).pack(side="left")

        btn_frame = ctk.CTkFrame(header, fg_color="transparent")
        btn_frame.pack(side="right")

        for text, cmd, color in [
            ("➕ Ajouter", self.add_client, self.colors["accent_purple"]),
            ("✏️ Modifier", self.edit_client, self.colors["orange"]),
            ("🗑️ Supprimer", self.delete_client, self.colors["red"]),
            ("🔄 Actualiser", self.refresh_clients, self.colors["card_light"])
        ]:
            btn = ctk.CTkButton(btn_frame, text=text, command=cmd,
                              font=ctk.CTkFont(size=12, weight="bold"),
                              fg_color=color, text_color="#0B0B14" if color != self.colors["card_light"] else self.colors["text_gray"],
                              hover_color=self.colors["accent_blue_hover"] if color != self.colors["card_light"] else self.colors["card_hover"],
                              height=35, width=100, corner_radius=8)
            btn.pack(side="left", padx=3)

        tree_frame = ctk.CTkFrame(self.content, fg_color=self.colors["card_light"], corner_radius=12,
                                  border_width=1, border_color=self.colors["border"])
        tree_frame.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        tree_inner = ctk.CTkFrame(tree_frame, fg_color="transparent")
        tree_inner.pack(fill="both", expand=True, padx=10, pady=10)

        self.style_treeview(tree_inner, self.colors["accent_purple"])

        self.client_tree = ttk.Treeview(tree_inner, columns=("ID", "Nom", "Téléphone", "Email", "Entreprise"),
                                      show="headings", height=15)
        for col in ["ID", "Nom", "Téléphone", "Email", "Entreprise"]:
            self.client_tree.heading(col, text=col)
        self.client_tree.column("ID", width=50, anchor="center")
        self.client_tree.column("Nom", width=180)
        self.client_tree.column("Téléphone", width=120, anchor="center")
        self.client_tree.column("Email", width=200)
        self.client_tree.column("Entreprise", width=180)
        self.client_tree.pack(fill="both", expand=True)

        self.refresh_clients()

    def refresh_clients(self):
        for item in self.client_tree.get_children():
            self.client_tree.delete(item)
        for c in self.clients:
            self.client_tree.insert("", "end", values=(c["id"], c["name"], c["phone"], c["email"], c["company"]))

    def add_client(self):
        win = self.create_form_window("➕ Ajouter un client", self.colors["accent_purple"])
        entries = self.create_form_fields(win, ["Nom complet", "Téléphone", "Email", "Entreprise"])
        
        def save():
            try:
                name = entries["Nom complet"].get().strip()
                if not name:
                    raise ValueError
                self.clients.append({"id": self.client_id_counter, "name": name, 
                                    "phone": entries["Téléphone"].get(), 
                                    "email": entries["Email"].get(), 
                                    "company": entries["Entreprise"].get()})
                self.client_id_counter += 1
                self.refresh_clients()
                win.destroy()
                messagebox.showinfo("✅", "Client ajouté !")
            except:
                messagebox.showerror("Erreur", "Données invalides")
        
        self.add_save_button(win, save)

    def edit_client(self):
        selected = self.client_tree.selection()
        if not selected:
            messagebox.showwarning("⚠️", "Sélectionnez un client.")
            return
        data = self.client_tree.item(selected[0])["values"]
        client = next(c for c in self.clients if c["id"] == data[0])
        
        win = self.create_form_window("✏️ Modifier un client", self.colors["orange"])
        entries = self.create_form_fields(win, ["Nom complet", "Téléphone", "Email", "Entreprise"],
                                         [client["name"], client["phone"], client["email"], client["company"]])
        
        def save():
            try:
                name = entries["Nom complet"].get().strip()
                if not name:
                    raise ValueError
                client.update({"name": name, "phone": entries["Téléphone"].get(),
                              "email": entries["Email"].get(), "company": entries["Entreprise"].get()})
                self.refresh_clients()
                win.destroy()
                messagebox.showinfo("✅", "Client modifié !")
            except:
                messagebox.showerror("Erreur", "Données invalides")
        
        self.add_save_button(win, save)

    def delete_client(self):
        selected = self.client_tree.selection()
        if not selected:
            messagebox.showwarning("⚠️", "Sélectionnez un client.")
            return
        data = self.client_tree.item(selected[0])["values"]
        if messagebox.askyesno("Confirmation", f"Supprimer '{data[1]}' ?"):
            self.clients = [c for c in self.clients if c["id"] != data[0]]
            self.refresh_clients()
            messagebox.showinfo("✅", "Client supprimé !")

    # ============================================================
    # FOURNISSEURS - CRUD COMPLET
    # ============================================================
    def show_fournisseurs(self):
        self.clear_content()

        header = ctk.CTkFrame(self.content, fg_color="transparent")
        header.pack(fill="x", padx=15, pady=15)

        ctk.CTkLabel(header, text="◇ GESTION DES FOURNISSEURS", font=ctk.CTkFont(size=20, weight="bold"),
                   text_color=self.colors["accent_cyan"]).pack(side="left")

        btn_frame = ctk.CTkFrame(header, fg_color="transparent")
        btn_frame.pack(side="right")

        for text, cmd, color in [
            ("➕ Ajouter", self.add_fournisseur, self.colors["accent_cyan"]),
            ("✏️ Modifier", self.edit_fournisseur, self.colors["orange"]),
            ("🗑️ Supprimer", self.delete_fournisseur, self.colors["red"]),
            ("🔄 Actualiser", self.refresh_fournisseurs, self.colors["card_light"])
        ]:
            btn = ctk.CTkButton(btn_frame, text=text, command=cmd,
                              font=ctk.CTkFont(size=12, weight="bold"),
                              fg_color=color, text_color="#0B0B14" if color != self.colors["card_light"] else self.colors["text_gray"],
                              hover_color=self.colors["accent_blue_hover"] if color != self.colors["card_light"] else self.colors["card_hover"],
                              height=35, width=100, corner_radius=8)
            btn.pack(side="left", padx=3)

        tree_frame = ctk.CTkFrame(self.content, fg_color=self.colors["card_light"], corner_radius=12,
                                  border_width=1, border_color=self.colors["border"])
        tree_frame.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        tree_inner = ctk.CTkFrame(tree_frame, fg_color="transparent")
        tree_inner.pack(fill="both", expand=True, padx=10, pady=10)

        self.style_treeview(tree_inner, self.colors["accent_cyan"])

        self.fournisseur_tree = ttk.Treeview(tree_inner, columns=("ID", "Nom", "Téléphone", "Email", "Contact"),
                                           show="headings", height=15)
        for col in ["ID", "Nom", "Téléphone", "Email", "Contact"]:
            self.fournisseur_tree.heading(col, text=col)
        self.fournisseur_tree.column("ID", width=50, anchor="center")
        self.fournisseur_tree.column("Nom", width=200)
        self.fournisseur_tree.column("Téléphone", width=120, anchor="center")
        self.fournisseur_tree.column("Email", width=200)
        self.fournisseur_tree.column("Contact", width=150)
        self.fournisseur_tree.pack(fill="both", expand=True)

        self.refresh_fournisseurs()

    def refresh_fournisseurs(self):
        for item in self.fournisseur_tree.get_children():
            self.fournisseur_tree.delete(item)
        for f in self.fournisseurs:
            self.fournisseur_tree.insert("", "end", values=(f["id"], f["name"], f["phone"], f["email"], f["contact"]))

    def add_fournisseur(self):
        win = self.create_form_window("➕ Ajouter un fournisseur", self.colors["accent_cyan"])
        entries = self.create_form_fields(win, ["Nom entreprise", "Téléphone", "Email", "Personne contact"])
        
        def save():
            try:
                name = entries["Nom entreprise"].get().strip()
                if not name:
                    raise ValueError
                self.fournisseurs.append({"id": self.fournisseur_id_counter, "name": name,
                                         "phone": entries["Téléphone"].get(),
                                         "email": entries["Email"].get(),
                                         "contact": entries["Personne contact"].get()})
                self.fournisseur_id_counter += 1
                self.refresh_fournisseurs()
                win.destroy()
                messagebox.showinfo("✅", "Fournisseur ajouté !")
            except:
                messagebox.showerror("Erreur", "Données invalides")
        
        self.add_save_button(win, save)

    def edit_fournisseur(self):
        selected = self.fournisseur_tree.selection()
        if not selected:
            messagebox.showwarning("⚠️", "Sélectionnez un fournisseur.")
            return
        data = self.fournisseur_tree.item(selected[0])["values"]
        fournisseur = next(f for f in self.fournisseurs if f["id"] == data[0])
        
        win = self.create_form_window("✏️ Modifier un fournisseur", self.colors["orange"])
        entries = self.create_form_fields(win, ["Nom entreprise", "Téléphone", "Email", "Personne contact"],
                                         [fournisseur["name"], fournisseur["phone"], fournisseur["email"], fournisseur["contact"]])
        
        def save():
            try:
                name = entries["Nom entreprise"].get().strip()
                if not name:
                    raise ValueError
                fournisseur.update({"name": name, "phone": entries["Téléphone"].get(),
                                   "email": entries["Email"].get(), "contact": entries["Personne contact"].get()})
                self.refresh_fournisseurs()
                win.destroy()
                messagebox.showinfo("✅", "Fournisseur modifié !")
            except:
                messagebox.showerror("Erreur", "Données invalides")
        
        self.add_save_button(win, save)

    def delete_fournisseur(self):
        selected = self.fournisseur_tree.selection()
        if not selected:
            messagebox.showwarning("⚠️", "Sélectionnez un fournisseur.")
            return
        data = self.fournisseur_tree.item(selected[0])["values"]
        if messagebox.askyesno("Confirmation", f"Supprimer '{data[1]}' ?"):
            self.fournisseurs = [f for f in self.fournisseurs if f["id"] != data[0]]
            self.refresh_fournisseurs()
            messagebox.showinfo("✅", "Fournisseur supprimé !")

    # ============================================================
    # RAPPORTS - EXPORT CSV
    # ============================================================
    def show_reports(self):
        self.clear_content()

        ctk.CTkLabel(self.content, text="⌂ EXPORT DE RAPPORTS", font=ctk.CTkFont(size=24, weight="bold"),
                   text_color=self.colors["orange"]).pack(pady=(30, 5))
        ctk.CTkLabel(self.content, text="Exportez vos données au format CSV",
                   font=ctk.CTkFont(size=13), text_color=self.colors["text_gray"]).pack(pady=(0, 25))

        export_frame = ctk.CTkFrame(self.content, fg_color=self.colors["card_light"], corner_radius=12,
                                  border_width=1, border_color=self.colors["border"])
        export_frame.pack(fill="x", padx=50, pady=10)

        tables = [
            ("📦 Produits", self.products, ["id", "name", "category", "price", "stock"], self.colors["accent_blue"]),
            ("👤 Clients", self.clients, ["id", "name", "phone", "email", "company"], self.colors["accent_purple"]),
            ("🚚 Fournisseurs", self.fournisseurs, ["id", "name", "phone", "email", "contact"], self.colors["accent_cyan"]),
        ]

        for label, data, fields, color in tables:
            row = ctk.CTkFrame(export_frame, fg_color="transparent")
            row.pack(fill="x", padx=20, pady=12)

            ctk.CTkLabel(row, text=label, font=ctk.CTkFont(size=14, weight="bold"),
                       text_color=self.colors["text"]).pack(side="left")

            ctk.CTkButton(row, text="📥 Exporter CSV", command=lambda d=data, f=fields: self.export_csv(d, f),
                        font=ctk.CTkFont(size=12, weight="bold"),
                        fg_color=color, text_color="#0B0B14",
                        hover_color=self.colors["accent_blue_hover"],
                        height=35, width=140, corner_radius=8).pack(side="right")

    def export_csv(self, data, fields):
        file_path = filedialog.asksaveasfilename(defaultextension=".csv",
                                               filetypes=[("CSV files", "*.csv")])
        if not file_path:
            return

        try:
            with open(file_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(fields)
                for item in data:
                    writer.writerow([item.get(f, "") for f in fields])
            messagebox.showinfo("✅", "Exporté avec succès !")
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur: {str(e)}")

    # ============================================================
    # VENTES (inchangée mais intégrée)
    # ============================================================
    def show_sales(self):
        self.clear_content()

        self.content.grid_columnconfigure(0, weight=3)
        self.content.grid_columnconfigure(1, weight=2)
        self.content.grid_rowconfigure(0, weight=1)

        # === PANIER GAUCHE ===
        left = ctk.CTkFrame(self.content, fg_color="transparent")
        left.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)

        ctk.CTkLabel(left, text="🛒 Sélection des produits", font=ctk.CTkFont(size=18, weight="bold"),
                   text_color=self.colors["accent_blue"]).pack(anchor="w", pady=(0, 10))

        tree_frame = ctk.CTkFrame(left, fg_color=self.colors["card_light"], corner_radius=12,
                                  border_width=1, border_color=self.colors["border"])
        tree_frame.pack(fill="both", expand=True)

        self.style_treeview(tree_frame, self.colors["accent_blue"])

        self.product_tree = ttk.Treeview(tree_frame, columns=("ID", "Nom", "Prix", "Stock"),
                                        show="headings", height=12)
        self.product_tree.heading("ID", text="ID")
        self.product_tree.heading("Nom", text="Produit")
        self.product_tree.heading("Prix", text="Prix (DH)")
        self.product_tree.heading("Stock", text="Disponible")
        self.product_tree.column("ID", width=50, anchor="center")
        self.product_tree.column("Nom", width=300)
        self.product_tree.column("Prix", width=100, anchor="center")
        self.product_tree.column("Stock", width=80, anchor="center")
        self.product_tree.pack(fill="both", expand=True, padx=10, pady=10)

        for p in self.products:
            if p["stock"] > 0:
                self.product_tree.insert("", "end", values=(p["id"], p["name"], p["price"], p["stock"]))

        control_frame = ctk.CTkFrame(left, fg_color="transparent")
        control_frame.pack(fill="x", pady=10)

        qty_frame = ctk.CTkFrame(control_frame, fg_color="transparent")
        qty_frame.pack(side="left", padx=5)

        ctk.CTkLabel(qty_frame, text="Quantité:", text_color=self.colors["text_gray"],
                   font=ctk.CTkFont(size=13)).pack(side="left", padx=5)
        
        self.sale_qty = ctk.CTkEntry(qty_frame, width=60, height=35, fg_color=self.colors["bg"],
                                   font=ctk.CTkFont(size=14, weight="bold"),
                                   border_color=self.colors["border"], justify="center")
        self.sale_qty.insert(0, "1")
        self.sale_qty.pack(side="left", padx=5)

        btn_add = ctk.CTkButton(control_frame, text="➕ Ajouter au panier",
                              command=self.add_to_cart,
                              font=ctk.CTkFont(size=14, weight="bold"),
                              fg_color=self.colors["accent_blue"], text_color="#0B0B14",
                              hover_color=self.colors["accent_blue_hover"],
                              height=40, corner_radius=10)
        btn_add.pack(side="left", padx=10, fill="x", expand=True)

        # === PANIER DROIT ===
        right = ctk.CTkFrame(self.content, fg_color=self.colors["card_light"], corner_radius=15,
                           border_width=1, border_color=self.colors["border"])
        right.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)

        ctk.CTkLabel(right, text="🛍️ Panier", font=ctk.CTkFont(size=18, weight="bold"),
                   text_color=self.colors["accent_gold"]).pack(pady=(10, 8))

        cart_scroll = ctk.CTkScrollableFrame(right, fg_color="transparent", height=350)
        cart_scroll.pack(fill="both", expand=True, padx=10, pady=5)

        self.cart_container = ctk.CTkFrame(cart_scroll, fg_color="transparent")
        self.cart_container.pack(fill="x", pady=5)

        self.total_label = ctk.CTkLabel(right, text="TOTAL: 0.00 DH",
                                      font=ctk.CTkFont(size=28, weight="bold"),
                                      text_color=self.colors["green"])
        self.total_label.pack(pady=10)

        btn_frame = ctk.CTkFrame(right, fg_color="transparent")
        btn_frame.pack(fill="x", padx=15, pady=10)

        btn_clear = ctk.CTkButton(btn_frame, text="🗑️ Vider le panier",
                                command=self.clear_cart,
                                font=ctk.CTkFont(size=13, weight="bold"),
                                fg_color=self.colors["red"], text_color="#0B0B14",
                                hover_color=self.colors["red_hover"],
                                height=40, corner_radius=10)
        btn_clear.pack(side="left", fill="x", expand=True, padx=5)

        btn_checkout = ctk.CTkButton(btn_frame, text="💳 Valider la vente",
                                   command=self.checkout,
                                   font=ctk.CTkFont(size=15, weight="bold"),
                                   fg_color=self.colors["green"], text_color="#0B0B14",
                                   hover_color=self.colors["green_hover"],
                                   height=45, corner_radius=10)
        btn_checkout.pack(side="right", fill="x", expand=True, padx=5)

        self.update_cart_display()

    # ============================================================
    # MÉTHODES DU PANIER
    # ============================================================
    def style_treeview(self, parent, accent):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background=self.colors["card"], foreground=self.colors["text"],
                       rowheight=35, fieldbackground=self.colors["card"], borderwidth=0,
                       font=('Segoe UI', 10))
        style.map('Treeview', background=[('selected', accent)],
                 foreground=[('selected', "#0A0A1A")])
        style.configure("Treeview.Heading", background=self.colors["card_light"],
                       foreground=accent, font=('Segoe UI', 10, 'bold'), borderwidth=0)

    def add_to_cart(self):
        selected = self.product_tree.selection()
        if not selected:
            messagebox.showwarning("⚠️", "Veuillez sélectionner un produit.")
            return

        data = self.product_tree.item(selected[0])["values"]
        pid, name, price, stock = data[0], data[1], float(data[2]), int(data[3])

        try:
            qty = int(self.sale_qty.get())
            if qty <= 0:
                raise ValueError
        except:
            messagebox.showerror("Erreur", "Quantité invalide.")
            return

        if qty > stock:
            messagebox.showerror("Erreur", f"Stock insuffisant (dispo: {stock})")
            return

        for item in self.cart:
            if item["id"] == pid:
                if item["qty"] + qty <= stock:
                    item["qty"] += qty
                    self.update_cart_display()
                    messagebox.showinfo("✅", f"{qty} ajouté(s) à {name}")
                    return
                else:
                    messagebox.showerror("Erreur", f"Stock insuffisant !")
                    return

        self.cart.append({"id": pid, "name": name, "price": price, "qty": qty})
        self.update_cart_display()
        messagebox.showinfo("✅", f"{qty} x {name} ajouté au panier")

    def update_cart_display(self):
        for widget in self.cart_container.winfo_children():
            widget.destroy()

        if not self.cart:
            empty_label = ctk.CTkLabel(self.cart_container, text="🛒 Le panier est vide",
                                     font=ctk.CTkFont(size=14),
                                     text_color=self.colors["text_gray"])
            empty_label.pack(pady=20)
            if self.total_label:
                self.total_label.configure(text="TOTAL: 0.00 DH")
            return

        total = 0
        for idx, item in enumerate(self.cart):
            item_frame = ctk.CTkFrame(self.cart_container, fg_color=self.colors["card"],
                                    corner_radius=8, border_width=1, border_color=self.colors["border"])
            item_frame.pack(fill="x", pady=3, padx=5)

            name_label = ctk.CTkLabel(item_frame, text=item["name"][:20],
                                    font=ctk.CTkFont(size=12, weight="bold"),
                                    text_color=self.colors["text"])
            name_label.grid(row=0, column=0, padx=8, pady=6, sticky="w")

            price_label = ctk.CTkLabel(item_frame, text=f"{item['price']:.2f} DH",
                                     font=ctk.CTkFont(size=11),
                                     text_color=self.colors["text_gray"])
            price_label.grid(row=0, column=1, padx=5, pady=6)

            btn_minus = ctk.CTkButton(item_frame, text="−", width=28, height=28,
                                    font=ctk.CTkFont(size=16, weight="bold"),
                                    fg_color=self.colors["red"], text_color="#0B0B14",
                                    hover_color=self.colors["red_hover"],
                                    corner_radius=6,
                                    command=lambda i=idx: self.change_quantity(i, -1))
            btn_minus.grid(row=0, column=2, padx=2, pady=6)

            qty_label = ctk.CTkLabel(item_frame, text=str(item["qty"]),
                                   font=ctk.CTkFont(size=14, weight="bold"),
                                   text_color=self.colors["accent_gold"])
            qty_label.grid(row=0, column=3, padx=6, pady=6)

            btn_plus = ctk.CTkButton(item_frame, text="+", width=28, height=28,
                                   font=ctk.CTkFont(size=16, weight="bold"),
                                   fg_color=self.colors["green"], text_color="#0B0B14",
                                   hover_color=self.colors["green_hover"],
                                   corner_radius=6,
                                   command=lambda i=idx: self.change_quantity(i, 1))
            btn_plus.grid(row=0, column=4, padx=2, pady=6)

            subtotal = item["qty"] * item["price"]
            subtotal_label = ctk.CTkLabel(item_frame, text=f"{subtotal:.2f} DH",
                                        font=ctk.CTkFont(size=12, weight="bold"),
                                        text_color=self.colors["accent_blue"])
            subtotal_label.grid(row=0, column=5, padx=8, pady=6)

            btn_delete = ctk.CTkButton(item_frame, text="✕", width=28, height=28,
                                     font=ctk.CTkFont(size=12, weight="bold"),
                                     fg_color=self.colors["red"], text_color="#0B0B14",
                                     hover_color="#C0392B",
                                     corner_radius=6,
                                     command=lambda i=idx: self.remove_from_cart(i))
            btn_delete.grid(row=0, column=6, padx=4, pady=6)

            item_frame.grid_columnconfigure(0, weight=2)
            item_frame.grid_columnconfigure(1, weight=0)
            item_frame.grid_columnconfigure(2, weight=0)
            item_frame.grid_columnconfigure(3, weight=0)
            item_frame.grid_columnconfigure(4, weight=0)
            item_frame.grid_columnconfigure(5, weight=0)
            item_frame.grid_columnconfigure(6, weight=0)

            total += subtotal

        self.cart_total = total
        if self.total_label:
            self.total_label.configure(text=f"TOTAL: {total:.2f} DH")

    def change_quantity(self, index, delta):
        if 0 <= index < len(self.cart):
            new_qty = self.cart[index]["qty"] + delta
            if new_qty <= 0:
                self.remove_from_cart(index)
            else:
                for p in self.products:
                    if p["id"] == self.cart[index]["id"]:
                        if new_qty <= p["stock"]:
                            self.cart[index]["qty"] = new_qty
                            self.update_cart_display()
                        else:
                            messagebox.showerror("Erreur", f"Stock insuffisant !")
                        break

    def remove_from_cart(self, index):
        if 0 <= index < len(self.cart):
            item_name = self.cart[index]["name"]
            del self.cart[index]
            self.update_cart_display()
            messagebox.showinfo("🗑️", f"{item_name} retiré du panier")

    def clear_cart(self):
        if self.cart:
            if messagebox.askyesno("Confirmation", "Vider tout le panier ?"):
                self.cart = []
                self.update_cart_display()
        else:
            messagebox.showinfo("Info", "Le panier est déjà vide.")

    def checkout(self):
        if not self.cart:
            messagebox.showwarning("Panier", "Le panier est vide !")
            return

        total = sum(item["qty"] * item["price"] for item in self.cart)
        
        if messagebox.askyesno("Confirmation", 
            f"✅ Valider la vente ?\n\n📦 {len(self.cart)} article(s)\n💰 Total: {total:.2f} DH"):
            
            sale_num = f"NV-{datetime.now().strftime('%Y%m%d')}-{self.sale_id:04d}"
            self.sale_id += 1
            
            for item in self.cart:
                for p in self.products:
                    if p["id"] == item["id"]:
                        p["stock"] -= item["qty"]
                        break
            
            messagebox.showinfo("✅", f"Vente validée !\n\n🧾 N° Facture: {sale_num}\n💰 Total: {total:.2f} DH")
            
            self.cart = []
            self.update_cart_display()
            
            for item in self.product_tree.get_children():
                self.product_tree.delete(item)
            for p in self.products:
                if p["stock"] > 0:
                    self.product_tree.insert("", "end", values=(p["id"], p["name"], p["price"], p["stock"]))

    # ============================================================
    # UTILITAIRES - FORMULAIRES
    # ============================================================
    def create_form_window(self, title, color):
        win = ctk.CTkToplevel(self.root)
        win.title(title)
        win.geometry("450x420")
        win.configure(fg_color=self.colors["card"])
        win.transient(self.root)
        win.grab_set()
        
        ctk.CTkLabel(win, text=title, font=ctk.CTkFont(size=18, weight="bold"),
                   text_color=color).pack(pady=(20, 15))
        return win

    def create_form_fields(self, win, fields, defaults=None):
        entries = {}
        defaults = defaults or [""] * len(fields)
        
        for i, (field, default) in enumerate(zip(fields, defaults)):
            ctk.CTkLabel(win, text=field, font=ctk.CTkFont(size=12),
                       text_color=self.colors["text_gray"]).pack(anchor="w", padx=30, pady=(10 if i==0 else 4, 2))
            entry = ctk.CTkEntry(win, width=390, height=35, fg_color=self.colors["bg"],
                               border_color=self.colors["border"], font=ctk.CTkFont(size=13))
            entry.insert(0, str(default))
            entry.pack(padx=30)
            entries[field] = entry
        
        return entries

    def add_save_button(self, win, command):
        ctk.CTkButton(win, text="💾 Enregistrer", command=command,
                    font=ctk.CTkFont(size=14, weight="bold"),
                    fg_color=self.colors["accent_blue"], text_color="#0B0B14",
                    hover_color=self.colors["accent_blue_hover"],
                    height=42, corner_radius=10).pack(pady=25, padx=30, fill="x")

    # ============================================================
    # HORLOGE
    # ============================================================
    def start_clock(self):
        def update():
            now = datetime.now().strftime("%d/%m/%Y  •  %H:%M:%S")
            self.clock_label.configure(text=now)
            self.root.after(1000, update)
        update()

# ============================================================
# LANCEMENT
# ============================================================
if __name__ == "__main__":
    root = ctk.CTk()
    app = NovaStorePro(root)
    root.mainloop()